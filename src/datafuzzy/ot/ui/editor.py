"""Editor for one student's chart on one day: times, mode and service type, goal scores,
activities, Chinese and English comments and follow-ups, and the deficit addressed. Which of
the parts below the times show depends on the service type (see session_fields.shown_parts)."""

from __future__ import annotations

from dataclasses import replace
from datetime import date, datetime

from PySide6.QtCore import QEvent, QObject, QPoint, Qt, QTimer, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMenu,
    QPlainTextEdit,
    QPushButton,
    QScrollArea,
    QSplitter,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ..db import PRESCHOOL, Record, RecordStore, default_end_time
from ..followup import excel_comment
from .cards import TIME_CHOICES, date_label, normal_time, time_label
from .compare_panel import ComparePanel, candidate_label, compare_candidates
from .date_view import to_date, to_qdate
from .i18n import language, tr
from .profile_dialog import ProfileSummary
from .session_fields import (
    DeficitPicker,
    GoalScores,
    SessionPicker,
    missing_parts,
    missing_text,
    needed_parts,
    shown_parts,
)
from .theme import MISSING

BOOK_WARNING = "請先在學生資料填寫每週治療時段（星期、時間）與服務類型（Individual / Group），才能預約下次治療"
from .widgets import GrowingTextEdit

AUTOSAVE_MS = 800
ACTIVITY_LINES = 3  # the activity box's least height, in lines; it grows with the text
CHART_MIN_HEIGHT = 280  # the Chinese/English tabs never get squeezed below this; the page scrolls


