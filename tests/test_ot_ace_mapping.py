from datetime import date, datetime

from datafuzzy.ot.ace_mapping import AceGroup, AceRow, ace_rows, ace_time, group_names
from datafuzzy.ot.db import COMMON_TYPES, INDIVIDUAL_ONLY_TYPES, NO_SHOW, Record

OCT_1 = date(2026, 10, 1)
DOCUMENTATION = AceRow("indirect", "Documentation", 5)


def chart(record_id=1, session_type="Direct Therapy Time", mode="individual", start="13:30", end="14:00",
          day=OCT_1, **fields) -> Record:
    return Record(record_id, 1, day, "", "", fields.pop("en_text", "Comments."), datetime(2026, 10, 1),
                  start_time=start, end_time=end, session_type=session_type, session_mode=mode, **fields)


def test_ace_time_is_twelve_hour():
    assert [ace_time("13:30"), ace_time("09:05"), ace_time("12:00"), ace_time("00:15")] == [
        "1:30 PM", "9:05 AM", "12:00 PM", "12:15 AM"]


def test_direct_therapy_fills_direct_time_and_documentation():
    rows = ace_rows(chart(en_followup="Zippers."), ma_billing=False)
    assert rows == [AceRow("direct", "Direct Therapy Time", 30, "1:30 PM", "2:00 PM", comments_on_log="Zippers.",
                           data_towards_goals="Comments.", deficit="Visual Motor Coordination"), DOCUMENTATION]


def test_a_student_billed_to_ma_also_gets_ma_access_billing():
    rows = ace_rows(chart(), ma_billing=True)
    assert rows[1:] == [DOCUMENTATION, AceRow("indirect", "MA ACCESS Billing", 5)]


def test_a_group_make_up_fills_group_time_with_its_group():
    [main, _] = ace_rows(chart(session_type="Make-Up", mode="group"), ma_billing=False, group=AceGroup("Group B", 3))
    assert (main.section, main.type, main.group, main.group_size) == ("group", "Make-Up", "Group B", 3)


def test_an_evaluation_logs_its_comments_and_minutes_without_documentation():
    rows = ace_rows(chart(session_type="Evaluation"), ma_billing=True)
    assert rows == [AceRow("direct", "Evaluation", 30, comments_on_log="Comments.")]


def test_an_absence_takes_no_time():
    rows = ace_rows(chart(session_type="Absent Student"), ma_billing=False)
    assert rows == [AceRow("direct", "Absent Student"), DOCUMENTATION]


def test_an_annual_iep_report_takes_its_minutes_without_documentation():
    rows = ace_rows(chart(session_type="Annual IEP Report"), ma_billing=False)
    assert rows == [AceRow("direct", "Annual IEP Report", 30)]


def test_a_group_absence_goes_under_group_time():
    [main, _] = ace_rows(chart(session_type="Therapist Absent", mode="group"), ma_billing=False, group=AceGroup("Group A", 2))
    assert (main.section, main.group) == ("group", "Group A")


def test_collaboration_is_indirect_with_its_comments():
    rows = ace_rows(chart(session_type="Collaboration", mode="group"), ma_billing=False)
    assert rows == [AceRow("indirect", "Collaboration", 30, comments_on_log="Comments.")]


def test_scheduling_is_indirect_without_comments():
    rows = ace_rows(chart(session_type="Scheduling", start="10:00", end="10:15"), ma_billing=False)
    assert rows == [AceRow("indirect", "Scheduling", 15)]


def test_home_program_takes_no_documentation():
    assert ace_rows(chart(session_type="Home Program"), ma_billing=True) == [AceRow("indirect", "Home Program", 30)]


def test_an_iep_meeting_takes_no_documentation():
    rows = ace_rows(chart(session_type="IEP Meeting/Meeting"), ma_billing=False)
    assert rows == [AceRow("indirect", "IEP Meeting/Meeting", 30)]


def test_a_progress_report_takes_no_documentation():
    rows = ace_rows(chart(session_type="Progress Report"), ma_billing=False)
    assert rows == [AceRow("indirect", "Progress Report", 30)]


def test_a_no_show_takes_its_minutes_without_documentation():
    rows = ace_rows(chart(session_type="No-Show"), ma_billing=True)
    assert rows == [AceRow("direct", "No Show", 30)]  # as ACE spells it


def test_only_these_types_take_documentation():
    documented = {kind for kind in (*COMMON_TYPES, *INDIVIDUAL_ONLY_TYPES, NO_SHOW)
                  if DOCUMENTATION in (ace_rows(chart(session_type=kind, mode="individual"), ma_billing=False) or [])}
    assert documented == {"Direct Therapy Time", "Make-Up", "Absent Student", "Unavailable Student",
                          "School Not in Session", "Therapist Absent"}


def test_consult_is_left_to_be_entered_by_hand():
    assert ace_rows(chart(session_type="Consult"), ma_billing=False) is None


def test_missing_times_give_no_minutes():
    [main] = ace_rows(chart(session_type="Evaluation", end=""), ma_billing=False)
    assert main.minutes is None


def test_group_charts_starting_together_are_one_group():
    names = group_names([chart(1, mode="group"), chart(2, mode="group"), chart(3, mode="group", start="09:00")])
    assert names == {3: ("Group A", 1, True), 1: ("Group B", 2, False), 2: ("Group B", 2, False)}


