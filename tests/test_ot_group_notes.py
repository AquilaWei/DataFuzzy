"""A group student's therapy session held with no other student gets "No appropriate student
to group with." as the first line of both follow-ups, kept up to date on every save."""

from datetime import date

import pytest

from datafuzzy.core.pipeline import Pipeline
from datafuzzy.ot.db import (
    NO_GROUP_NOTE,
    RecordStore,
    StudentProfile,
    with_group_note,
    without_group_note,
)
from datafuzzy.ot.exchange import apply_import, export_range, preview_import
from datafuzzy.ot.ui.session_fields import missing_parts

KEY = bytes(range(32))
NOV_10, NOV_11 = date(2026, 11, 10), date(2026, 11, 11)


@pytest.fixture
def store(tmp_path):
    with RecordStore(tmp_path / "t.db", KEY) as s:
        yield s


def therapy(store, name, day=NOV_10, start="13:30", **fields):
    student = store.add_student(name, "Lane").id
    values = {"zh_followup": "拉拉鍊。", "en_followup": "Zippers.", "start_time": start, "end_time": "14:00",
              "session_mode": "group"} | fields
    return store.add_record(student, day, **values)


def followups(store, record):
    r = store.get_record(record.id)
    return r.zh_followup, r.en_followup


def test_a_group_session_held_alone_is_noted_in_both_follow_ups(store):
    todd = therapy(store, "Todd")
    assert (todd.zh_followup, todd.en_followup) == (f"{NO_GROUP_NOTE}\n拉拉鍊。", f"{NO_GROUP_NOTE}\nZippers.")


def test_a_second_group_student_at_the_same_time_takes_the_note_out_of_both(store):
    todd = therapy(store, "Todd")
    amy = therapy(store, "Amy")
    assert followups(store, todd) == followups(store, amy) == ("拉拉鍊。", "Zippers.")


def test_the_note_comes_back_when_the_other_student_moves_or_is_deleted(store):
    todd = therapy(store, "Todd")
    amy = therapy(store, "Amy")
    store.update_record(amy.id, start_time="10:00")
    assert followups(store, todd)[1] == f"{NO_GROUP_NOTE}\nZippers."
    assert followups(store, amy)[1] == f"{NO_GROUP_NOTE}\nZippers."
    store.update_record(amy.id, start_time="13:30")
    assert followups(store, todd)[1] == "Zippers."
    store.move_record(amy.id, NOV_11)
    assert followups(store, todd)[1] == f"{NO_GROUP_NOTE}\nZippers."
    store.move_record(amy.id, NOV_10)
    store.delete_record(amy.id)
    assert followups(store, todd)[1] == f"{NO_GROUP_NOTE}\nZippers."


def test_an_absent_group_partner_does_not_count(store):
    todd = therapy(store, "Todd")
    therapy(store, "Amy", session_type="Absent Student", zh_followup="", en_followup="")
    assert followups(store, todd)[1] == f"{NO_GROUP_NOTE}\nZippers."


def test_an_individual_student_is_not_noted(store):
    todd = therapy(store, "Todd", session_mode="individual")
    assert followups(store, todd) == ("拉拉鍊。", "Zippers.")


def test_a_group_plan_student_s_one_to_one_session_is_noted_and_unnoted_with_the_plan(store):
    todd = therapy(store, "Todd", session_mode="individual")
    store.set_profile(todd.student_id, StudentProfile(group=True))
    assert followups(store, todd)[1] == f"{NO_GROUP_NOTE}\nZippers."
    store.set_profile(todd.student_id, StudentProfile(group=False))
    assert followups(store, todd)[1] == "Zippers."


def test_saving_again_does_not_add_it_twice(store):
    todd = therapy(store, "Todd")
    store.update_record(todd.id, en_followup=f"{NO_GROUP_NOTE}\nZippers and buttons.")
    store.update_record(todd.id, en_text="Worked on grasp.")
    assert followups(store, todd)[1] == f"{NO_GROUP_NOTE}\nZippers and buttons."


def test_an_empty_follow_up_gets_the_note_alone(store):
    todd = therapy(store, "Todd", zh_followup="", en_followup="")
    assert followups(store, todd) == (NO_GROUP_NOTE, NO_GROUP_NOTE)


def test_the_note_alone_is_no_follow_up(store):
    todd = store.get_record(therapy(store, "Todd", zh_followup="", en_followup="").id)
    assert "followup" in missing_parts(todd, (), today=NOV_11)


def test_with_and_without_the_note():
    assert with_group_note(f"Zippers.\n{NO_GROUP_NOTE}") == f"{NO_GROUP_NOTE}\nZippers."
    assert without_group_note(f"{NO_GROUP_NOTE}\nZippers.") == "Zippers."
    assert without_group_note("  Zippers.\n") == "  Zippers.\n"


def test_the_note_is_not_sent_for_translation_and_comes_back_after_import(store):

    todd = therapy(store, "Todd", en_followup="")
    result = export_range(store, NOV_10, NOV_10, Pipeline())
    assert NO_GROUP_NOTE not in result.text
    pasted = result.text.replace("拉拉鍊。", "Zippers and buttons.")
    preview = preview_import(store, pasted)
    assert not preview.items[0].overwrites
    apply_import(store, preview)
    assert followups(store, todd)[1] == f"{NO_GROUP_NOTE}\nZippers and buttons."
