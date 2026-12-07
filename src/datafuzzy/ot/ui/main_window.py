"""TheraNote's main window: a sidebar (students or calendar, plus actions) and a content area."""

from __future__ import annotations

from dataclasses import replace
from datetime import date
from pathlib import Path

from PySide6.QtCore import QPoint, Qt, Signal
from PySide6.QtGui import QAction, QCloseEvent, QColor, QPalette
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMenu,
    QMessageBox,
    QPushButton,
    QStackedWidget,
    QStyle,
    QVBoxLayout,
    QWidget,
)

from ... import __version__
from ...core.models import ModelSpec
from ...core.pipeline import Pipeline
from ...ui.model_manager import ModelManager
from .. import APP_NAME
from ..ace_export import fill_issues
from ..db import NoSessionTimes, RecordStore, Student, StudentProfile
from .about import AboutDialog
from .date_view import DayRecordsView, MarkedCalendar, to_date, to_qdate
from .editor import RecordEditor
from .exchange_dialogs import (
    AceExportDialog,
    ExcelExportDialog,
    ExportDialog,
    ImportDialog,
    IncompleteChartsDialog,
    excel_issues,
)
from .followup_dialog import offer_followup_review
from .i18n import language, mode_names, save_language, tr
from .location_view import NO_LOCATION, LocationRecordsView
from .profile_dialog import GAPS_COLOR, StudentProfileDialog, profile_gaps
from .settings_dialog import SettingsDialog
from .student_view import StudentRecordsView
from .timetable_view import TimetableView
from .widgets import SegmentedControl

STUDENT_MODE = 0
DATE_MODE = 1
LOCATION_MODE = 2
TIMETABLE_MODE = 3

# Content pages
PLACEHOLDER, STUDENT_PAGE, DAY_PAGE, EDITOR_PAGE, LOCATION_PAGE, TIMETABLE_PAGE = range(6)