def test_the_letters_run_on_through_the_week():
    names = group_names([chart(1, mode="group"), chart(2, mode="group", start="09:00"),
                         chart(3, mode="group", day=date(2026, 10, 2), start="08:00"),
                         chart(4, mode="group", day=date(2026, 10, 2), start="08:00")])
    assert {i: name for i, (name, _, _) in names.items()} == {
        2: "Group A", 1: "Group B", 3: "Group C", 4: "Group C"}


def test_past_group_z_a_group_is_left_unnamed():
    records = [chart(i, mode="group", start=f"{8 + i // 60:02d}:{i % 60:02d}") for i in range(27)]
    names = group_names(records)
    assert (names[25].name, names[26].name) == ("Group Z", "")


def test_individual_charts_form_no_group():
    assert group_names([chart(1), chart(2, mode="group", start="")]) == {}


def test_a_group_plan_student_s_one_to_one_therapy_fills_group_time():
    [main, _] = ace_rows(chart(en_followup="Zippers."), ma_billing=False, group=AceGroup("Group A", 1, alone=True), plan_group=True)
    assert (main.section, main.group, main.group_size) == ("group", "Group A", 1)


def test_a_therapy_held_alone_takes_its_follow_up_as_it_is():
    # The chart's follow-up already says why (see db.sync_group_notes); nothing more is added.
    followup = "No appropriate student to group with.\nZippers."
    [main, _] = ace_rows(chart(en_followup=followup), ma_billing=False, group=AceGroup("Group A", 1, alone=True), plan_group=True)
    assert main.comments_on_log == followup


def test_a_group_plan_student_s_one_to_one_therapy_takes_no_ma_billing():
    rows = ace_rows(chart(), ma_billing=True, group=AceGroup("Group A", 1, alone=True), plan_group=True)
    assert rows[1:] == [DOCUMENTATION]


def test_a_group_plan_student_s_group_therapy_keeps_ma_billing():
    rows = ace_rows(chart(mode="group"), ma_billing=True, group=AceGroup("Group A", 2), plan_group=True)
    assert rows[1:] == [DOCUMENTATION, AceRow("indirect", "MA ACCESS Billing", 5)]


def test_a_group_plan_student_s_evaluation_stays_in_direct_time():
    [main] = ace_rows(chart(session_type="Evaluation"), ma_billing=False, plan_group=True)
    assert (main.section, main.comments_on_log) == ("direct", "Comments.")


def test_a_group_plan_student_s_one_to_one_therapy_joins_the_group_of_its_time():
    records = [chart(1, mode="group"), chart(2, mode="group"), chart(3)]
    assert group_names(records, {3: True}) == {1: ("Group A", 3, False), 2: ("Group A", 3, False),
                                               3: ("Group A", 3, False)}


def test_a_group_plan_student_s_one_to_one_therapy_alone_at_its_time_is_a_group_of_one():
    assert group_names([chart(1, mode="group", start="09:00"), chart(3)], {3: True})[3] == ("Group B", 1, True)


def test_an_individual_type_student_at_the_same_time_is_in_no_group():
    records = [chart(1, mode="group"), chart(2)]
    assert group_names(records, {2: False}) == {1: ("Group A", 1, True)}


def test_an_individual_plan_student_s_one_to_one_therapy_forms_no_group():
    assert group_names([chart(1)], {1: False}) == {}


def test_the_only_group_student_who_came_was_held_alone():
    records = [chart(1, mode="group"), chart(2, "Unavailable Student", mode="group"),
               chart(3, "Absent Student", mode="group")]
    # Group Size only on the chart of the student who came; the others get none.
    assert group_names(records) == {1: ("Group A", 1, True), 2: ("Group A", 0, False), 3: ("Group A", 0, False)}


def test_a_group_therapy_held_alone_takes_no_ma_billing():
    rows = ace_rows(chart(mode="group", en_followup="Zippers."), ma_billing=True, group=AceGroup("Group A", 1, alone=True))
    assert rows[1:] == [DOCUMENTATION]


def test_a_group_whose_students_were_all_away_gets_no_size():
    records = [chart(1, "Unavailable Student", mode="group"), chart(2, "Absent Student", mode="group")]
    assert group_names(records) == {1: ("Group A", 0, False), 2: ("Group A", 0, False)}


def test_a_group_plan_student_s_unavailable_chart_fills_group_time():
    [main, _] = ace_rows(chart(session_type="Unavailable Student"), ma_billing=False, group=AceGroup("Group A", 1),
                         plan_group=True)
    assert (main.section, main.type, main.group, main.comments_on_log) == ("group", "Unavailable Student",
                                                                          "Group A", "Comments.")


def test_a_group_plan_student_s_unavailable_chart_joins_the_group_of_its_time():
    records = [chart(1, mode="group"), chart(2, mode="group"), chart(3, "Unavailable Student")]
    assert group_names(records, {3: True})[3] == ("Group A", 0, False)


def test_an_individual_plan_student_s_unavailable_chart_stays_in_direct_time():
    [main, _] = ace_rows(chart(session_type="Unavailable Student"), ma_billing=False)
    assert main.section == "direct"


def test_an_unavailable_student_takes_0_minutes_whatever_the_chart_s_times():
    for plan_group in (False, True):
        [main, _] = ace_rows(chart(session_type="Unavailable Student"), ma_billing=False,
                             group=AceGroup("Group A", 1), plan_group=plan_group)
        assert main.minutes == 0


def test_an_unavailable_student_without_times_still_takes_0_minutes():
    [main, _] = ace_rows(chart(session_type="Unavailable Student", start="", end=""), ma_billing=False)
    assert main.minutes == 0