class RecordEditor(QWidget):
    """Changes are saved on their own shortly after the last keystroke, and immediately by
    `flush()`: the window calls it before switching away or quitting, so nothing typed is lost.
    Only the fields that changed are written."""

    closed = Signal()    # the back button was pressed, after everything was saved
    saved = Signal(int)  # a record id, after a write; views showing it can refresh
    edit_profile = Signal(int)  # student id, from the profile's edit button
    book_next = Signal(int)  # this record's id, from the book-next-session button

    def __init__(self, store: RecordStore, record_id: int, debounce_ms: int = AUTOSAVE_MS,
                 parent: QWidget | None = None, fresh: bool = False) -> None:
        """`fresh`: the chart was just made (a new or booked one), so what it is missing is not
        pointed out until it is opened again (see show_missing)."""
        super().__init__(parent)
        self.store = store
        record = store.get_record(record_id)
        self._record = record  # what the database held at opening, for the fields the editor has not
        self._fresh = fresh
        student = store.get_student(record.student_id)
        self.record_id = record_id
        self.student_id = record.student_id
        self.student_name = student.name
        self.compare: ComparePanel | None = None
        self.visit_date = record.visit_date
        self._dirty: set[str] = set()
        self.session = SessionPicker(record.session_mode, record.session_type,
                                     store.get_profile(record.student_id).grade == PRESCHOOL)
        self.deficit = DeficitPicker(record.deficit)
        # The goals of the plan in effect on the visit's day; show_profile follows later edits
        # of them, keeping the scores typed so far.
        self.scores = GoalScores(store.get_profile(record.student_id).plan_on(record.visit_date).goals,
                                 record.goal_scores)

        self.back_btn = QPushButton(tr("‹ 返回"))
        self.back_btn.setObjectName("flat")
        self.title = QLabel("")  # this visit's day; the student's name heads the profile above
        self.title.setStyleSheet("font-size: 16px; font-weight: 600;")
        self.date_btn = QPushButton("✎")
        self.date_btn.setObjectName("flat")
        self.date_btn.setToolTip(tr("修改日期"))
        self._show_title()
        self.compare_btn = QPushButton(tr("對照其他病歷"))
        self.compare_btn.setToolTip(tr("在右邊並排顯示這位學生的另一份病歷"))
        self.book_btn = QPushButton(tr("預約下次治療"))
        self.book_btn.setToolTip(tr("依學生資料的每週時段，新增下一次 Direct Therapy Time 病歷，和這份並排顯示"))
        # Why the next session cannot be booked yet, in red (see request_booking).
        self.book_warning = QLabel(tr(BOOK_WARNING))
        self.book_warning.setStyleSheet(f"color: {MISSING}; font-weight: 600;")
        self.book_warning.setWordWrap(True)
        self.book_warning.hide()
        self.status = QLabel("")
        self.status.setObjectName("subtle")
        self.missing_label = QLabel("")  # what the chart is missing, in red (see show_missing)
        self.missing_label.setStyleSheet(f"color: {MISSING}; font-weight: 600;")
        self.missing_label.hide()

        self.profile = ProfileSummary()
        self.show_profile()
        # The record keeps the place it was seen at; the profile's location is for new ones.
        self.record_place = QLabel(tr("地點：{place}", place=record.location or tr("未填")))
        self.record_place.setObjectName("subtle")

        self.time_box = QComboBox()
        self.time_box.setObjectName("time")  # the stylesheet gives it a clock icon
        self.time_box.setEditable(True)
        self.time_box.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
        self.time_box.lineEdit().setPlaceholderText(tr("例如 9:30 AM"))
        self.time_box.addItems(TIME_CHOICES)
        self.time_box.setEditText(time_label(record.start_time))
        self.time_box.setMinimumContentsLength(8)
        self.end_box = QComboBox()
        self.end_box.setObjectName("time")
        self.end_box.setEditable(True)
        self.end_box.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
        self.end_box.lineEdit().setPlaceholderText(tr("例如 10:00 AM"))
        self.end_box.addItems(TIME_CHOICES)
        self.end_box.setEditText(time_label(record.end_time))
        self.end_box.setMinimumContentsLength(8)
        # The end keeps to SESSION_MINUTES after the start until it is set by hand.
        self._end_follows = not record.end_time or record.end_time == default_end_time(record.start_time)

        self.activity_edit = GrowingTextEdit(record.activity, ACTIVITY_LINES)
        self.activity_edit.setPlaceholderText(tr("今天的治療活動與手段（只留在本機，不會匯出）"))

        self.zh_edit = QPlainTextEdit(record.zh_text)
        self.zh_edit.setPlaceholderText(tr("中文記錄（可中英夾雜）"))
        self.en_edit = QPlainTextEdit(record.en_text)
        self.en_edit.setPlaceholderText("English comments (only the latest is kept)")
        self.zh_followup_edit = QPlainTextEdit(record.zh_followup)
        self.zh_followup_edit.setPlaceholderText(tr("中文追蹤（下次的計畫）"))
        self.en_followup_edit = QPlainTextEdit(record.en_followup)
        self.en_followup_edit.setPlaceholderText("English follow-up")
        # Each part's widgets, to show or hide together (see _show_parts).
        self.parts: dict[str, list[QWidget]] = {"comments": [], "followup": []}
        self.comment_labels: dict[str, list[QLabel]] = {"comments": [], "followup": []}
        self.tabs = QTabWidget()
        self.tabs.addTab(self._chart_page(self.zh_edit, self.zh_followup_edit), tr("中文"))
        self.tabs.addTab(self._chart_page(self.en_edit, self.en_followup_edit), "English")
        self.tabs.setCurrentIndex(1 if language() == "en" else 0)  # the interface language first
        self.tabs.setToolTip(tr("點兩下「中文」或「English」複製記錄與追蹤"))
        self.tabs.setMinimumHeight(CHART_MIN_HEIGHT)

        top = QHBoxLayout()
        top.addWidget(self.back_btn)
        top.addStretch(1)
        top.addWidget(self.missing_label)
        top.addWidget(self.status)
        top.addWidget(self.book_warning)
        top.addWidget(self.book_btn)
        top.addWidget(self.compare_btn)
        # Rows are widgets so a comparison beside them can be lined up with them (see show_compare).
        self.heading_row = QWidget()
        heading = QHBoxLayout(self.heading_row)
        heading.setContentsMargins(0, 0, 0, 0)
        heading.setSpacing(4)
        heading.addWidget(self.title)
        heading.addWidget(self.date_btn)
        heading.addSpacing(8)
        heading.addWidget(self.record_place)
        heading.addStretch(1)
        self.times_row = QWidget()
        times = QHBoxLayout(self.times_row)
        times.setContentsMargins(0, 0, 0, 0)
        start_label, end_label = QLabel(tr("開始時間")), QLabel(tr("結束時間"))
        times.addWidget(start_label)
        times.addWidget(self.time_box)
        times.addSpacing(12)
        times.addWidget(end_label)
        times.addWidget(self.end_box)
        times.addStretch(1)
        self.type_row = QWidget()
        type_line = QHBoxLayout(self.type_row)
        type_line.setContentsMargins(0, 0, 0, 0)
        type_line.addWidget(QLabel("Session type"))
        type_line.addWidget(self.session, 1)
        self.deficit_row = QWidget()
        deficit_line = QHBoxLayout(self.deficit_row)
        deficit_line.setContentsMargins(0, 0, 0, 0)
        deficit_line.addWidget(QLabel("Underlying deficit"))
        deficit_line.addWidget(self.deficit)
        deficit_line.addStretch(1)
        self.activity_label = QLabel(tr("活動"))

        self.scores_row = QWidget()
        scores = QVBoxLayout(self.scores_row)
        scores.setContentsMargins(0, 0, 0, 0)
        scores_label = QLabel(tr("目標表現"))
        scores.addWidget(scores_label)
        scores.addWidget(self.scores)
        self.parts.update(scores=[self.scores_row], activity=[self.activity_label, self.activity_edit],
                          deficit=[self.deficit_row])
        # The labels of what missing_parts can find missing, turned red while it is.
        self.missing_labels: dict[str, list[QLabel]] = {
            "times": [start_label, end_label], "scores": [scores_label], "activity": [self.activity_label],
            "comments": self.comment_labels["comments"], "followup": self.comment_labels["followup"]}
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Plain)
        line.setStyleSheet("color: palette(mid);")
        chart = QWidget()
        body = QVBoxLayout(chart)
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(10)
        body.addWidget(self.heading_row)
        body.addWidget(self.times_row)
        body.addWidget(self.type_row)
        body.addWidget(self.scores_row)
        body.addWidget(self.activity_label)
        body.addWidget(self.activity_edit)
        body.addWidget(self.tabs, 1)
        body.addWidget(self.deficit_row)
        self._show_parts(shown_parts(record))
        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        self.splitter.setChildrenCollapsible(False)
        self.splitter.addWidget(chart)
        # Everything under the top bar scrolls as one page, so a long profile or activity list
        # pushes the chart down instead of squeezing it.
        page = QWidget()
        self.page_layout = QVBoxLayout(page)
        self.page_layout.setContentsMargins(24, 0, 24, 20)
        self.page_layout.setSpacing(10)
        # Who the student is first and across the full width, so it stays on top while comparing.
        self.page_layout.addWidget(self.profile)
        self.page_layout.addWidget(line)
        self.page_layout.addWidget(self.splitter, 1)
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setWidget(page)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 16, 0, 0)
        layout.setSpacing(10)
        top.setContentsMargins(24, 0, 24, 0)
        layout.addLayout(top)
        layout.addWidget(self.scroll, 1)

        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.setInterval(debounce_ms)
        self._timer.timeout.connect(self.flush)
        # Connected after the texts are filled in, so showing a record is not an edit.
        self.activity_edit.textChanged.connect(lambda: self._changed("activity"))
        self.activity_edit.fitted.connect(self._match_activities)
        self.time_box.editTextChanged.connect(self._start_changed)
        self.end_box.editTextChanged.connect(self._end_changed)
        self.session.changed.connect(self._session_changed)
        self.deficit.currentIndexChanged.connect(lambda: self._changed("deficit"))
        self.scores.changed.connect(lambda: self._changed("goal_scores"))
        self.zh_edit.textChanged.connect(lambda: self._changed("zh_text"))
        self.en_edit.textChanged.connect(lambda: self._changed("en_text"))
        self.zh_followup_edit.textChanged.connect(lambda: self._changed("zh_followup"))
        self.en_followup_edit.textChanged.connect(lambda: self._changed("en_followup"))
        for edit in self.text_edits():
            edit.installEventFilter(self)  # leaving an emptied box may hide it (see eventFilter)
        for comments, followup in ((self.zh_edit, self.zh_followup_edit), (self.en_edit, self.en_followup_edit)):
            comments.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
            comments.customContextMenuRequested.connect(
                lambda pos, c=comments, f=followup: self._comments_menu(c, f).exec(c.mapToGlobal(pos)))
        self.back_btn.clicked.connect(self.close_editor)
        self.date_btn.clicked.connect(lambda: self.change_date())
        self.tabs.tabBarDoubleClicked.connect(self.copy_tab)
        self.compare_btn.clicked.connect(self._show_compare_menu)
        self.book_btn.clicked.connect(self.request_booking)
        self._show_book_btn()
        self.show_missing()
        self.profile.edit_requested.connect(lambda: self.edit_profile.emit(self.student_id))

    def _chart_page(self, comments: QPlainTextEdit, followup: QPlainTextEdit) -> QWidget:
        """One language's tab: the comments (記錄) above the follow-up (追蹤)."""
        page = QWidget()
        column = QVBoxLayout(page)
        column.setContentsMargins(8, 8, 8, 8)
        comments_label, followup_label = QLabel(tr("記錄")), QLabel(tr("追蹤"))
        column.addWidget(comments_label)
        column.addWidget(comments, 3)
        column.addWidget(followup_label)
        column.addWidget(followup, 1)
        self.parts["comments"] += [comments_label, comments]
        self.parts["followup"] += [followup_label, followup]
        self.comment_labels["comments"].append(comments_label)
        self.comment_labels["followup"].append(followup_label)
        return page

    def text_edits(self) -> list[QPlainTextEdit]:
        return [self.activity_edit, self.zh_edit, self.en_edit, self.zh_followup_edit, self.en_followup_edit]

    def current_parts(self) -> set[str]:
        """The parts to show for what the editor holds now (see shown_parts)."""
        return needed_parts(self.session.session_type()) | {
            part for part, filled in (
                ("scores", any(self.scores.scores())),
                ("activity", bool(self.activity_edit.toPlainText().strip())),
                ("comments", bool(self.zh_edit.toPlainText().strip() or self.en_edit.toPlainText().strip())),
                ("followup", bool(self.zh_followup_edit.toPlainText().strip()
                                  or self.en_followup_edit.toPlainText().strip()))) if filled}

    def _show_parts(self, parts: set[str]) -> None:
        for part, widgets in self.parts.items():
            for widget in widgets:
                widget.setVisible(part in parts)
        self.tabs.setVisible(bool(parts & {"comments", "followup"}))

    def shown(self, part: str) -> bool:
        """Whether a part ("scores", "activity", "comments", "followup", "deficit") is shown."""
        return not self.parts[part][0].isHidden() and (part not in ("comments", "followup")
                                                         or not self.tabs.isHidden())

    def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        # A box emptied by hand is hidden when the cursor leaves it, not while it is typed in.
        if event.type() == QEvent.Type.FocusOut and watched in self.text_edits():
            self._show_parts(self.current_parts())
        return super().eventFilter(watched, event)

    def _session_changed(self) -> None:
        self._changed("session_mode")
        self._changed("session_type")
        self._show_parts(self.current_parts())

    def _comments_menu(self, comments: QPlainTextEdit, followup: QPlainTextEdit) -> QMenu:
        """The text box's own menu, plus moving the selected text to the follow-up."""
        menu = comments.createStandardContextMenu()
        menu.addSeparator()
        move = menu.addAction(tr("移到追蹤"))
        move.setEnabled(comments.textCursor().hasSelection())
        move.triggered.connect(lambda: self.move_to_followup(comments, followup))
        return menu

    def move_to_followup(self, comments: QPlainTextEdit, followup: QPlainTextEdit) -> None:
        """Cut the selected comments and add them to the end of the follow-up."""
        cursor = comments.textCursor()
        moved = cursor.selectedText().replace("\u2029", "\n").strip()  # Qt's paragraph separator
        if not moved:
            return
        cursor.removeSelectedText()
        existing = followup.toPlainText().rstrip()
        followup.setPlainText(f"{existing}\n{moved}" if existing else moved)
        self._show_parts(self.current_parts() | {"followup"})

    def show_profile(self) -> None:
        """Re-read the student's name and profile, e.g. after they were edited."""
        self.student_name = self.store.get_student(self.student_id).name
        profile = self.store.get_profile(self.student_id)
        self.scores.set_goals(profile.plan_on(self.visit_date).goals)
        self.session.set_preschool(profile.grade == PRESCHOOL)
        self.profile.show_profile(self.student_name,
                                  replace(profile, location=self.store.student_location(self.student_id)),
                                  self.visit_date)
        if any(s.start for s in profile.sessions):  # the warning goes once the times are filled in
            self.book_warning.hide()

    def compare_menu(self) -> QMenu:
        """The student's other charts, nearest earlier session first (see compare_candidates)."""
        menu = QMenu(self)
        candidates = compare_candidates(self.store.records_for_student(self.student_id),
                                        self.store.get_record(self.record_id))
        if not candidates:
            menu.addAction(tr("這位學生沒有其他病歷")).setEnabled(False)
        for record in candidates:
            menu.addAction(candidate_label(record)).triggered.connect(
                lambda _=False, rid=record.id: self.show_compare(rid))
        return menu

    def _show_compare_menu(self) -> None:
        self.compare_menu().exec(self.compare_btn.mapToGlobal(QPoint(0, self.compare_btn.height())))

    def show_compare(self, record_id: int) -> None:
        """Show another chart read-only on the right, in place of any shown before."""
        self.close_compare()
        other = self.store.get_record(record_id)
        self.compare = ComparePanel(other, self.store.get_profile(self.student_id).plan_on(other.visit_date).goals)
        self.compare.closed.connect(self.close_compare)
        self.splitter.addWidget(self.compare)
        self._line_up(self.compare)
        half = max(self.splitter.width() // 2, 1)
        self.splitter.setSizes([half, half])

    def _line_up(self, panel: ComparePanel) -> None:
        """Give the comparison's rows the heights of this chart's rows, so the two read across."""
        for mine, theirs in ((self.heading_row, panel.heading_row), (self.times_row, panel.times_row),
                             (self.type_row, panel.type_row), (self.scores_row, panel.scores_row)):
            height = max(mine.sizeHint().height(), theirs.sizeHint().height())
            mine.setFixedHeight(height)
            theirs.setFixedHeight(height)
        panel.activity.fitted.connect(self._match_activities)
        self._match_activities()

    def _match_activities(self) -> None:
        """Both activity boxes as tall as the longer one needs, as either text grows or rewraps."""
        boxes = [self.activity_edit] + ([self.compare.activity] if self.compare is not None else [])
        height = max(box.needed_height() for box in boxes)
        for box in boxes:
            if box.floor != height:
                box.floor = height
                box.fit()

    def close_compare(self) -> None:
        if self.compare is None:
            return
        self.compare.setParent(None)  # out of the splitter now, not when deleteLater runs
        self.compare.deleteLater()
        self.compare = None
        self._match_activities()  # back to its own height

    def copy_tab(self, index: int) -> None:
        """Put the whole Chinese (0) or English (1) chart on the clipboard."""
        if index < 0:
            return
        comments, followup = ((self.zh_edit, self.zh_followup_edit), (self.en_edit, self.en_followup_edit))[index]
        QGuiApplication.clipboard().setText(excel_comment(comments.toPlainText(), followup.toPlainText()))
        self.status.setText(tr(("已複製中文病歷", "已複製英文病歷")[index]))

    def _show_title(self) -> None:
        self.title.setText(date_label(self.visit_date))

    def _ask_date(self) -> date | None:
        dialog = QDialog(self)
        dialog.setWindowTitle(tr("修改日期"))
        edit = QDateEdit(to_qdate(self.visit_date))
        edit.setCalendarPopup(True)
        edit.setDisplayFormat("yyyy-MM-dd")
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        form = QFormLayout(dialog)
        form.addRow(tr("日期"), edit)
        form.addRow(buttons)
        return to_date(edit.date()) if dialog.exec() == QDialog.DialogCode.Accepted else None

    def change_date(self, day: date | None = None) -> bool:
        """Move the record to another day, asking which unless given. Returns whether it moved."""
        day = self._ask_date() if day is None else day
        if day is None or day == self.visit_date:
            return False
        self.store.move_record(self.record_id, day)
        self.visit_date = day
        self._show_title()
        self._show_book_btn()
        self.show_profile()  # the day may fall under another plan, with other goals
        self.show_missing()
        self.saved.emit(self.record_id)
        return True

    def request_booking(self) -> None:
        """Ask the window to book the next session, or, when the student's profile has no
        weekly session times to book it at, say so in red instead."""
        if any(s.start for s in self.store.get_profile(self.student_id).sessions):
            self.book_warning.hide()
            self.book_next.emit(self.record_id)
        else:
            self.show_book_warning()

    def show_book_warning(self) -> None:
        self.book_warning.show()

    def _show_book_btn(self) -> None:
        """Booking the next session is offered on the student's latest chart only: from an older
        one the next session is usually charted already."""
        latest = self.store.records_for_student(self.student_id)[0]
        self.book_btn.setVisible(latest.id == self.record_id)

    def _start_changed(self) -> None:
        self._changed("start_time")
        start = normal_time(self.time_box.currentText())
        if self._end_follows and start is not None:
            self.end_box.blockSignals(True)  # not a hand edit: keep following
            self.end_box.setEditText(time_label(default_end_time(start)))
            self.end_box.blockSignals(False)
            self._changed("end_time")

    def _end_changed(self) -> None:
        self._end_follows = False
        self._changed("end_time")

    def current_record(self) -> Record:
        """The chart as the editor holds it now, typed but maybe not saved yet."""
        start, end = normal_time(self.time_box.currentText()), normal_time(self.end_box.currentText())
        return replace(self._record, visit_date=self.visit_date, activity=self.activity_edit.toPlainText(),
                       zh_text=self.zh_edit.toPlainText(), en_text=self.en_edit.toPlainText(),
                       zh_followup=self.zh_followup_edit.toPlainText(),
                       en_followup=self.en_followup_edit.toPlainText(),
                       session_mode=self.session.mode(), session_type=self.session.session_type(),
                       start_time=start or "", end_time=end or "", goal_scores=self.scores.scores())

    def missing(self) -> list[str]:
        """What the chart is missing now (see missing_parts)."""
        return missing_parts(self.current_record(), self.scores.scores())

    def show_missing(self) -> None:
        """Say in red what the chart is missing, and turn those parts' labels red; a fresh chart
        says nothing yet. Follows the edits, so each warning goes once its part is filled in."""
        missing = [] if self._fresh else self.missing()
        self.missing_label.setText(tr("這份病歷還{missing}", missing=missing_text(missing)) if missing else "")
        self.missing_label.setVisible(bool(missing))
        for part, labels in self.missing_labels.items():
            for label in labels:
                label.setStyleSheet(f"color: {MISSING}; font-weight: 600;" if part in missing else "")

    def _changed(self, field: str) -> None:
        self._dirty.add(field)
        self.show_missing()
        self.status.setText(tr("編輯中…"))
        self._timer.start()

    def flush(self) -> None:
        """Write pending changes now. Does nothing when there are none."""
        self._timer.stop()
        if not self._dirty:
            return
        values = {"activity": self.activity_edit.toPlainText(),
                  "zh_text": self.zh_edit.toPlainText(),
                  "en_text": self.en_edit.toPlainText(),
                  "zh_followup": self.zh_followup_edit.toPlainText(),
                  "en_followup": self.en_followup_edit.toPlainText(),
                  "session_mode": self.session.mode(),
                  "deficit": self.deficit.currentText(),
                  "start_time": normal_time(self.time_box.currentText()),
                  "end_time": normal_time(self.end_box.currentText()),
                  "session_type": self.session.session_type(),
                  "goal_scores": self.scores.scores()}
        # A half-typed time ("9:") is not saved; the last good one stays until it is complete.
        changed = {field: values[field] for field in self._dirty if values[field] is not None}
        self._dirty.clear()
        if not changed:
            self.status.setText(tr("時間請填成 9:30 AM 這樣的格式"))
            return
        saved = self.store.update_record(self.record_id, **changed)
        self._show_followups(saved)
        self.status.setText(tr("已儲存 {time}", time=f"{datetime.now():%H:%M:%S}"))
        self.saved.emit(self.record_id)

    def _show_followups(self, record: Record) -> None:
        """Show the follow-ups as saved, when saving changed them (the store adds or takes out
        the note of a group session held alone, see RecordStore.sync_group_notes). Not an edit,
        so nothing is saved again; edits typed since are kept."""
        if self._dirty & {"zh_followup", "en_followup"}:
            return
        for edit, text in ((self.zh_followup_edit, record.zh_followup), (self.en_followup_edit, record.en_followup)):
            if edit.toPlainText() != text:
                edit.blockSignals(True)
                edit.setPlainText(text)
                edit.blockSignals(False)
        self.show_missing()

    def reload(self) -> None:
        """Show what the database holds now, e.g. after an import wrote the English text.
        Pending edits are saved first so they are not replaced."""
        self.flush()
        record = self.store.get_record(self.record_id)
        for edit, text in ((self.zh_edit, record.zh_text), (self.en_edit, record.en_text),
                           (self.zh_followup_edit, record.zh_followup), (self.en_followup_edit, record.en_followup)):
            if edit.toPlainText() != text:
                edit.setPlainText(text)
        self._dirty.clear()
        self._timer.stop()
        self.status.setText("")
        self._show_parts(shown_parts(record))

    def close_editor(self) -> None:
        self.flush()
        self.closed.emit()