class StudentNameDialog(QDialog):
    """Asks for a student's given name (required: charts call them by it, and only it is
    coded for translation) and family name (optional: to tell two of one given name apart)."""

    def __init__(self, title: str, student: Student | None = None, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle(title)
        self.given_edit = QLineEdit(student.given_name if student else "")
        self.family_edit = QLineEdit(student.family_name if student else "")
        self.family_edit.setPlaceholderText(tr("選填，用來區分同名的學生"))
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        self.ok_button = buttons.button(QDialogButtonBox.StandardButton.Ok)
        self.given_edit.textChanged.connect(
            lambda text: self.ok_button.setEnabled(bool(text.strip())))
        self.ok_button.setEnabled(bool(self.given_edit.text().strip()))
        form = QFormLayout(self)
        form.addRow(tr("名"), self.given_edit)
        form.addRow(tr("姓"), self.family_edit)
        form.addRow(buttons)

    def names(self) -> tuple[str, str]:
        """(given name, family name), trimmed."""
        return self.given_edit.text().strip(), self.family_edit.text().strip()


class NewRecordDialog(QDialog):
    """Choose the student and the day of a new chart. With `by_location`, a location is
    picked first and the student list narrows to those whose location it is. It starts at `location`
    if given, else at where that day's sessions were, else at the latest location."""

    ALL_LOCATIONS = "（所有學生）"

    def __init__(self, store: RecordStore, student_id: int | None, day: date,
                 parent: QWidget | None = None, by_location: bool = False,
                 location: str | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("新增病歷"))
        self.store = store
        self.location_box: QComboBox | None = None
        self.student_box = QComboBox()
        self.date_edit = QDateEdit(to_qdate(day))
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        self.ok_button = buttons.button(QDialogButtonBox.StandardButton.Ok)
        form = QFormLayout(self)
        locations = store.all_locations() if by_location else []
        if locations:
            self.location_box = QComboBox()
            for place in locations:
                self.location_box.addItem(place, place)
            self.location_box.addItem(tr(self.ALL_LOCATIONS), None)
            if not location:
                today = [r.location for r in store.records_on(day) if r.location]
                location = today[-1] if today else None
            self.location_box.setCurrentIndex(max(self.location_box.findData(location), 0))
            self.location_box.currentIndexChanged.connect(lambda: self._fill_students(None))
            form.addRow(tr("地點"), self.location_box)
        form.addRow(tr("學生"), self.student_box)
        form.addRow(tr("日期"), self.date_edit)
        form.addRow(buttons)
        self._fill_students(student_id)

    def location(self) -> str | None:
        """The chosen location, or None when no location was picked."""
        return self.location_box.currentData() if self.location_box else None

    def _fill_students(self, keep: int | None) -> None:
        location = self.location()
        students = self.store.students()
        if location is not None:
            students = [s for s in students if self.store.student_location(s.id) == location]
        self.student_box.clear()
        for student in students:
            self.student_box.addItem(student.name, student.id)
        self.student_box.setCurrentIndex(max(self.student_box.findData(keep), 0))
        self.ok_button.setEnabled(bool(students))

    def choice(self) -> tuple[int, date]:
        return self.student_box.currentData(), to_date(self.date_edit.date())


class TheraNoteWindow(QMainWindow):
    # The interface language was changed; its widgets keep their text, so the app makes a new
    # window (see app.Launcher).
    language_changed = Signal()

    def __init__(self, store: RecordStore, pipeline: Pipeline, specs: list[ModelSpec] | None = None,
                 models_root: Path | None = None, debounce_ms: int | None = None) -> None:
        super().__init__()
        self.store = store
        self.pipeline = pipeline
        self.specs = specs or []
        self.models_root = models_root
        self._editor_kwargs = {} if debounce_ms is None else {"debounce_ms": debounce_ms}
        self.editor: RecordEditor | None = None
        self.incomplete: IncompleteChartsDialog | None = None  # charts to fix before an export
        self.setWindowTitle(f"{APP_NAME} {__version__}")
        self.resize(1100, 720)

        self._build_menus()
        self.mode_switch = SegmentedControl(mode_names(), compact=True)
        self.add_student_btn = QPushButton(tr("新增學生"))
        self.add_record_btn = QPushButton(tr("新增病歷"))
        self.export_btn = QPushButton(tr("匯出"))
        self.import_btn = QPushButton(tr("貼回"))
        self.excel_btn = QPushButton(tr("Excel 匯出"))
        self.ace_btn = QPushButton(tr("ACE 填寫檔"))
        self.settings_btn = QPushButton(tr("設定"))
        self.settings_btn.setObjectName("flat")
        self.student_list = QListWidget()
        self.calendar = MarkedCalendar(store)
        self.location_list = QListWidget()
        self.sidebar_stack = QStackedWidget()
        # Student mode: the list, and below it how many active students' 基本資訊 is not filled in yet.
        self.gaps_note = QLabel("")
        self.gaps_note.setObjectName("gaps")
        self.gaps_note.setWordWrap(True)
        self.gaps_note.setStyleSheet(f"color: {GAPS_COLOR};")
        self.gaps_note.hide()
        students_page = QWidget()
        students_layout = QVBoxLayout(students_page)
        students_layout.setContentsMargins(0, 0, 0, 0)
        students_layout.addWidget(self.student_list, 1)
        students_layout.addWidget(self.gaps_note)
        self.sidebar_stack.addWidget(students_page)
        self.sidebar_stack.addWidget(self.calendar)
        self.sidebar_stack.addWidget(self.location_list)
        # Timetable mode: who is active but has no session time yet, to be fitted in.
        self.unscheduled_list = QListWidget()
        unscheduled = QWidget()
        unscheduled_layout = QVBoxLayout(unscheduled)
        unscheduled_layout.setContentsMargins(0, 0, 0, 0)
        unscheduled_title = QLabel(tr("尚未設定看診時段"))
        unscheduled_title.setObjectName("subtle")
        unscheduled_layout.addWidget(unscheduled_title)
        unscheduled_layout.addWidget(self.unscheduled_list, 1)
        self.sidebar_stack.addWidget(unscheduled)

        self.student_view = StudentRecordsView(store)
        self.day_view = DayRecordsView(store)
        self.location_view = LocationRecordsView(store)
        self.timetable_view = TimetableView(store)
        self.placeholder = QLabel(tr("選擇一位學生，或新增學生開始記錄。"))
        self.placeholder.setObjectName("subtle")
        self.placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.content = QStackedWidget()
        self.content.setObjectName("Content")
        for page in (self.placeholder, self.student_view, self.day_view, QWidget(), self.location_view,
                     self.timetable_view):
            self.content.addWidget(page)

        sidebar = QWidget()
        sidebar.setObjectName("Sidebar")
        sidebar.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        sidebar.setFixedWidth(300)
        actions = QGridLayout()
        actions.addWidget(self.add_student_btn, 0, 0)
        actions.addWidget(self.add_record_btn, 0, 1)
        actions.addWidget(self.export_btn, 1, 0)
        actions.addWidget(self.import_btn, 1, 1)
        actions.addWidget(self.excel_btn, 2, 0)
        actions.addWidget(self.ace_btn, 2, 1)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(14, 16, 14, 12)
        side.setSpacing(10)
        side.addWidget(self.mode_switch)
        side.addLayout(actions)
        side.addWidget(self.sidebar_stack, 1)
        side.addWidget(self.settings_btn, 0, Qt.AlignmentFlag.AlignLeft)
        root = QWidget()
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(sidebar)
        layout.addWidget(self.content, 1)
        self.setCentralWidget(root)

        self.mode_switch.changed.connect(self.set_mode)
        self.student_list.currentItemChanged.connect(self._student_selected)
        self.student_list.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.student_list.customContextMenuRequested.connect(self._show_student_menu)
        self.calendar.selectionChanged.connect(self._day_selected)
        self.location_list.currentItemChanged.connect(self._location_selected)
        self.location_view.open_record.connect(self.open_record)
        self.location_view.delete_record.connect(self.delete_record)
        self.student_view.open_record.connect(self.open_record)
        self.day_view.open_record.connect(self.open_record)
        self.student_view.delete_record.connect(self.delete_record)
        self.day_view.delete_record.connect(self.delete_record)
        self.day_view.records_changed.connect(self.refresh_after_change)
        self.timetable_view.records_changed.connect(self.refresh_after_change)
        self.student_view.rename_student.connect(lambda sid: self.rename_student(sid))
        self.student_view.edit_profile.connect(lambda sid: self.edit_profile(sid))
        self.timetable_view.open_record.connect(self.open_record)
        self.timetable_view.delete_record.connect(self.delete_record)
        self.timetable_view.rename_student.connect(lambda sid: self.rename_student(sid))
        self.timetable_view.edit_profile.connect(lambda sid: self.edit_profile(sid))
        self.unscheduled_list.itemClicked.connect(self._unscheduled_selected)
        self.add_student_btn.clicked.connect(lambda: self.add_student())
        self.add_record_btn.clicked.connect(lambda: self.new_record())
        self.export_btn.clicked.connect(self.open_export)
        self.import_btn.clicked.connect(self.open_import)
        self.excel_btn.clicked.connect(self.open_excel_export)
        self.ace_btn.clicked.connect(self.open_ace_export)
        self.settings_btn.clicked.connect(lambda: self.open_settings())

        self.refresh_students()
        self.refresh_locations()
        self.day_view.show_day(self.calendar.selected())

    def _build_menus(self) -> None:
        models_action = QAction(tr("模型管理…"), self)
        models_action.triggered.connect(self.open_model_manager)
        settings_action = QAction(tr("設定…"), self)
        settings_action.setMenuRole(QAction.MenuRole.PreferencesRole)  # macOS: app menu, ⌘,
        settings_action.triggered.connect(lambda: self.open_settings())
        app_menu = self.menuBar().addMenu(APP_NAME)
        app_menu.addAction(models_action)
        app_menu.addAction(settings_action)
        followup_action = QAction(tr("重新檢查 Follow-up…"), self)
        followup_action.triggered.connect(lambda: self.review_followups(again=True))
        app_menu.addAction(followup_action)
        about_action = QAction(tr("關於 {app}", app=APP_NAME), self)
        about_action.setMenuRole(QAction.MenuRole.AboutRole)  # macOS: app menu
        about_action.triggered.connect(lambda: AboutDialog(self).exec())
        self.menuBar().addMenu(tr("說明")).addAction(about_action)

    # --- students and navigation ----------------------------------------------------

    def refresh_students(self, select_id: int | None = None) -> None:
        """Reload the student list, keeping (or setting) the selection."""
        keep = select_id if select_id is not None else self.current_student_id()
        self.student_list.blockSignals(True)
        self.student_list.clear()
        students = self.store.students()
        grey = self.palette().color(QPalette.ColorRole.PlaceholderText)
        warning = self.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxWarning)
        incomplete = 0
        for student in sorted(students, key=lambda s: not s.active):  # stable: by name within each
            item = QListWidgetItem(student.name if student.active else tr("{name}（停用）", name=student.name))
            item.setData(Qt.ItemDataRole.UserRole, student.id)
            if not student.active:
                item.setForeground(grey)
            elif gaps := profile_gaps(self.store.get_profile(student.id), self.store.student_location(student.id)):
                incomplete += 1
                item.setIcon(warning)
                item.setForeground(QColor(GAPS_COLOR))
                item.setToolTip(tr("基本資訊還沒填完整，缺：{parts}", parts="、".join(tr(g) for g in gaps)))
            self.student_list.addItem(item)
            if student.id == keep:
                self.student_list.setCurrentItem(item)
        self.student_list.blockSignals(False)
        self.gaps_note.setText(tr("⚠ {count} 位學生的基本資訊還沒填完整（橘色），右鍵點名字可以直接編輯", count=incomplete))
        self.gaps_note.setVisible(incomplete > 0)
        self.add_record_btn.setEnabled(self.student_list.count() > 0)
        self.student_view.show_student(self.current_student_id())
        if self.mode_switch.index() == STUDENT_MODE and self.editor is None:
            self.content.setCurrentIndex(STUDENT_PAGE if self.current_student_id() else PLACEHOLDER)

    def current_student_id(self) -> int | None:
        item = self.student_list.currentItem()
        return item.data(Qt.ItemDataRole.UserRole) if item else None

    def _ask_student_name(self) -> tuple[str, str]:
        """(given name, family name), or blanks if cancelled."""
        dialog = StudentNameDialog(tr("新增學生"), parent=self)
        return dialog.names() if dialog.exec() else ("", "")

    def add_student(self, given_name: str | None = None, family_name: str = "") -> int | None:
        """Add and select a student, asking for the names unless given. Returns the id, or None
        if the given name was empty or the dialog cancelled."""
        if given_name is None:
            given_name, family_name = self._ask_student_name()
        if not given_name.strip():
            return None
        student = self.store.add_student(given_name, family_name)
        self.set_mode(STUDENT_MODE)
        self.refresh_students(select_id=student.id)
        return student.id

    def _ask_new_name(self, current: Student) -> tuple[str, str]:
        """(given name, family name), or blanks if cancelled."""
        dialog = StudentNameDialog(tr("修改姓名"), current, parent=self)
        return dialog.names() if dialog.exec() else ("", "")

    def rename_student(self, student_id: int, given_name: str | None = None, family_name: str = "") -> bool:
        """Correct a student's names, asking for them unless given (a blank family name
        removes it). False if the given name was empty, nothing changed or the dialog was
        cancelled."""
        current = self.store.get_student(student_id)
        if given_name is None:
            given_name, family_name = self._ask_new_name(current)
        given_name, family_name = given_name.strip(), family_name.strip()
        if not given_name or (given_name, family_name) == (current.given_name, current.family_name):
            return False
        self.store.rename_student(student_id, given_name, family_name)
        self.refresh_students(select_id=student_id)
        self.day_view.refresh()
        self.refresh_timetable()
        return True

    def _ask_profile(self, name: str, current: StudentProfile) -> StudentProfile | None:
        dialog = StudentProfileDialog(name, current, parent=self, locations=self.store.all_locations(),
                                      classrooms=self.store.session_classrooms())
        return dialog.profile() if dialog.exec() == QDialog.DialogCode.Accepted else None

    def edit_profile(self, student_id: int) -> bool:
        """Edit a student's profile in a dialog. False if it was cancelled. A new location
        applies to the student's new records; the ones already written keep theirs."""
        current = replace(self.store.get_profile(student_id),
                          location=self.store.student_location(student_id))
        profile = self._ask_profile(self.store.get_student(student_id).name, current)
        if profile is None:
            return False
        self.store.set_profile(student_id, profile)
        if self.editor is not None and self.editor.student_id == student_id:
            self.editor.show_profile()
        self.refresh_locations()  # a location may be new
        self.refresh_timetable()  # the session times may have changed
        self.refresh_students()  # it may be filled in now, or no longer
        return True

    def set_active(self, student_id: int, active: bool) -> None:
        """Make a student active again, or inactive once their plan is done: they then leave
        the timetable and go to the bottom of the student list. Their charts stay."""
        self.store.set_active(student_id, active)
        self.refresh_students()
        self.refresh_timetable()

    def refresh_timetable(self) -> None:
        self.timetable_view.refresh()
        self.unscheduled_list.clear()
        for student in self.store.students():
            if student.active and not self.store.get_profile(student.id).sessions:
                item = QListWidgetItem(student.name)
                item.setData(Qt.ItemDataRole.UserRole, student.id)
                self.unscheduled_list.addItem(item)

    def _unscheduled_selected(self, item: QListWidgetItem) -> None:
        self.close_editor()
        self.timetable_view.show_student(item.data(Qt.ItemDataRole.UserRole))
        self.content.setCurrentIndex(TIMETABLE_PAGE)

    def student_menu(self, pos: QPoint) -> QMenu | None:
        """The menu for the student at `pos` (list viewport coordinates), None off the rows."""
        item = self.student_list.itemAt(pos)
        if item is None:
            return None
        student_id = item.data(Qt.ItemDataRole.UserRole)
        menu = QMenu(self)
        menu.addAction(tr("編輯基本資訊…")).triggered.connect(lambda: self.edit_profile(student_id))
        menu.addSeparator()
        if self.store.get_student(student_id).active:
            menu.addAction(tr("停用學生")).triggered.connect(lambda: self.set_active(student_id, False))
        else:
            menu.addAction(tr("啟用學生")).triggered.connect(lambda: self.set_active(student_id, True))
        menu.addSeparator()
        menu.addAction(tr("刪除學生…")).triggered.connect(lambda: self.delete_student(student_id))
        return menu

    def _show_student_menu(self, pos: QPoint) -> None:
        if menu := self.student_menu(pos):
            menu.exec(self.student_list.viewport().mapToGlobal(pos))

    def _confirm_delete_student(self, student_name: str, record_count: int) -> bool:
        answer = QMessageBox.warning(
            self, tr("刪除學生"), tr("要刪除 {name} 嗎？\n這位學生的 {count} 份病歷（中英文內容）都會一併刪除，無法復原。",
                                    name=student_name, count=record_count),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.Cancel,
            QMessageBox.StandardButton.Cancel)
        return answer == QMessageBox.StandardButton.Yes

    def delete_student(self, student_id: int) -> bool:
        """Delete a student and all of their records after warning. Returns whether they were
        deleted."""
        records = self.store.records_for_student(student_id)
        if not self._confirm_delete_student(self.store.get_student(student_id).name, len(records)):
            return False
        editing_theirs = self.editor is not None and self.editor.record_id in {r.id for r in records}
        if editing_theirs:
            self.close_editor()  # its record is about to go; nothing may write to it later
        self.store.delete_student(student_id)
        self.refresh_students()
        self.refresh_after_change()
        if editing_theirs:
            self.content.setCurrentIndex(self._mode_page())
        return True

    def refresh_locations(self) -> None:
        """Reload the location list (most recently visited first, then records without a
        location), keeping the selection."""
        keep = self.current_location()
        locations = self.store.all_locations()
        if self.store.records_at(""):
            locations.append("")
        self.location_list.blockSignals(True)
        self.location_list.clear()
        for location in locations:
            item = QListWidgetItem(location or tr(NO_LOCATION))
            item.setData(Qt.ItemDataRole.UserRole, location)
            self.location_list.addItem(item)
            if location == keep:
                self.location_list.setCurrentItem(item)
        if self.location_list.currentItem() is None and self.location_list.count():
            self.location_list.setCurrentRow(0)
        self.location_list.blockSignals(False)
        self.location_view.show_location(self.current_location())

    def current_location(self) -> str | None:
        item = self.location_list.currentItem()
        return item.data(Qt.ItemDataRole.UserRole) if item else None

    def _location_selected(self, *_: object) -> None:
        self.close_editor()
        self.location_view.show_location(self.current_location())
        self.content.setCurrentIndex(self._mode_page())

    def _mode_page(self) -> int:
        """The content page that goes with the current mode and selection."""
        mode = self.mode_switch.index()
        if mode == STUDENT_MODE:
            return STUDENT_PAGE if self.current_student_id() else PLACEHOLDER
        if mode == DATE_MODE:
            return DAY_PAGE
        if mode == TIMETABLE_MODE:
            return TIMETABLE_PAGE
        return LOCATION_PAGE

    def set_mode(self, mode: int) -> None:
        """Switch between the by-student, by-date, by-location and timetable arrangements."""
        self.close_editor()
        self.mode_switch.blockSignals(True)
        self.mode_switch.set_index(mode)
        self.mode_switch.blockSignals(False)
        self.sidebar_stack.setCurrentIndex(mode)
        if mode == STUDENT_MODE:
            self.student_view.refresh()
        elif mode == DATE_MODE:
            self.day_view.show_day(self.calendar.selected())
        elif mode == TIMETABLE_MODE:
            self.refresh_timetable()
        else:
            self.refresh_locations()
        self.content.setCurrentIndex(self._mode_page())

    def _student_selected(self, *_: object) -> None:
        self.close_editor()
        self.student_view.show_student(self.current_student_id())
        self.content.setCurrentIndex(STUDENT_PAGE if self.current_student_id() else PLACEHOLDER)

    def _day_selected(self) -> None:
        self.close_editor()
        self.day_view.show_day(self.calendar.selected())
        self.content.setCurrentIndex(DAY_PAGE)

    # --- records --------------------------------------------------------------------

    def _pick_new_record(self) -> tuple[int, date] | None:
        mode = self.mode_switch.index()
        dialog = NewRecordDialog(self.store, self.current_student_id(),
                                 self.calendar.selected() if mode == DATE_MODE else date.today(), self,
                                 by_location=mode != STUDENT_MODE,
                                 location=self.current_location() if mode == LOCATION_MODE else None)
        return dialog.choice() if dialog.exec() == QDialog.DialogCode.Accepted else None

    def new_record(self, student_id: int | None = None, day: date | None = None) -> int | None:
        """Start a chart for a student on a day (asking which, unless given) and open it.
        It is at the student's location (from the profile) and in the time slot of their
        latest visit on the same weekday, else at their last start time; a first chart starts
        without one. A student may have several charts a day (a morning and an afternoon
        session), so one already there is no reason not to. Returns the record id."""
        if student_id is None or day is None:
            picked = self._pick_new_record()
            if picked is None:
                return None
            student_id, day = picked
        start_time, end_time = self.store.student_default_slot(student_id, day)
        record = self.store.add_record(student_id, day, self.store.student_location(student_id),
                                       start_time=start_time, end_time=end_time)
        self.refresh_after_change()
        self.open_record(record.id, fresh=True)
        return record.id

    def delete_prompt(self, student_name: str, day: date) -> tuple[QMessageBox, QPushButton]:
        """The warning shown before a record is deleted, and its delete button. Cancel is the
        default and Esc, so a stray Return or click past the menu deletes nothing."""
        box = QMessageBox(QMessageBox.Icon.Warning, tr("刪除病歷"),
                          tr("要刪除 {name} 在 {day} 的病歷嗎？\n中英文內容都會一併刪除，無法復原。",
                             name=student_name, day=day.isoformat()), parent=self)
        delete = box.addButton(tr("刪除"), QMessageBox.ButtonRole.DestructiveRole)
        cancel = box.addButton(tr("取消"), QMessageBox.ButtonRole.RejectRole)
        box.setDefaultButton(cancel)
        box.setEscapeButton(cancel)
        return box, delete

    def _confirm_delete(self, student_name: str, day: date) -> bool:
        box, delete = self.delete_prompt(student_name, day)
        box.exec()
        return box.clickedButton() is delete

    def delete_record(self, record_id: int) -> bool:
        """Delete a record after asking. Returns whether it was deleted."""
        record = self.store.get_record(record_id)
        if not self._confirm_delete(self.store.get_student(record.student_id).name, record.visit_date):
            return False
        self.store.delete_record(record_id)
        self.refresh_after_change()
        return True

    def book_next(self, record_id: int) -> int | None:
        """Book the student's next weekly session after a record (see RecordStore.book_next_visit)
        and open it, with the record it was booked from beside it. Returns the new record's id,
        or None when the profile has no session times (the chart then says so in red)."""
        self.flush()  # the open chart's day and start time decide which session is next
        try:
            booked = self.store.book_next_visit(record_id)
        except NoSessionTimes:
            if self.editor is not None:
                self.editor.show_book_warning()
            return None
        self.close_editor()
        self.refresh_after_change()
        self.open_record(booked.id, fresh=True)
        self.editor.show_compare(record_id)
        return booked.id

    def open_record(self, record_id: int, fresh: bool = False) -> None:
        """Show a record in the editor. Whatever was being edited is saved first. A `fresh`
        one was just made: what it is missing is pointed out once it is opened again."""
        self.close_editor()
        editor = RecordEditor(self.store, record_id, parent=self, fresh=fresh, **self._editor_kwargs)
        editor.saved.connect(lambda _: self.refresh_after_change())
        editor.edit_profile.connect(lambda sid: self.edit_profile(sid))
        editor.book_next.connect(lambda rid: self.book_next(rid))
        editor.closed.connect(self._editor_closed)
        self.editor = editor
        old = self.content.widget(EDITOR_PAGE)
        self.content.removeWidget(old)
        old.deleteLater()
        self.content.insertWidget(EDITOR_PAGE, editor)
        self.content.setCurrentIndex(EDITOR_PAGE)

    def close_editor(self) -> None:
        """Save and drop the open editor, if any (the content page is chosen by the caller)."""
        if self.editor is None:
            return
        self.editor.flush()
        self.editor = None

    def _editor_closed(self) -> None:
        self.editor = None
        self.refresh_after_change()
        self.content.setCurrentIndex(self._mode_page())

    def refresh_after_change(self) -> None:
        """Records changed: update the cards, the day and location lists and the calendar
        markers."""
        self.student_view.refresh()
        self.day_view.refresh()
        self.refresh_locations()
        self.refresh_timetable()
        self.calendar.refresh_markers()
        if self.incomplete is not None:
            self.incomplete.refresh()

    def flush(self) -> None:
        """Write any pending edit now (used on quit)."""
        if self.editor is not None:
            self.editor.flush()

    # --- export, import, models -----------------------------------------------------

    def open_export(self) -> None:
        self.flush()  # export what is on screen, not what was last auto-saved
        ExportDialog(self.store, self.pipeline, parent=self).exec()

    def open_excel_export(self, start: tuple | None = None) -> None:
        self.flush()
        dialog = ExcelExportDialog(self.store, parent=self, start=start)
        dialog.exec()
        if dialog.incomplete is not None:  # charts to fix before the handover is exported
            date_from, date_to, entries = dialog.incomplete
            store = self.store

            def check():
                records = [r for r in store.records_between(date_from, date_to)
                           if (r.location, r.student_id) in set(entries)]
                return excel_issues(store, records)

            self.show_incomplete(check, tr("Excel 交接檔"), tr("回到 Excel 匯出"),
                                 lambda: self.open_excel_export(dialog.incomplete))

    def open_ace_export(self, start: tuple | None = None) -> None:
        self.flush()
        dialog = AceExportDialog(self.store, parent=self, start=start)
        dialog.exec()
        if dialog.incomplete is not None:  # charts to fix before the file is saved
            date_from, date_to = dialog.incomplete
            self.show_incomplete(lambda: fill_issues(self.store, date_from, date_to), tr("ACE 填寫檔"),
                                 tr("回到 ACE 填寫檔"), lambda: self.open_ace_export(dialog.incomplete))

    def show_incomplete(self, check, what: str, retry_text: str, retry) -> None:
        """List the charts `check` finds incomplete, beside the window, until they are fixed;
        `retry` (offered once none is left) goes back to the export."""
        if self.incomplete is not None:
            self.incomplete.close()
        dialog = IncompleteChartsDialog(check, what, retry_text, parent=self)
        dialog.open_record.connect(self.open_record)
        dialog.retry.connect(retry)
        dialog.finished.connect(lambda _: setattr(self, "incomplete", None) if self.incomplete is dialog else None)
        self.incomplete = dialog
        dialog.show()

    def open_import(self) -> None:
        self.flush()
        dialog = ImportDialog(self.store, parent=self)
        dialog.applied.connect(lambda _: self._imported())
        dialog.exec()

    def _imported(self) -> None:
        self.refresh_after_change()
        if self.editor is not None:
            self.editor.reload()

    def review_followups(self, again: bool = False) -> None:
        """Offer to move the follow-ups found in older comments (see offer_followup_review)."""
        self.flush()
        if offer_followup_review(self.store, self, again):
            self._imported()  # the texts may have changed, as after an import
        elif again:
            QMessageBox.information(self, tr("拆分 Follow-up"), tr("沒有找到需要拆分的 follow-up。"))

    def open_model_manager(self) -> None:
        if self.models_root is None:
            return
        dialog = ModelManager(self.specs, self.models_root, self, translate=tr)
        dialog.models_changed.connect(self.reload_models)
        dialog.exec()

    def _ask_language(self) -> str | None:
        dialog = SettingsDialog(self)
        return dialog.chosen_language() if dialog.exec() == QDialog.DialogCode.Accepted else None

    def open_settings(self, chosen: str | None = None) -> bool:
        """Ask for the settings (or take `chosen`); saves a new language and says so with
        language_changed. Returns whether the language changed."""
        chosen = chosen or self._ask_language()
        if chosen is None or chosen == language():
            return False
        self.flush()  # the window is about to be replaced
        save_language(chosen)
        self.language_changed.emit()
        return True

    def reload_models(self) -> None:
        if self.models_root is not None:
            self.pipeline.load_models(self.specs, self.models_root)

    def closeEvent(self, event: QCloseEvent) -> None:
        self.flush()
        event.accept()
