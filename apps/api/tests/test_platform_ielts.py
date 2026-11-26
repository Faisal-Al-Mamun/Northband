from app.agents.tools import analyze_text
from app.content.clinic_bank import CLINIC_QUESTIONS, CLINIC_S1, CLINIC_S2, CLINIC_S3, CLINIC_S4
from app.content.fog_bank import (
    FOG_DIAGRAM_QUESTIONS,
    FOG_FORM_QUESTIONS,
    FOG_MAP_QUESTIONS,
    FOG_MATCH_QUESTIONS,
    FOG_QUESTIONS,
    FOG_S1,
    FOG_S2,
    FOG_S3,
    FOG_S4,
)
from app.content.ice_bank import (
    ICE_CLASS_QUESTIONS,
    ICE_FLOW_QUESTIONS,
    ICE_NOTES_QUESTIONS,
    ICE_QUESTIONS,
    ICE_S1,
    ICE_S2,
    ICE_S3,
    ICE_S4,
    ICE_SUMMARY_QUESTIONS,
)
from app.content.rope_bank import (
    ROPE_DIAGRAM_QUESTIONS,
    ROPE_MAP_QUESTIONS,
    ROPE_QUESTIONS,
    ROPE_S1,
    ROPE_S2,
    ROPE_S3,
    ROPE_S4,
    ROPE_SENTENCE_QUESTIONS,
    ROPE_TABLE_QUESTIONS,
)
from app.content.oyster_bank import (
    OYSTER_FLOW_QUESTIONS,
    OYSTER_FORM_QUESTIONS,
    OYSTER_MATCH_QUESTIONS,
    OYSTER_MCQ_QUESTIONS,
    OYSTER_QUESTIONS,
    OYSTER_S1,
    OYSTER_S2,
    OYSTER_S3,
    OYSTER_S4,
)
from app.content.salt_bank import (
    SALT_CLASS_QUESTIONS,
    SALT_MAP_QUESTIONS,
    SALT_QUESTIONS,
    SALT_S1,
    SALT_S2,
    SALT_S3,
    SALT_S4,
    SALT_SHORT_QUESTIONS,
    SALT_SUMMARY_QUESTIONS,
)
from app.content.mill_bank import (
    MILL_MAP_QUESTIONS,
    MILL_MCQ_QUESTIONS,
    MILL_NOTES_QUESTIONS,
    MILL_QUESTIONS,
    MILL_S1,
    MILL_S2,
    MILL_S3,
    MILL_S4,
    MILL_SENTENCE_QUESTIONS,
)
from app.content.oast_bank import (
    OAST_CLASS_QUESTIONS,
    OAST_FORM_QUESTIONS,
    OAST_MAP_QUESTIONS,
    OAST_QUESTIONS,
    OAST_S1,
    OAST_S2,
    OAST_S3,
    OAST_S4,
    OAST_SUMMARY_QUESTIONS,
)
from app.content.cider_bank import (
    CIDER_FLOW_QUESTIONS,
    CIDER_MAP_QUESTIONS,
    CIDER_MCQ_QUESTIONS,
    CIDER_QUESTIONS,
    CIDER_S1,
    CIDER_S2,
    CIDER_S3,
    CIDER_S4,
    CIDER_TABLE_QUESTIONS,
)
from app.content.osier_bank import (
    OSIER_DIAGRAM_QUESTIONS,
    OSIER_FLOW_QUESTIONS,
    OSIER_MATCH_QUESTIONS,
    OSIER_QUESTIONS,
    OSIER_S1,
    OSIER_S2,
    OSIER_S3,
    OSIER_S4,
    OSIER_SHORT_QUESTIONS,
)
from app.content.lime_bank import (
    LIME_DIAGRAM_QUESTIONS,
    LIME_MAP_QUESTIONS,
    LIME_MATCH_QUESTIONS,
    LIME_NOTES_QUESTIONS,
    LIME_QUESTIONS,
    LIME_S1,
    LIME_S2,
    LIME_S3,
    LIME_S4,
)
from app.content.reed_bank import (
    REED_CLASS_QUESTIONS,
    REED_FLOW_QUESTIONS,
    REED_QUESTIONS,
    REED_S1,
    REED_S2,
    REED_S3,
    REED_S4,
    REED_SUMMARY_QUESTIONS,
    REED_TABLE_QUESTIONS,
)
from app.content.clamp_bank import (
    CLAMP_CLASS_QUESTIONS,
    CLAMP_DIAGRAM_QUESTIONS,
    CLAMP_FLOW_QUESTIONS,
    CLAMP_FORM_QUESTIONS,
    CLAMP_QUESTIONS,
    CLAMP_S1,
    CLAMP_S2,
    CLAMP_S3,
    CLAMP_S4,
)
from app.content.peat_bank import (
    PEAT_FLOW_QUESTIONS,
    PEAT_MAP_QUESTIONS,
    PEAT_QUESTIONS,
    PEAT_S1,
    PEAT_S2,
    PEAT_S3,
    PEAT_S4,
    PEAT_SHORT_QUESTIONS,
    PEAT_SUMMARY_QUESTIONS,
)
from app.content.charcoal_bank import (
    CHARCOAL_FLOW_QUESTIONS,
    CHARCOAL_MAP_QUESTIONS,
    CHARCOAL_NOTES_QUESTIONS,
    CHARCOAL_QUESTIONS,
    CHARCOAL_S1,
    CHARCOAL_S2,
    CHARCOAL_S3,
    CHARCOAL_S4,
    CHARCOAL_SUMMARY_QUESTIONS,
)
from app.content.pilchard_bank import (
    PILCHARD_FLOW_QUESTIONS,
    PILCHARD_FORM_QUESTIONS,
    PILCHARD_MAP_QUESTIONS,
    PILCHARD_QUESTIONS,
    PILCHARD_S1,
    PILCHARD_S2,
    PILCHARD_S3,
    PILCHARD_S4,
    PILCHARD_SUMMARY_QUESTIONS,
)
from app.content.slate_bank import (
    SLATE_MAP_QUESTIONS,
    SLATE_MATCH_QUESTIONS,
    SLATE_QUESTIONS,
    SLATE_S1,
    SLATE_S2,
    SLATE_S3,
    SLATE_S4,
    SLATE_SHORT_QUESTIONS,
    SLATE_SUMMARY_QUESTIONS,
)
from app.content.tin_bank import (
    TIN_CLASS_QUESTIONS,
    TIN_DIAGRAM_QUESTIONS,
    TIN_MAP_QUESTIONS,
    TIN_QUESTIONS,
    TIN_S1,
    TIN_S2,
    TIN_S3,
    TIN_S4,
    TIN_TABLE_QUESTIONS,
)
from app.content.library_bank import LIBRARY_QUESTIONS, LIBRARY_S1, LIBRARY_S2, LIBRARY_S3, LIBRARY_S4
from app.content.listening_bank import (
    all_listening_scripts,
    CAMPUS_QUESTIONS,
    CAMPUS_S2,
    CHOOSE_TWO_QUESTIONS,
    CHOOSE_TWO_S3,
    DESK_QUESTIONS,
    DESK_S1,
    FERRY_QUESTIONS,
    FERRY_S2,
    HARBOUR_QUESTIONS,
    MATCH_QUESTIONS,
    NUMBERS_S1,
    PASS_QUESTIONS,
    PASS_S4,
    GARDEN_QUESTIONS,
    GARDEN_S2,
    HOUSING_QUESTIONS,
    HOUSING_S1,
    HOUSING_S2,
    HOUSING_S3,
    HOUSING_S4,
    LECTURE_QUESTIONS,
    LECTURE_S4,
    SEMINAR_S3,
    QUAY_QUESTIONS,
    PIER_QUESTIONS,
    MUSEUM_QUESTIONS,
    MUSEUM_S1,
    WHARF_QUESTIONS,
    WHARF_S2,
    BRIEF_QUESTIONS,
    TIDAL_QUESTIONS,
    TIDAL_S4,
    LANE_QUESTIONS,
    DOCK_QUESTIONS,
    KITCHEN_QUESTIONS,
    KITCHEN_S1,
    NURSERY_QUESTIONS,
    NURSERY_S2,
    CLUB_QUESTIONS,
    CLUB_S3,
    LIGHTING_QUESTIONS,
    LIGHTING_S4,
    GATE_QUESTIONS,
    RAIN_QUESTIONS,
    PIT_QUESTIONS,
    PIT_S1,
    PIT_S2,
    PIT_MAP_QUESTIONS,
    BASIN_QUESTIONS,
    MIST_QUESTIONS,
    MIST_S1,
    MIST_S2,
    MIST_MAP_QUESTIONS,
    MIST_LECTURE_QUESTIONS,
    KIOSK_QUESTIONS,
    LOCK_QUESTIONS,
    LOCK_S4,
    BAY_QUESTIONS,
    BAY_S1,
    BAY_S2,
    BAY_MAP_QUESTIONS,
    YARD_QUESTIONS,
    CODE_QUESTIONS,
    CODE_S2,
    FRIDGE_QUESTIONS,
    FRIDGE_S1,
    FRIDGE_S2,
    FRIDGE_MAP_QUESTIONS,
    FRIDGE_LECTURE_QUESTIONS,
    PORCH_QUESTIONS,
    LOFT_NOTES_QUESTIONS,
    LOFT_MAP_QUESTIONS,
    LOFT_LECTURE_QUESTIONS,
    LOFT_QUESTIONS,
    LOFT_S1,
    LOFT_S2,
    LOFT_S3,
    MIST_S3,
    BAY_S3,
    FRIDGE_S3,
    MATCH_S3,
    BRIEF_S3,
    HUB_NOTES_QUESTIONS,
    HUB_MAP_QUESTIONS,
    HUB_LECTURE_QUESTIONS,
    HUB_QUESTIONS,
    HUB_S1,
    HUB_S2,
    HUB_S3,
    WASH_FORM_QUESTIONS,
    WASH_S1,
    WASH_S2,
    WASH_TABLE_QUESTIONS,
    WASH_MATCH_QUESTIONS,
    WASH_S3,
    WASH_S4,
    WASH_FLOW_QUESTIONS,
    STACK_QUESTIONS,
    KILN_NOTES_QUESTIONS,
    KILN_S1,
    KILN_S2,
    KILN_S2_QUESTIONS,
    KILN_S3_QUESTIONS,
    KILN_S4_QUESTIONS,
    KILN_QUESTIONS,
    KILN_S3,
    KILN_S4,
    DOME_FORM_QUESTIONS,
    DOME_S1,
    DOME_MAP_QUESTIONS,
    DOME_BRIEF_QUESTIONS,
    DOME_LECTURE_QUESTIONS,
    DOME_QUESTIONS,
    DOME_S2,
    DOME_S3,
    DOME_S4,
    STAKE_SHORT_QUESTIONS,
    STAKE_DIAGRAM_QUESTIONS,
    STAKE_CLASS_QUESTIONS,
    STAKE_SENTENCE_QUESTIONS,
    STAKE_QUESTIONS,
    STAKE_S1,
    STAKE_S2,
    STAKE_S3,
    STAKE_S4,
    LOOM_TABLE_QUESTIONS,
    LOOM_FLOW_QUESTIONS,
    LOOM_MATCH_QUESTIONS,
    LOOM_SUMMARY_QUESTIONS,
    LOOM_QUESTIONS,
    LOOM_S1,
    LOOM_S2,
    LOOM_S3,
    LOOM_S4,
    GRASS_NOTES_QUESTIONS,
    GRASS_MAP_QUESTIONS,
    GRASS_MATCH_QUESTIONS,
    GRASS_FLOW_QUESTIONS,
    GRASS_QUESTIONS,
    GRASS_S1,
    GRASS_S2,
    GRASS_S3,
    GRASS_S4,
    RIVERSIDE_QUESTIONS,
    SEMINAR_QUESTIONS,
    SPORTS_QUESTIONS,
    SPORTS_S1,
)
from app.progress.exam_plan import exam_week_plan, weakest_focus
from app.content.prompt_bank import CURATED_SPEAKING, CURATED_WRITING
from app.content.reading_bank import (
    AC_P1,
    AC_P2,
    AC_P3,
    AC_P4,
    AC_P5,
    AC_P6,
    AC_P7,
    AC_P8,
    AC_P9,
    AC_P10,
    AC_P11,
    AC_P12,
    AC_P13,
    AC_P14,
    AC_P15,
    AC_P16,
    AC_P17,
    AC_P18,
    AC_P19,
    AC_P20,
    AC_P21,
    AC_P22,
    AC_P23,
    AC_P24,
    AC_P25,
    AC_P26,
    AC_P27,
    AC_P28,
    AC_P29,
    AC_P30,
    AC_P31,
    AC_P32,
    AC_P33,
    AC_P34,
    AC_P35,
    AC_P36,
    AC_P37,
    AC_P38,
    AC_P39,
    AC_P40,
    AC_P41,
    AC_P42,
    AC_P43,
    AC_P44,
    AC_P45,
    AC_P46,
    AC_P47,
    AC_P48,
    AC_P49,
    AC_P50,
    AC_P51,
    AC_P52,
    AC_P53,
    AC_P54,
    AC_P55,
    AC_P56,
    AC_P57,
    AC_P58,
    AC_P59,
    AC_P60,
    AC_P61,
    AC_P62,
    AC_P63,
    AC_P64,
    AC_P65,
    AC_P66,
    AC_P67,
    AC_P68,
    AC_P69,
    AC_P70,
    AC_P71,
    AC_P72,
    AC_P73,
    AC_P74,
    AC_P75,
    AC_P76,
    AC_P77,
    AC_P78,
    AC_P79,
    AC_P80,
    AC_P81,
    AC_P82,
    AC_P83,
    AC_P84,
    AC_P85,
    AC_P86,
    AC_P87,
    AC_P88,
    AC_P89,
    AC_P90,
    AC_P91,
    AC_P92,
    AC_P93,
    AC_P94,
    AC_P95,
    AC_P96,
    AC_P97,
    AC_P98,
    AC_P99,
    AC_P100,
    AC_P101,
    AC_P102,
    AC_P103,
    AC_P104,
    AC_P105,
    AC_P106,
    AC_P107,
    AC_P108,
    AC_P109,
    AC_P110,
    AC_P111,
    AC_P112,
    GT_S3,
    GT_S6,
    GT_S27,
    GT_S30,
    GT_S31,
    GT_S34,
    GT_S35,
    GT_S36,
    GT_S38,
    GT_S39,
    GT_S40,
    GT_S42,
    GT_S43,
    GT_S44,
    GT_S46,
    GT_S47,
    GT_S48,
    GT_S50,
    GT_S51,
    GT_S52,
    GT_S54,
    GT_S55,
    GT_S56,
    GT_S58,
    GT_S59,
    GT_S60,
    GT_S62,
    GT_S63,
    GT_S64,
    GT_S66,
    GT_S67,
    GT_S68,
    GT_S70,
    GT_S71,
    GT_S72,
    GT_S74,
    GT_S75,
    GT_S76,
    GT_S78,
    GT_S79,
    GT_S80,
    GT_S81,
    GT_S82,
    GT_S83,
    GT_S84,
    GT_S85,
    GT_S86,
    GT_S87,
    GT_S90,
    GT_S91,
    GT_S94,
    GT_S95,
    GT_S98,
    GT_S99,
    GT_S102,
    GT_S103,
    GT_S106,
    GT_S107,
    GT_S110,
    GT_S111,
    GT_S114,
    GT_S115,
    GT_S118,
    GT_S119,
    GT_S122,
    GT_S123,
    GT_S126,
    GT_S127,
    GT_S130,
    GT_S131,
    GT_S134,
    GT_S135,
    GT_S138,
    GT_S139,
    GT_S142,
    GT_S143,
    GT_S147,
    GT_S150,
    GT_S146,
    GT_S76,
    GT_S78,
    GT_S7,
    GT_S8,
    GT_S9,
    GT_S10,
    GT_S11,
    GT_S12,
    GT_S13,
    GT_S17,
    GT_S18,
    GT_S22,
    GT_S23,
    GT_S26,
)
from app.content.validators import ALLOWED_QTYPES, validate_question
from app.eval.gold_set import GOLD_SPEAKING, GOLD_WRITING
from app.scoring.objective import grade_item
from app.scoring.raw_to_band import recency_weighted_band
from app.services.audio_stems import recording_stems_for, speech_stem_for
from types import SimpleNamespace


def test_listening_papers_have_no_tfng() -> None:
    for bank in (
        CAMPUS_QUESTIONS,
        HOUSING_QUESTIONS,
        CLINIC_QUESTIONS,
        LIBRARY_QUESTIONS,
        RIVERSIDE_QUESTIONS,
        HARBOUR_QUESTIONS,
        QUAY_QUESTIONS,
        PIER_QUESTIONS,
        DOCK_QUESTIONS,
    ):
        assert len(bank) == 40
        assert not any(item["qtype"] == "tfng" for item in bank)


def test_sports_drill_is_a_section1_form() -> None:
    assert len(SPORTS_QUESTIONS) == 10
    assert not any(item["qtype"] == "tfng" for item in SPORTS_QUESTIONS)
    assert all(item.get("options", {}).get("form") for item in SPORTS_QUESTIONS)
    assert "Farouk" in {item["canonical"] for item in SPORTS_QUESTIONS}


def test_garden_drill_is_a_section2_map() -> None:
    assert len(GARDEN_QUESTIONS) == 10
    mapped = [item for item in GARDEN_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) >= 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}


def test_seminar_drill_is_section3() -> None:
    assert len(SEMINAR_QUESTIONS) == 10
    assert not any(item["qtype"] == "tfng" for item in SEMINAR_QUESTIONS)
    assert "QGIS" in {item["canonical"] for item in SEMINAR_QUESTIONS} or any(
        item["canonical"] == "C" and "QGIS" in " ".join(item.get("options", {}).get("choices") or [])
        for item in SEMINAR_QUESTIONS
    )


def test_soils_lecture_is_section4() -> None:
    assert len(LECTURE_QUESTIONS) == 10
    assert not any(item["qtype"] == "tfng" for item in LECTURE_QUESTIONS)
    assert any(item["canonical"] == "8" for item in LECTURE_QUESTIONS)


def test_pass_drill_is_a_section4_flowchart() -> None:
    assert len(PASS_QUESTIONS) == 10
    assert all(item["qtype"] == "flowchart_completion" for item in PASS_QUESTIONS)
    assert all(item.get("options", {}).get("flowchart") for item in PASS_QUESTIONS)
    assert "NB-2" in {item["canonical"] for item in PASS_QUESTIONS}


def test_ferry_drill_is_a_section2_table() -> None:
    assert len(FERRY_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in FERRY_QUESTIONS)
    assert all(item.get("options", {}).get("table") for item in FERRY_QUESTIONS)
    assert "7:15" in {item["canonical"] for item in FERRY_QUESTIONS}


def test_desk_drill_is_a_section1_form() -> None:
    assert len(DESK_QUESTIONS) == 10
    assert all(item.get("options", {}).get("form") for item in DESK_QUESTIONS)
    assert "Vogt" in {item["canonical"] for item in DESK_QUESTIONS}
    assert not any(item["qtype"] == "tfng" for item in DESK_QUESTIONS)


def test_choose_two_drill_uses_mcq_multi() -> None:
    assert any(item["qtype"] == "mcq_multi" for item in CHOOSE_TWO_QUESTIONS)
    assert not any(item["qtype"] == "tfng" for item in CHOOSE_TWO_QUESTIONS)


def test_riverside_paper_is_a_full_listening_exam() -> None:
    assert len(RIVERSIDE_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in RIVERSIDE_QUESTIONS)
    assert {item.get("audio_order") for item in RIVERSIDE_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in RIVERSIDE_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in RIVERSIDE_QUESTIONS)


def test_listening_script_catalog_covers_exam_stems() -> None:
    stems = {row["stem"] for row in all_listening_scripts()}
    assert {
        "listening_desk_s1",
        "listening_museum_s1",
        "listening_wharf_s2",
        "listening_tidal_s4",
        "listening_clinic_s1",
        "listening_library_s4",
        "listening_kitchen_s1",
        "listening_nursery_s2",
        "listening_club_s3",
        "listening_lighting_s4",
        "listening_gate_s4",
        "listening_rain_s4",
        "listening_pit_s1",
        "listening_pit_s2",
    } <= stems


def test_harbour_paper_is_a_full_listening_exam() -> None:
    assert len(HARBOUR_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in HARBOUR_QUESTIONS)
    assert {item.get("audio_order") for item in HARBOUR_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in HARBOUR_QUESTIONS)
    assert any(item.get("options", {}).get("table") for item in HARBOUR_QUESTIONS)
    assert any(item["qtype"] == "mcq_multi" for item in HARBOUR_QUESTIONS)
    assert any(item.get("options", {}).get("flowchart") for item in HARBOUR_QUESTIONS)
    assert [item["number"] for item in HARBOUR_QUESTIONS] == list(range(1, 41))


def test_match_drill_is_section3_speakers() -> None:
    assert len(MATCH_QUESTIONS) == 10
    assert sum(1 for item in MATCH_QUESTIONS if item["qtype"] == "matching_features") >= 7
    assert "C" in {item["canonical"] for item in MATCH_QUESTIONS}


def test_quay_paper_is_a_full_listening_exam() -> None:
    assert len(QUAY_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in QUAY_QUESTIONS)
    assert {item.get("audio_order") for item in QUAY_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in QUAY_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in QUAY_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in QUAY_QUESTIONS)
    assert [item["number"] for item in QUAY_QUESTIONS] == list(range(1, 41))


def test_museum_drill_is_a_section1_form() -> None:
    assert len(MUSEUM_QUESTIONS) == 10
    assert all(item.get("options", {}).get("form") for item in MUSEUM_QUESTIONS)
    assert "Okeke" in {item["canonical"] for item in MUSEUM_QUESTIONS}


def test_wharf_drill_is_a_section2_map() -> None:
    assert len(WHARF_QUESTIONS) == 10
    mapped = [item for item in WHARF_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) >= 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}


def test_brief_drill_is_section3_speakers() -> None:
    assert len(BRIEF_QUESTIONS) == 10
    assert sum(1 for item in BRIEF_QUESTIONS if item["qtype"] == "matching_features") >= 7
    assert "C" in {item["canonical"] for item in BRIEF_QUESTIONS}


def test_tidal_lecture_is_section4() -> None:
    assert len(TIDAL_QUESTIONS) == 10
    assert any(item["canonical"] == "90" for item in TIDAL_QUESTIONS)
    assert not any(item["qtype"] == "tfng" for item in TIDAL_QUESTIONS)


def test_pier_paper_is_a_full_listening_exam() -> None:
    assert len(PIER_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in PIER_QUESTIONS)
    assert {item.get("audio_order") for item in PIER_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in PIER_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in PIER_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in PIER_QUESTIONS)
    assert [item["number"] for item in PIER_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in PIER_QUESTIONS if item.get("options", {}).get("map"))


def test_gate_diagram_uses_word_labels() -> None:
    assert len(GATE_QUESTIONS) == 10
    labelled = [item for item in GATE_QUESTIONS if item.get("options", {}).get("diagram")]
    assert len(labelled) == 6
    assert all(item["qtype"] == "diagram_label" for item in labelled)
    assert all(item.get("word_limit") == 2 for item in labelled)
    assert {item["canonical"] for item in labelled} == {
        "silt trap",
        "hinges",
        "lookout",
        "tide gauge",
        "inner road",
        "night corridor",
    }
    assert GATE_QUESTIONS[6]["canonical"] == "B"
    assert GATE_QUESTIONS[8]["canonical"] == "published rule"
    assert grade_item(qtype="diagram_label", student_answer="silt trap", canonical="silt trap")["correct"] is True
    assert grade_item(qtype="diagram_label", student_answer="tourist pontoon", canonical="silt trap")["correct"] is False


def test_rain_summary_is_a_section4_lecture() -> None:
    assert len(RAIN_QUESTIONS) == 10
    summarised = [item for item in RAIN_QUESTIONS if item["qtype"] == "summary_completion"]
    assert len(summarised) == 6
    assert all(item.get("word_limit") == 2 for item in summarised)
    assert {item["canonical"] for item in summarised} == {
        "kerb inlet",
        "mulch layer",
        "engineered soil",
        "underdrain",
        "overflow weir",
        "shade tree",
    }
    assert RAIN_QUESTIONS[6]["canonical"] == "B"
    assert RAIN_QUESTIONS[8]["canonical"] == "3"
    assert grade_item(qtype="summary_completion", student_answer="flower bed", canonical="kerb inlet")["correct"] is False
    assert grade_item(qtype="summary_completion", student_answer="kerb inlet", canonical="kerb inlet")["correct"] is True


def test_pit_form_is_section1() -> None:
    assert len(PIT_QUESTIONS) == 10
    assert any(item.get("options", {}).get("form") for item in PIT_QUESTIONS)
    assert any(item["canonical"] == "Malik" for item in PIT_QUESTIONS)
    assert any(item["canonical"] == "RG-2" for item in PIT_QUESTIONS)


def test_helen_desk_section1s_are_unique_conversations() -> None:
    clone = "volunteer desk, this is Helen."
    for script in (PIT_S1, MIST_S1, BAY_S1):
        assert len(script.split()) >= 180
        assert clone not in script
        assert "Resident:" in script
        assert "Clerk:" in script
    assert "Priya" in PIT_S1
    assert "Tomas" in MIST_S1
    assert "Rhea" in BAY_S1
    assert "07700 419228" in PIT_S1
    assert "07700 551819" in MIST_S1
    assert "07700 662117" in BAY_S1


def test_civic_map_tours_are_unique() -> None:
    clone = "Please look at the plan while I talk."
    for script in (
        PIT_S2,
        MIST_S2,
        BAY_S2,
        FRIDGE_S2,
        LOFT_S2,
        HUB_S2,
        DOME_S2,
        GARDEN_S2,
        GRASS_S2,
        WHARF_S2,
        NURSERY_S2,
    ):
        assert len(script.split()) >= 180
        assert clone not in script
    assert "Priya" in PIT_S2 and "shade tree" in PIT_S2
    assert "Tomas" in MIST_S2 and "ticket pole" in MIST_S2
    assert "Rhea" in BAY_S2 and "Window 7" in BAY_S2
    assert "harvest box" in FRIDGE_S2 and "Hatch 2" in FRIDGE_S2
    assert "souvenir kit box" in LOFT_S2 and "nine ten" in LOFT_S2
    assert "souvenir rack" in HUB_S2 and "seven forty" in HUB_S2
    assert "postcard rack" in DOME_S2 and "ten twenty" in DOME_S2
    assert "seedling swap" in GARDEN_S2
    assert "plastic seaweed display" in GRASS_S2
    assert "splice talk" in WHARF_S2
    assert "parent badge" in NURSERY_S2


def test_civic_booking_section1s_are_unique_conversations() -> None:
    clone = "thank you. Which"
    for script in (FRIDGE_S1, LOFT_S1, HUB_S1, WASH_S1):
        assert len(script.split()) >= 180
        assert clone not in script
        assert "Resident:" in script
        assert "Clerk:" in script
    assert "harvest box" in FRIDGE_S1
    assert "souvenir kit box" in LOFT_S1
    assert "Sunday cargo" in HUB_S1
    assert "craft photograph" in WASH_S1
    assert "07700 663311" in FRIDGE_S1
    assert "07700 884422" in LOFT_S1
    assert "07700 995533" in HUB_S1
    assert "07700 112233" in WASH_S1


def test_science_booking_section1s_are_unique_conversations() -> None:
    clone = "thank you. Which"
    for script in (KILN_S1, DOME_S1):
        assert len(script.split()) >= 180
        assert clone not in script
        assert "Clerk:" in script
    assert "Potter:" in KILN_S1
    assert "Visitor:" in DOME_S1
    assert "Night kiln NK-3" in KILN_S1
    assert "Telescope TO-5" in DOME_S1
    assert "07700 886644" in KILN_S1
    assert "07700 773311" in DOME_S1
    assert "Hatch 8" in KILN_S1
    assert "Hatch 6" in DOME_S1


def test_issue_table_talks_are_unique() -> None:
    clone = "Please look at the issue table while"
    for script in (FERRY_S2, CODE_S2, WASH_S2, LOOM_S1):
        assert len(script.split()) >= 180
        assert clone not in script
        assert "Please look at the summer timetable" not in script
    assert "open pontoon" in FERRY_S2
    assert "helmet shelf" in CODE_S2
    assert "bag shelf" in WASH_S2
    assert "warp beam" in LOOM_S1


def test_remaining_short_talks_are_exam_length() -> None:
    for script in (NUMBERS_S1, KILN_S2):
        assert len(script.split()) >= 180
    for script in (SEMINAR_S3, CHOOSE_TWO_S3, CLUB_S3, WASH_S3, PASS_S4, LOCK_S4):
        assert len(script.split()) >= 220
    assert "stairwell C" in NUMBERS_S1
    assert "Hatch 8" in KILN_S2
    assert "Seminar room C" in SEMINAR_S3
    assert "hospital clock-out" in CHOOSE_TWO_S3
    assert "form BC-5" in CLUB_S3
    assert "coin hopper" in WASH_S3
    assert "form NB-2" in PASS_S4
    assert "form NL-5" in LOCK_S4


def test_desk_clinic_bookings_are_unique_conversations() -> None:
    clone = "I'd like to book"
    for script in (DESK_S1, MUSEUM_S1, CLINIC_S1):
        assert len(script.split()) >= 180
        assert clone not in script
    assert "Please look at the plan" not in CLINIC_S2
    assert len(CLINIC_S2.split()) >= 180
    assert "red kiosk" in DESK_S1
    assert "bronze door" in MUSEUM_S1
    assert "Dr Hale" in CLINIC_S1
    assert "tidal mills" in CLINIC_S2


def test_library_sports_kitchen_talks_are_unique() -> None:
    from pathlib import Path

    clone = "I'd like"
    for script in (LIBRARY_S1, SPORTS_S1, KITCHEN_S1):
        assert len(script.split()) >= 180
        assert clone not in script
    assert "Welcome to the Riverside Workshop" not in LIBRARY_S2
    assert len(LIBRARY_S2.split()) >= 180
    assert len(LIBRARY_S3.split()) >= 220
    assert "researcher card" in LIBRARY_S1
    assert "safe routing" in LIBRARY_S2
    assert "Scopus" in LIBRARY_S3
    assert "evening swim" in SPORTS_S1
    assert "form C-K-2" in KITCHEN_S1
    seed = Path(__file__).resolve().parents[1] / "app" / "seed_content.py"
    assert "Cafe surveys at 11 a.m." not in seed.read_text(encoding="utf-8")


def test_housing_and_clinic_seminars_are_unique() -> None:
    clone = "I will not take a USB on the day."
    assert clone not in HOUSING_S3
    for script in (HOUSING_S1, HOUSING_S2):
        assert len(script.split()) >= 180
    for script in (HOUSING_S3, CLINIC_S3):
        assert len(script.split()) >= 220
    assert "Welcome to the Riverside cycle-hire briefing" not in HOUSING_S2
    assert "Maple Street" in HOUSING_S1
    assert "yellow board" in HOUSING_S2
    assert "housing density" in HOUSING_S3
    assert "tidal energy" in CLINIC_S3
    assert "I'd like" not in HOUSING_S1


def test_foundation_lectures_are_unique_exam_length() -> None:
    clone = "I want three numbers"
    for script in (HOUSING_S4, CLINIC_S4, LIBRARY_S4, CAMPUS_S2):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "I want three figures" not in script
        assert "I will not take a USB" not in script
    assert "Welcome to Northfield campus" not in CAMPUS_S2
    assert "four hundred metres" in HOUSING_S4
    assert "chapter eight" in CLINIC_S4
    assert "twenty-one days" in LIBRARY_S4
    assert "blue kiosk" in CAMPUS_S2


def test_remaining_s4_lectures_are_unique() -> None:
    clone = "I want you to remember"
    for script in (LECTURE_S4, TIDAL_S4, LIGHTING_S4, PASS_S4, LOCK_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "contractor brochure I criticised" not in script
    assert "eight cubic metres" in LECTURE_S4
    assert "pedestrian underpass" in TIDAL_S4
    assert "night nursery" in LIGHTING_S4
    assert "form NB-2" in PASS_S4
    assert "shade sails" in LOCK_S4


def test_remaining_short_science_talks_are_exam_length() -> None:
    clone = "Cafe surveys at eleven"
    for script in (STAKE_S1, STAKE_S2, STAKE_S3, STAKE_S4, WASH_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "I'd like to book" not in script
    assert "Voss" in STAKE_S1
    assert "snow collar" in STAKE_S2
    assert "souvenir-flag count" in STAKE_S3
    assert "ice budget" in STAKE_S4
    assert "Window 5" in WASH_S4


def test_science_lectures_drop_cafe_survey_clone() -> None:
    for row in all_listening_scripts():
        assert "Cafe surveys at eleven" not in row["transcript"], row["stem"]
    assert "glaze budget" in KILN_S4
    assert "lens budget" in DOME_S4
    assert "mill budget" in LOOM_S2
    assert "dawn warp" in LOOM_S4
    for script in (STAKE_S1, STAKE_S2, STAKE_S3, STAKE_S4, WASH_S4, KILN_S4, DOME_S4, LOOM_S2, LOOM_S4, GRASS_S4):
        assert "painted crate that asks" not in script
    assert "jammed WH-7 drum" in WASH_S4
    assert "jammed glaze 2C" in KILN_S4
    assert "jammed lens 5C" in DOME_S4
    assert "empty west-bay plot" in GRASS_S4


def test_fog_section1_is_a_form_conversation() -> None:
    assert len(FOG_FORM_QUESTIONS) == 10
    assert all(item.get("options", {}).get("form") for item in FOG_FORM_QUESTIONS)
    assert not any(item.get("options", {}).get("notes") for item in FOG_FORM_QUESTIONS)
    assert "Clerk:" in FOG_S1
    assert "Keeper:" in FOG_S1
    assert "I'd like to book" not in FOG_S1
    assert any(item["canonical"] == "Quaye" for item in FOG_FORM_QUESTIONS)
    assert any(item["canonical"] == "FH-7" for item in FOG_FORM_QUESTIONS)
    assert any(item["canonical"] == "East Horn" for item in FOG_FORM_QUESTIONS)


def test_fog_section2_is_a_unique_map() -> None:
    mapped = [item for item in FOG_MAP_QUESTIONS if item["qtype"] == "diagram_label"]
    assert len(mapped) == 7
    assert all(item.get("options", {}).get("unique") for item in mapped)
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}


def test_fog_section3_uses_each_letter_once() -> None:
    matched = [item for item in FOG_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D", "E", "F", "G"}
    assert sum(1 for item in FOG_MATCH_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_fog_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (FOG_S1, FOG_S2, FOG_S3, FOG_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(FOG_QUESTIONS) == 40
    assert [item["number"] for item in FOG_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in FOG_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "diagram_label" for item in FOG_DIAGRAM_QUESTIONS[:7])
    assert any(item["canonical"] == "reed plate" for item in FOG_DIAGRAM_QUESTIONS)
    assert len(AC_P62.split()) >= 700
    assert len(AC_P63.split()) >= 700
    assert len(AC_P64.split()) >= 700
    assert len(GT_S86.split()) >= 700
    assert "FH-7" in AC_P62
    assert "2.4 kilometres" in AC_P63
    assert "sixteen-day" in AC_P64.lower()
    assert "East Horn" in GT_S83
    assert "painted crate asked neighbours to be kind" not in AC_P62
    from pathlib import Path

    reading = Path(__file__).resolve().parents[1].joinpath("app/content/reading_bank.py").read_text(encoding="utf-8")
    assert "painted crate asked neighbours to be kind" not in reading


def test_ice_section1_is_notes_not_a_form() -> None:
    assert len(ICE_NOTES_QUESTIONS) == 10
    assert all(item.get("options", {}).get("notes") for item in ICE_NOTES_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in ICE_NOTES_QUESTIONS)
    assert "Clerk:" in ICE_S1
    assert "Fisher:" in ICE_S1
    assert "I'd like to book" not in ICE_S1
    assert any(item["canonical"] == "Ndongo" for item in ICE_NOTES_QUESTIONS)
    assert any(item["canonical"] == "IH-9" for item in ICE_NOTES_QUESTIONS)
    assert any(item["canonical"] == "Pond 3" for item in ICE_NOTES_QUESTIONS)


def test_ice_section2_is_a_flowchart() -> None:
    assert len(ICE_FLOW_QUESTIONS) == 10
    assert all(item["qtype"] == "flowchart_completion" for item in ICE_FLOW_QUESTIONS)
    assert any(item["canonical"] == "sawdust" for item in ICE_FLOW_QUESTIONS)
    assert any(item["canonical"] == "Hold 2" for item in ICE_FLOW_QUESTIONS)


def test_ice_section3_classifies_jobs() -> None:
    matched = [item for item in ICE_CLASS_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") is False for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D"}
    assert sum(1 for item in ICE_CLASS_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_ice_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (ICE_S1, ICE_S2, ICE_S3, ICE_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(ICE_QUESTIONS) == 40
    assert [item["number"] for item in ICE_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in ICE_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in ICE_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "ice saw" for item in ICE_SUMMARY_QUESTIONS)
    assert len(AC_P65.split()) >= 700
    assert len(AC_P66.split()) >= 700
    assert len(AC_P67.split()) >= 700
    assert len(GT_S90.split()) >= 700
    assert "IH-9" in AC_P65
    assert "1.6 tonnes" in AC_P66
    assert "eighteen-day" in AC_P67.lower()
    assert "North Ice" in GT_S87


def test_rope_section1_is_a_table_conversation() -> None:
    assert len(ROPE_TABLE_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in ROPE_TABLE_QUESTIONS)
    assert "Clerk:" in ROPE_S1
    assert "Walker:" in ROPE_S1
    assert "I'd like to book" not in ROPE_S1
    assert any(item["canonical"] == "Kalu" for item in ROPE_TABLE_QUESTIONS)
    assert any(item["canonical"] == "RW-4" for item in ROPE_TABLE_QUESTIONS)
    assert any(item["canonical"] == "6:20" for item in ROPE_TABLE_QUESTIONS)


def test_rope_section2_is_a_unique_map() -> None:
    mapped = [item for item in ROPE_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Hemp shed", "Notice board", "Jack floor", "Tar kettle", "Watch hut", "Rescue cart", "Fibre loft"]


def test_rope_section3_is_sentence_completion() -> None:
    sentences = [item for item in ROPE_SENTENCE_QUESTIONS if item["qtype"] == "completion"]
    assert len(sentences) == 7
    assert any(item["canonical"] == "method" for item in sentences)
    assert any(item["canonical"] == "RW-4" for item in sentences)
    assert sum(1 for item in ROPE_SENTENCE_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_rope_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (ROPE_S1, ROPE_S2, ROPE_S3, ROPE_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(ROPE_QUESTIONS) == 40
    assert [item["number"] for item in ROPE_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in ROPE_QUESTIONS} == {1, 2, 3, 4}
    assert any(item["canonical"] == "hook" for item in ROPE_DIAGRAM_QUESTIONS)
    assert any(item["canonical"] == "flyer" for item in ROPE_DIAGRAM_QUESTIONS)
    assert len(AC_P68.split()) >= 700
    assert len(AC_P69.split()) >= 700
    assert len(AC_P70.split()) >= 700
    assert len(GT_S94.split()) >= 700
    assert "RW-4" in AC_P68
    assert "2.1 kilometres" in AC_P69
    assert "fourteen-day" in AC_P70.lower()
    assert "East Walk" in GT_S91


def test_oyster_section1_is_a_form_conversation() -> None:
    assert len(OYSTER_FORM_QUESTIONS) == 10
    assert all(item.get("options", {}).get("form") for item in OYSTER_FORM_QUESTIONS)
    assert "Clerk:" in OYSTER_S1
    assert "Fisher:" in OYSTER_S1
    assert "I'd like to book" not in OYSTER_S1
    assert any(item["canonical"] == "Okonkwo" for item in OYSTER_FORM_QUESTIONS)
    assert any(item["canonical"] == "OB-5" for item in OYSTER_FORM_QUESTIONS)
    assert any(item["canonical"] == "South Bed" for item in OYSTER_FORM_QUESTIONS)


def test_oyster_section2_is_a_flowchart() -> None:
    assert len(OYSTER_FLOW_QUESTIONS) == 10
    assert all(item["qtype"] == "flowchart_completion" for item in OYSTER_FLOW_QUESTIONS)
    assert any(item["canonical"] == "spat" for item in OYSTER_FLOW_QUESTIONS)
    assert any(item["canonical"] == "Crate 6" for item in OYSTER_FLOW_QUESTIONS)


def test_oyster_section3_uses_each_letter_once() -> None:
    matched = [item for item in OYSTER_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D", "E", "F", "G"}
    assert sum(1 for item in OYSTER_MATCH_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_oyster_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (OYSTER_S1, OYSTER_S2, OYSTER_S3, OYSTER_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(OYSTER_QUESTIONS) == 40
    assert [item["number"] for item in OYSTER_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in OYSTER_QUESTIONS} == {1, 2, 3, 4}
    assert sum(1 for item in OYSTER_MCQ_QUESTIONS if item["qtype"] == "mcq") == 9
    assert any(item["canonical"] == "21" for item in OYSTER_MCQ_QUESTIONS)
    assert len(AC_P71.split()) >= 700
    assert len(AC_P72.split()) >= 700
    assert len(AC_P73.split()) >= 700
    assert len(GT_S98.split()) >= 700
    assert "OB-5" in AC_P71
    assert "3.2 tonnes" in AC_P72
    assert "twenty-one-day" in AC_P73.lower()
    assert "South Bed" in GT_S95


def test_salt_section1_is_short_answers() -> None:
    assert len(SALT_SHORT_QUESTIONS) == 10
    assert all(item["qtype"] == "short_answer" for item in SALT_SHORT_QUESTIONS)
    assert "Clerk:" in SALT_S1
    assert "Walker:" in SALT_S1
    assert "I'd like to book" not in SALT_S1
    assert any(item["canonical"] == "Quispe" for item in SALT_SHORT_QUESTIONS)
    assert any(item["canonical"] == "SP-8" for item in SALT_SHORT_QUESTIONS)
    assert any(item["canonical"] == "West Pan" for item in SALT_SHORT_QUESTIONS)


def test_salt_section2_is_a_unique_map() -> None:
    mapped = [item for item in SALT_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Brine shed", "Notice board", "Crystalliser", "Coal store", "Watch hut", "Salt cart", "Wind pump"]


def test_salt_section3_classifies_jobs() -> None:
    matched = [item for item in SALT_CLASS_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") is False for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D"}
    assert sum(1 for item in SALT_CLASS_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_salt_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (SALT_S1, SALT_S2, SALT_S3, SALT_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(SALT_QUESTIONS) == 40
    assert [item["number"] for item in SALT_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in SALT_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in SALT_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "brine rake" for item in SALT_SUMMARY_QUESTIONS)
    assert len(AC_P74.split()) >= 700
    assert len(AC_P75.split()) >= 700
    assert len(AC_P76.split()) >= 700
    assert len(GT_S102.split()) >= 700
    assert "SP-8" in AC_P74
    assert "4.1 tonnes" in AC_P75
    assert "eleven-day" in AC_P76.lower()
    assert "West Pan" in GT_S99


def test_mill_section1_is_notes() -> None:
    assert len(MILL_NOTES_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in MILL_NOTES_QUESTIONS)
    assert "Clerk:" in MILL_S1
    assert "Miller:" in MILL_S1
    assert "I'd like to book" not in MILL_S1
    assert any(item["canonical"] == "Adebayo" for item in MILL_NOTES_QUESTIONS)
    assert any(item["canonical"] == "TM-3" for item in MILL_NOTES_QUESTIONS)
    assert any(item["canonical"] == "East Mill" for item in MILL_NOTES_QUESTIONS)


def test_mill_section2_is_a_unique_map() -> None:
    mapped = [item for item in MILL_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Mill pond", "Notice board", "Wheel pit", "Grain loft", "Watch hut", "Rescue punt", "Sluice gate"]


def test_mill_section3_completes_sentences() -> None:
    completed = [item for item in MILL_SENTENCE_QUESTIONS if item["qtype"] == "completion"]
    assert len(completed) == 7
    assert any(item["canonical"] == "souvenir flour" for item in completed)
    assert sum(1 for item in MILL_SENTENCE_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_mill_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (MILL_S1, MILL_S2, MILL_S3, MILL_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(MILL_QUESTIONS) == 40
    assert [item["number"] for item in MILL_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in MILL_QUESTIONS} == {1, 2, 3, 4}
    assert sum(1 for item in MILL_MCQ_QUESTIONS if item["qtype"] == "mcq") == 9
    assert any(item["canonical"] == "13" for item in MILL_MCQ_QUESTIONS)
    assert len(AC_P77.split()) >= 700
    assert len(AC_P78.split()) >= 700
    assert len(AC_P79.split()) >= 700
    assert len(GT_S106.split()) >= 700
    assert "TM-3" in AC_P77
    assert "5.4 tonnes" in AC_P78
    assert "thirteen-day" in AC_P79.lower()
    assert "East Mill" in GT_S103


def test_oast_section1_is_a_form() -> None:
    assert len(OAST_FORM_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in OAST_FORM_QUESTIONS)
    assert all(item.get("options", {}).get("form") for item in OAST_FORM_QUESTIONS)
    assert "Clerk:" in OAST_S1
    assert "Picker:" in OAST_S1
    assert "I'd like to book" not in OAST_S1
    assert any(item["canonical"] == "Farouk" for item in OAST_FORM_QUESTIONS)
    assert any(item["canonical"] == "OH-4" for item in OAST_FORM_QUESTIONS)
    assert any(item["canonical"] == "North Oast" for item in OAST_FORM_QUESTIONS)


def test_oast_section2_is_a_unique_map() -> None:
    mapped = [item for item in OAST_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Hop garden", "Notice board", "Kiln floor", "Cooling loft", "Watch hut", "Hop press", "Cowl vane"]


def test_oast_section3_classifies_jobs() -> None:
    matched = [item for item in OAST_CLASS_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") is False for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D"}
    assert sum(1 for item in OAST_CLASS_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_oast_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (OAST_S1, OAST_S2, OAST_S3, OAST_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(OAST_QUESTIONS) == 40
    assert [item["number"] for item in OAST_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in OAST_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in OAST_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "hop rake" for item in OAST_SUMMARY_QUESTIONS)
    assert len(AC_P80.split()) >= 700
    assert len(AC_P81.split()) >= 700
    assert len(AC_P82.split()) >= 700
    assert len(GT_S110.split()) >= 700
    assert "OH-4" in AC_P80
    assert "3.8 tonnes" in AC_P81
    assert "fourteen-day" in AC_P82.lower()
    assert "North Oast" in GT_S107


def test_cider_section1_is_a_table_conversation() -> None:
    assert len(CIDER_TABLE_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in CIDER_TABLE_QUESTIONS)
    assert all(item.get("options", {}).get("table") for item in CIDER_TABLE_QUESTIONS)
    assert "Clerk:" in CIDER_S1
    assert "Presser:" in CIDER_S1
    assert "I'd like to book" not in CIDER_S1
    assert any(item["canonical"] == "Keiko" for item in CIDER_TABLE_QUESTIONS)
    assert any(item["canonical"] == "CP-7" for item in CIDER_TABLE_QUESTIONS)
    assert any(item["canonical"] == "4:40" for item in CIDER_TABLE_QUESTIONS)


def test_cider_section2_is_a_unique_map() -> None:
    mapped = [item for item in CIDER_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Orchard", "Notice board", "Mill stone", "Rack loft", "Watch hut", "Press beam", "Copper vane"]


def test_cider_section3_is_a_flowchart() -> None:
    flowed = [item for item in CIDER_FLOW_QUESTIONS if item["qtype"] == "flowchart_completion"]
    assert len(flowed) >= 7
    assert all(item.get("options", {}).get("flowchart") for item in flowed)
    assert any(item["canonical"] == "apples" for item in flowed)
    assert sum(1 for item in CIDER_FLOW_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_cider_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (CIDER_S1, CIDER_S2, CIDER_S3, CIDER_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(CIDER_QUESTIONS) == 40
    assert [item["number"] for item in CIDER_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in CIDER_QUESTIONS} == {1, 2, 3, 4}
    assert sum(1 for item in CIDER_MCQ_QUESTIONS if item["qtype"] == "mcq") == 9
    assert any(item["canonical"] == "11" for item in CIDER_MCQ_QUESTIONS)
    assert len(AC_P83.split()) >= 700
    assert len(AC_P84.split()) >= 700
    assert len(AC_P85.split()) >= 700
    assert len(GT_S114.split()) >= 700
    assert "CP-7" in AC_P83
    assert "2.6 tonnes" in AC_P84
    assert "eleven-day" in AC_P85.lower()
    assert "West Press" in GT_S111


def test_osier_section1_is_a_short_answer_conversation() -> None:
    assert len(OSIER_SHORT_QUESTIONS) == 10
    assert all(item["qtype"] == "short_answer" for item in OSIER_SHORT_QUESTIONS)
    assert "Clerk:" in OSIER_S1
    assert "Cutter:" in OSIER_S1
    assert "I'd like to book" not in OSIER_S1
    assert any(item["canonical"] == "Wanjiru" for item in OSIER_SHORT_QUESTIONS)
    assert any(item["canonical"] == "OS-6" for item in OSIER_SHORT_QUESTIONS)
    assert any(item["canonical"] == "7:15" for item in OSIER_SHORT_QUESTIONS)


def test_osier_section2_is_a_flowchart() -> None:
    flowed = [item for item in OSIER_FLOW_QUESTIONS if item["qtype"] == "flowchart_completion"]
    assert len(flowed) >= 7
    assert all(item.get("options", {}).get("flowchart") for item in flowed)
    assert any(item["canonical"] == "withies" for item in flowed)
    assert any(item["canonical"] == "Hatch 5" for item in flowed)


def test_osier_section3_is_unique_matching() -> None:
    matched = [item for item in OSIER_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in matched)
    assert sum(1 for item in OSIER_MATCH_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_osier_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (OSIER_S1, OSIER_S2, OSIER_S3, OSIER_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(OSIER_QUESTIONS) == 40
    assert [item["number"] for item in OSIER_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in OSIER_QUESTIONS} == {1, 2, 3, 4}
    assert any(item["canonical"] == "hook" for item in OSIER_DIAGRAM_QUESTIONS)
    assert any(item["canonical"] == "belly" for item in OSIER_DIAGRAM_QUESTIONS)
    assert len(AC_P86.split()) >= 700
    assert len(AC_P87.split()) >= 700
    assert len(AC_P88.split()) >= 700
    assert len(GT_S118.split()) >= 700
    assert "OS-6" in AC_P86
    assert "4.7 tonnes" in AC_P87
    assert "twelve-day" in AC_P88.lower()
    assert "South Holt" in GT_S115


def test_lime_section1_is_a_notes_conversation() -> None:
    assert len(LIME_NOTES_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in LIME_NOTES_QUESTIONS)
    assert all(item.get("options", {}).get("notes") for item in LIME_NOTES_QUESTIONS)
    assert "Clerk:" in LIME_S1
    assert "Burner:" in LIME_S1
    assert "I'd like to book" not in LIME_S1
    assert any(item["canonical"] == "Saskia" for item in LIME_NOTES_QUESTIONS)
    assert any(item["canonical"] == "LK-2" for item in LIME_NOTES_QUESTIONS)
    assert any(item["canonical"] == "5:05" for item in LIME_NOTES_QUESTIONS)


def test_lime_section2_is_a_unique_map() -> None:
    mapped = [item for item in LIME_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Stone yard", "Notice board", "Draw hole", "Charge loft", "Watch hut", "Lime punt", "Flue stack"]


def test_lime_section3_is_unique_matching() -> None:
    matched = [item for item in LIME_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in matched)
    assert sum(1 for item in LIME_MATCH_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_lime_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (LIME_S1, LIME_S2, LIME_S3, LIME_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(LIME_QUESTIONS) == 40
    assert [item["number"] for item in LIME_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in LIME_QUESTIONS} == {1, 2, 3, 4}
    assert any(item["canonical"] == "hopper" for item in LIME_DIAGRAM_QUESTIONS)
    assert any(item["canonical"] == "fire-eye" for item in LIME_DIAGRAM_QUESTIONS)
    assert len(AC_P89.split()) >= 700
    assert len(AC_P90.split()) >= 700
    assert len(AC_P91.split()) >= 700
    assert len(GT_S122.split()) >= 700
    assert "LK-2" in AC_P89
    assert "3.3 tonnes" in AC_P90
    assert "fifteen-day" in AC_P91.lower()
    assert "East Quay" in GT_S119


def test_reed_section1_is_a_table_conversation() -> None:
    assert len(REED_TABLE_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in REED_TABLE_QUESTIONS)
    assert all(item.get("options", {}).get("table") for item in REED_TABLE_QUESTIONS)
    assert "Clerk:" in REED_S1
    assert "Cutter:" in REED_S1
    assert "I'd like to book" not in REED_S1
    assert any(item["canonical"] == "Bodil" for item in REED_TABLE_QUESTIONS)
    assert any(item["canonical"] == "RF-9" for item in REED_TABLE_QUESTIONS)
    assert any(item["canonical"] == "3:20" for item in REED_TABLE_QUESTIONS)


def test_reed_section2_is_a_flowchart() -> None:
    flowed = [item for item in REED_FLOW_QUESTIONS if item["qtype"] == "flowchart_completion"]
    assert len(flowed) >= 7
    assert all(item.get("options", {}).get("flowchart") for item in flowed)
    assert any(item["canonical"] == "reed" for item in flowed)
    assert any(item["canonical"] == "Hatch 7" for item in flowed)


def test_reed_section3_classifies_jobs() -> None:
    matched = [item for item in REED_CLASS_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") is False for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D"}
    assert sum(1 for item in REED_CLASS_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_reed_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (REED_S1, REED_S2, REED_S3, REED_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(REED_QUESTIONS) == 40
    assert [item["number"] for item in REED_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in REED_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in REED_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "reed knife" for item in REED_SUMMARY_QUESTIONS)
    assert len(AC_P92.split()) >= 700
    assert len(AC_P93.split()) >= 700
    assert len(AC_P94.split()) >= 700
    assert len(GT_S126.split()) >= 700
    assert "RF-9" in AC_P92
    assert "5.1 tonnes" in AC_P93
    assert "sixteen-day" in AC_P94.lower()
    assert "North Fen" in GT_S123


def test_clamp_section1_is_a_form() -> None:
    assert len(CLAMP_FORM_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in CLAMP_FORM_QUESTIONS)
    assert all(item.get("options", {}).get("form") for item in CLAMP_FORM_QUESTIONS)
    assert "Clerk:" in CLAMP_S1
    assert "Setter:" in CLAMP_S1
    assert "I'd like to book" not in CLAMP_S1
    assert any(item["canonical"] == "Yara" for item in CLAMP_FORM_QUESTIONS)
    assert any(item["canonical"] == "BC-4" for item in CLAMP_FORM_QUESTIONS)
    assert any(item["canonical"] == "South Clamp" for item in CLAMP_FORM_QUESTIONS)


def test_clamp_section2_is_a_flowchart() -> None:
    flowed = [item for item in CLAMP_FLOW_QUESTIONS if item["qtype"] == "flowchart_completion"]
    assert len(flowed) >= 7
    assert all(item.get("options", {}).get("flowchart") for item in flowed)
    assert any(item["canonical"] == "brick" for item in flowed)
    assert any(item["canonical"] == "Hatch 4" for item in flowed)


def test_clamp_section3_classifies_jobs() -> None:
    matched = [item for item in CLAMP_CLASS_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") is False for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D"}
    assert sum(1 for item in CLAMP_CLASS_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_clamp_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (CLAMP_S1, CLAMP_S2, CLAMP_S3, CLAMP_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(CLAMP_QUESTIONS) == 40
    assert [item["number"] for item in CLAMP_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in CLAMP_QUESTIONS} == {1, 2, 3, 4}
    assert any(item["canonical"] == "scove" for item in CLAMP_DIAGRAM_QUESTIONS)
    assert any(item["canonical"] == "wattle" for item in CLAMP_DIAGRAM_QUESTIONS)
    assert len(AC_P95.split()) >= 700
    assert len(AC_P96.split()) >= 700
    assert len(AC_P97.split()) >= 700
    assert len(GT_S130.split()) >= 700
    assert "BC-4" in AC_P95
    assert "6.2 tonnes" in AC_P96
    assert "seventeen-day" in AC_P97.lower()
    assert "South Clamp" in GT_S127


def test_peat_section1_is_a_short_answer_conversation() -> None:
    assert len(PEAT_SHORT_QUESTIONS) == 10
    assert all(item["qtype"] == "short_answer" for item in PEAT_SHORT_QUESTIONS)
    assert "Clerk:" in PEAT_S1
    assert "Cutter:" in PEAT_S1
    assert "I'd like to book" not in PEAT_S1
    assert any(item["canonical"] == "Eilidh" for item in PEAT_SHORT_QUESTIONS)
    assert any(item["canonical"] == "PB-5" for item in PEAT_SHORT_QUESTIONS)
    assert any(item["canonical"] == "West Bog" for item in PEAT_SHORT_QUESTIONS)


def test_peat_section2_is_a_unique_map() -> None:
    mapped = [item for item in PEAT_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Peat bank", "Notice board", "Cutting face", "Drying loft", "Watch hut", "Turf sled", "Wind pump"]


def test_peat_section3_is_a_flowchart() -> None:
    flowed = [item for item in PEAT_FLOW_QUESTIONS if item["qtype"] == "flowchart_completion"]
    assert len(flowed) >= 7
    assert all(item.get("options", {}).get("flowchart") for item in flowed)
    assert any(item["canonical"] == "turf" for item in flowed)
    assert any(item["canonical"] == "Hatch 9" for item in flowed)


def test_peat_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (PEAT_S1, PEAT_S2, PEAT_S3, PEAT_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(PEAT_QUESTIONS) == 40
    assert [item["number"] for item in PEAT_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in PEAT_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in PEAT_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "peat iron" for item in PEAT_SUMMARY_QUESTIONS)
    assert len(AC_P98.split()) >= 700
    assert len(AC_P99.split()) >= 700
    assert len(AC_P100.split()) >= 700
    assert len(GT_S134.split()) >= 700
    assert "PB-5" in AC_P98
    assert "7.4 tonnes" in AC_P99
    assert "nineteen-day" in AC_P100.lower()
    assert "West Bog" in GT_S131


def test_charcoal_section1_is_a_notes_conversation() -> None:
    assert len(CHARCOAL_NOTES_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in CHARCOAL_NOTES_QUESTIONS)
    assert all(item.get("options", {}).get("notes") for item in CHARCOAL_NOTES_QUESTIONS)
    assert "Clerk:" in CHARCOAL_S1
    assert "Collier:" in CHARCOAL_S1
    assert "I'd like to book" not in CHARCOAL_S1
    assert any(item["canonical"] == "Tove" for item in CHARCOAL_NOTES_QUESTIONS)
    assert any(item["canonical"] == "CH-8" for item in CHARCOAL_NOTES_QUESTIONS)
    assert any(item["canonical"] == "East Hearth" for item in CHARCOAL_NOTES_QUESTIONS)


def test_charcoal_section2_is_a_unique_map() -> None:
    mapped = [item for item in CHARCOAL_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Wood yard", "Notice board", "Turf ring", "Cover loft", "Watch hut", "Charcoal sled", "Smoke stack"]


def test_charcoal_section3_is_a_flowchart() -> None:
    flowed = [item for item in CHARCOAL_FLOW_QUESTIONS if item["qtype"] == "flowchart_completion"]
    assert len(flowed) >= 7
    assert all(item.get("options", {}).get("flowchart") for item in flowed)
    assert any(item["canonical"] == "wood" for item in flowed)
    assert any(item["canonical"] == "Hatch 1" for item in flowed)


def test_charcoal_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (CHARCOAL_S1, CHARCOAL_S2, CHARCOAL_S3, CHARCOAL_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(CHARCOAL_QUESTIONS) == 40
    assert [item["number"] for item in CHARCOAL_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in CHARCOAL_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in CHARCOAL_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "charcoal rake" for item in CHARCOAL_SUMMARY_QUESTIONS)
    assert len(AC_P101.split()) >= 700
    assert len(AC_P102.split()) >= 700
    assert len(AC_P103.split()) >= 700
    assert len(GT_S138.split()) >= 700
    assert "CH-8" in AC_P101
    assert "8.6 tonnes" in AC_P102
    assert "twenty-one-day" in AC_P103.lower()
    assert "East Hearth" in GT_S135


def test_pilchard_section1_is_a_form() -> None:
    assert len(PILCHARD_FORM_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in PILCHARD_FORM_QUESTIONS)
    assert all(item.get("options", {}).get("form") for item in PILCHARD_FORM_QUESTIONS)
    assert "Clerk:" in PILCHARD_S1
    assert "Curer:" in PILCHARD_S1
    assert "I'd like to book" not in PILCHARD_S1
    assert any(item["canonical"] == "Nerys" for item in PILCHARD_FORM_QUESTIONS)
    assert any(item["canonical"] == "PP-9" for item in PILCHARD_FORM_QUESTIONS)
    assert any(item["canonical"] == "South Palace" for item in PILCHARD_FORM_QUESTIONS)


def test_pilchard_section2_is_a_unique_map() -> None:
    mapped = [item for item in PILCHARD_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Press court", "Tally board", "Press floor", "Salt loft", "Lookout porch", "Pilchard sled", "Salt mill"]


def test_pilchard_section3_is_a_flowchart() -> None:
    flowed = [item for item in PILCHARD_FLOW_QUESTIONS if item["qtype"] == "flowchart_completion"]
    assert len(flowed) >= 7
    assert all(item.get("options", {}).get("flowchart") for item in flowed)
    assert any(item["canonical"] == "fish" for item in flowed)
    assert any(item["canonical"] == "Bulkhead 8" for item in flowed)


def test_pilchard_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (PILCHARD_S1, PILCHARD_S2, PILCHARD_S3, PILCHARD_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(PILCHARD_QUESTIONS) == 40
    assert [item["number"] for item in PILCHARD_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in PILCHARD_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in PILCHARD_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "pilchard press" for item in PILCHARD_SUMMARY_QUESTIONS)
    assert len(AC_P104.split()) >= 700
    assert len(AC_P105.split()) >= 700
    assert len(AC_P106.split()) >= 700
    assert len(GT_S142.split()) >= 700
    assert "PP-9" in AC_P104
    assert "9.2 tonnes" in AC_P105
    assert "eighteen-day" in AC_P106.lower()
    assert "South Palace" in GT_S139


def test_slate_section1_is_a_short_answer_conversation() -> None:
    assert len(SLATE_SHORT_QUESTIONS) == 10
    assert all(item["qtype"] == "short_answer" for item in SLATE_SHORT_QUESTIONS)
    assert "Clerk:" in SLATE_S1
    assert "Splitter:" in SLATE_S1
    assert "I'd like to book" not in SLATE_S1
    assert any(item["canonical"] == "Iorwerth" for item in SLATE_SHORT_QUESTIONS)
    assert any(item["canonical"] == "SQ-3" for item in SLATE_SHORT_QUESTIONS)
    assert any(item["canonical"] == "North Gallery" for item in SLATE_SHORT_QUESTIONS)


def test_slate_section2_is_a_unique_map() -> None:
    mapped = [item for item in SLATE_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Split yard", "Tally post", "Cutting face", "Dressing loft", "Watch cabin", "Slate sled", "Water wheel"]


def test_slate_section3_is_unique_matching() -> None:
    matched = [item for item in SLATE_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in matched)
    assert sum(1 for item in SLATE_MATCH_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_slate_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (SLATE_S1, SLATE_S2, SLATE_S3, SLATE_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(SLATE_QUESTIONS) == 40
    assert [item["number"] for item in SLATE_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in SLATE_QUESTIONS} == {1, 2, 3, 4}
    assert all(item["qtype"] == "summary_completion" for item in SLATE_SUMMARY_QUESTIONS[:6])
    assert any(item["canonical"] == "slate chisel" for item in SLATE_SUMMARY_QUESTIONS)
    assert len(AC_P107.split()) >= 700
    assert len(AC_P108.split()) >= 700
    assert len(AC_P109.split()) >= 700
    assert len(GT_S146.split()) >= 700
    assert "SQ-3" in AC_P107
    assert "11.8 tonnes" in AC_P108
    assert "twenty-three-day" in AC_P109.lower()
    assert "North Gallery" in GT_S143


def test_tin_section1_is_an_issue_table() -> None:
    assert len(TIN_TABLE_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in TIN_TABLE_QUESTIONS)
    assert "Clerk:" in TIN_S1
    assert "Streamer:" in TIN_S1
    assert "I'd like to book" not in TIN_S1
    assert any(item["canonical"] == "Gwenael" for item in TIN_TABLE_QUESTIONS)
    assert any(item["canonical"] == "TS-4" for item in TIN_TABLE_QUESTIONS)
    assert any(item["canonical"] == "East Leat" for item in TIN_TABLE_QUESTIONS) or "East Leat" in TIN_S1
    assert TIN_TABLE_QUESTIONS[0]["options"]["table"]["title"] == "East Leat — stream times"


def test_tin_section2_is_a_unique_map() -> None:
    mapped = [item for item in TIN_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)
    names = [place["name"] for place in mapped[0]["options"]["map"]["places"]]
    assert names == ["Stream yard", "Tally stone", "Buddle pit", "Dressing shed", "Watch cabin", "Tin sled", "Water launder"]


def test_tin_section3_reuses_classification_letters() -> None:
    matched = [item for item in TIN_CLASS_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") is False for item in matched)
    letters = [item["canonical"] for item in matched]
    assert len(letters) > len(set(letters))
    assert sum(1 for item in TIN_CLASS_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_tin_section4_is_an_object_diagram() -> None:
    labelled = [item for item in TIN_DIAGRAM_QUESTIONS if item.get("options", {}).get("diagram")]
    assert len(labelled) == 7
    assert labelled[0]["canonical"] == "lip"
    assert any(item["canonical"] == "kieve" for item in labelled)


def test_tin_paper_is_exam_length_and_unique() -> None:
    clone = "Cafe surveys at eleven"
    for script in (TIN_S1, TIN_S2, TIN_S3, TIN_S4):
        assert len(script.split()) >= 220
        assert clone not in script
        assert "painted crate that asks" not in script
        assert "lock the briefing" not in script
    assert len(TIN_QUESTIONS) == 40
    assert [item["number"] for item in TIN_QUESTIONS] == list(range(1, 41))
    assert {item.get("audio_order") for item in TIN_QUESTIONS} == {1, 2, 3, 4}
    assert len(AC_P110.split()) >= 700
    assert len(AC_P111.split()) >= 700
    assert len(AC_P112.split()) >= 700
    assert len(GT_S150.split()) >= 700
    assert "TS-4" in AC_P110
    assert "7.4 tonnes" in AC_P111
    assert "nineteen-day" in AC_P112.lower()
    assert "East Leat" in GT_S147


def test_pit_map_uses_unique_letters() -> None:
    assert len(PIT_MAP_QUESTIONS) == 10
    mapped = [item for item in PIT_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)


def test_basin_paper_is_a_full_listening_exam() -> None:
    assert len(BASIN_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in BASIN_QUESTIONS)
    assert {item.get("audio_order") for item in BASIN_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in BASIN_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in BASIN_QUESTIONS)
    assert any(item["qtype"] == "summary_completion" for item in BASIN_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in BASIN_QUESTIONS)
    assert [item["number"] for item in BASIN_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in BASIN_QUESTIONS if item.get("options", {}).get("map"))


def test_mist_form_is_section1() -> None:
    assert len(MIST_QUESTIONS) == 10
    assert any(item.get("options", {}).get("form") for item in MIST_QUESTIONS)
    assert any(item["canonical"] == "Okeke" for item in MIST_QUESTIONS)
    assert any(item["canonical"] == "MK-4" for item in MIST_QUESTIONS)


def test_mist_map_uses_unique_letters() -> None:
    assert len(MIST_MAP_QUESTIONS) == 10
    mapped = [item for item in MIST_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)


def test_mist_lecture_is_sentence_completion() -> None:
    assert len(MIST_LECTURE_QUESTIONS) == 10
    completed = [item for item in MIST_LECTURE_QUESTIONS if item["qtype"] == "completion"]
    assert len(completed) >= 6
    assert any(item["canonical"] == "spray ring" for item in completed)
    assert grade_item(qtype="completion", student_answer="fountain", canonical="spray ring")["correct"] is False


def test_kiosk_paper_is_a_full_listening_exam() -> None:
    assert len(KIOSK_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in KIOSK_QUESTIONS)
    assert {item.get("audio_order") for item in KIOSK_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in KIOSK_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in KIOSK_QUESTIONS)
    assert any(item["qtype"] == "completion" for item in KIOSK_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in KIOSK_QUESTIONS)
    assert [item["number"] for item in KIOSK_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in KIOSK_QUESTIONS if item.get("options", {}).get("map"))


def test_locker_flow_is_section4() -> None:
    assert len(LOCK_QUESTIONS) == 10
    assert all(item["qtype"] == "flowchart_completion" for item in LOCK_QUESTIONS)
    assert all(item.get("options", {}).get("flowchart") for item in LOCK_QUESTIONS)
    assert any(item["canonical"] == "NL-5" for item in LOCK_QUESTIONS)
    assert "NL-5" in AC_P31
    assert "Window 7" in AC_P31


def test_bay_form_is_section1() -> None:
    assert len(BAY_QUESTIONS) == 10
    assert any(item.get("options", {}).get("form") for item in BAY_QUESTIONS)
    assert any(item["canonical"] == "Chen" for item in BAY_QUESTIONS)
    assert any(item["canonical"] == "NL-5" for item in BAY_QUESTIONS)


def test_bay_map_uses_unique_letters() -> None:
    assert len(BAY_MAP_QUESTIONS) == 10
    mapped = [item for item in BAY_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)


def test_fridge_map_uses_unique_letters() -> None:
    assert len(FRIDGE_MAP_QUESTIONS) == 10
    mapped = [item for item in FRIDGE_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)


def test_fridge_lecture_is_summary_completion() -> None:
    assert len(FRIDGE_LECTURE_QUESTIONS) == 10
    summarised = [item for item in FRIDGE_LECTURE_QUESTIONS if item["qtype"] == "summary_completion"]
    assert len(summarised) == 6
    assert any(item["canonical"] == "chill tray" for item in summarised)
    assert grade_item(qtype="summary_completion", student_answer="harvest box", canonical="chill tray")["correct"] is False


def test_porch_paper_is_a_full_listening_exam() -> None:
    assert len(PORCH_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in PORCH_QUESTIONS)
    assert {item.get("audio_order") for item in PORCH_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("notes") for item in PORCH_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in PORCH_QUESTIONS if item.get("options", {}).get("notes"))
    assert any(item.get("options", {}).get("map") for item in PORCH_QUESTIONS)
    assert any(item["qtype"] == "summary_completion" for item in PORCH_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in PORCH_QUESTIONS)
    assert [item["number"] for item in PORCH_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in PORCH_QUESTIONS if item.get("options", {}).get("map"))


def test_loft_map_uses_unique_letters() -> None:
    assert len(LOFT_MAP_QUESTIONS) == 10
    mapped = [item for item in LOFT_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)


def test_loft_lecture_is_summary_completion() -> None:
    assert len(LOFT_LECTURE_QUESTIONS) == 10
    summarised = [item for item in LOFT_LECTURE_QUESTIONS if item["qtype"] == "summary_completion"]
    assert len(summarised) == 6
    assert any(item["canonical"] == "peg rail" for item in summarised)
    assert grade_item(qtype="summary_completion", student_answer="souvenir kit", canonical="peg rail")["correct"] is False


def test_loft_paper_is_a_full_listening_exam() -> None:
    assert len(LOFT_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in LOFT_QUESTIONS)
    assert {item.get("audio_order") for item in LOFT_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("notes") for item in LOFT_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in LOFT_QUESTIONS if item.get("options", {}).get("notes"))
    assert any(item.get("options", {}).get("map") for item in LOFT_QUESTIONS)
    assert any(item["qtype"] == "summary_completion" for item in LOFT_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in LOFT_QUESTIONS)
    assert [item["number"] for item in LOFT_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in LOFT_QUESTIONS if item.get("options", {}).get("map"))


def test_loft_notes_are_not_a_form() -> None:
    assert len(LOFT_NOTES_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in LOFT_NOTES_QUESTIONS)
    assert all(item.get("options", {}).get("notes") for item in LOFT_NOTES_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in LOFT_NOTES_QUESTIONS)
    assert any(item["canonical"] == "Vega" for item in LOFT_NOTES_QUESTIONS)
    assert any(item["canonical"] == "RC-9" for item in LOFT_NOTES_QUESTIONS)


def test_hub_map_uses_unique_letters() -> None:
    assert len(HUB_MAP_QUESTIONS) == 10
    mapped = [item for item in HUB_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)


def test_hub_lecture_is_summary_completion() -> None:
    assert len(HUB_LECTURE_QUESTIONS) == 10
    summarised = [item for item in HUB_LECTURE_QUESTIONS if item["qtype"] == "summary_completion"]
    assert len(summarised) == 6
    assert any(item["canonical"] == "dock rail" for item in summarised)
    assert grade_item(qtype="summary_completion", student_answer="souvenir rack", canonical="dock rail")["correct"] is False


def test_hub_paper_is_a_full_listening_exam() -> None:
    assert len(HUB_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in HUB_QUESTIONS)
    assert {item.get("audio_order") for item in HUB_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("notes") for item in HUB_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in HUB_QUESTIONS if item.get("options", {}).get("notes"))
    assert any(item.get("options", {}).get("map") for item in HUB_QUESTIONS)
    assert any(item["qtype"] == "summary_completion" for item in HUB_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in HUB_QUESTIONS)
    assert [item["number"] for item in HUB_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in HUB_QUESTIONS if item.get("options", {}).get("map"))


def test_hub_notes_are_not_a_form() -> None:
    assert len(HUB_NOTES_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in HUB_NOTES_QUESTIONS)
    assert all(item.get("options", {}).get("notes") for item in HUB_NOTES_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in HUB_NOTES_QUESTIONS)
    assert any(item["canonical"] == "Diallo" for item in HUB_NOTES_QUESTIONS)
    assert any(item["canonical"] == "HB-2" for item in HUB_NOTES_QUESTIONS)


def test_wash_form_is_a_boxed_form() -> None:
    assert len(WASH_FORM_QUESTIONS) == 10
    assert all(item["qtype"] == "form_completion" for item in WASH_FORM_QUESTIONS)
    assert all(item.get("options", {}).get("form") for item in WASH_FORM_QUESTIONS)
    assert not any(item.get("options", {}).get("notes") for item in WASH_FORM_QUESTIONS)
    assert any(item["canonical"] == "Kaur" for item in WASH_FORM_QUESTIONS)
    assert any(item["canonical"] == "WL-4" for item in WASH_FORM_QUESTIONS)


def test_wash_table_follows_talk_order() -> None:
    assert len(WASH_TABLE_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in WASH_TABLE_QUESTIONS)
    assert any(item["canonical"] == "5:45" for item in WASH_TABLE_QUESTIONS)
    assert any(item["canonical"] == "Window 5" for item in WASH_TABLE_QUESTIONS)


def test_wash_match_uses_each_letter_once() -> None:
    assert len(WASH_MATCH_QUESTIONS) == 10
    matched = [item for item in WASH_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in matched)


def test_wash_flow_is_a_cycle_chart() -> None:
    assert len(WASH_FLOW_QUESTIONS) == 10
    assert all(item["qtype"] == "flowchart_completion" for item in WASH_FLOW_QUESTIONS)
    assert any(item["canonical"] == "sort" for item in WASH_FLOW_QUESTIONS)
    assert any(item["canonical"] == "soap powder" for item in WASH_FLOW_QUESTIONS)


def test_stack_paper_is_a_full_listening_exam() -> None:
    assert len(STACK_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in STACK_QUESTIONS)
    assert {item.get("audio_order") for item in STACK_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in STACK_QUESTIONS)
    assert not any(item.get("options", {}).get("notes") for item in STACK_QUESTIONS)
    assert any(item["qtype"] == "table_completion" for item in STACK_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in STACK_QUESTIONS)
    assert any(item["qtype"] == "flowchart_completion" for item in STACK_QUESTIONS)
    assert [item["number"] for item in STACK_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in STACK_QUESTIONS if item["qtype"] == "matching_features")


def test_kiln_notes_are_not_a_form() -> None:
    assert len(KILN_NOTES_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in KILN_NOTES_QUESTIONS)
    assert all(item.get("options", {}).get("notes") for item in KILN_NOTES_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in KILN_NOTES_QUESTIONS)
    assert any(item["canonical"] == "Reza" for item in KILN_NOTES_QUESTIONS)
    assert any(item["canonical"] == "KF-6" for item in KILN_NOTES_QUESTIONS)


def test_kiln_section2_mixes_choose_two_and_table() -> None:
    assert len(KILN_S2_QUESTIONS) == 10
    assert sum(1 for item in KILN_S2_QUESTIONS if item["qtype"] == "mcq_multi") == 2
    assert sum(1 for item in KILN_S2_QUESTIONS if item["qtype"] == "table_completion") == 8
    assert any(item["canonical"] == "9:20" for item in KILN_S2_QUESTIONS)


def test_kiln_section_scripts_are_exam_length() -> None:
    assert len(KILN_S3.split()) >= 280
    assert len(KILN_S4.split()) >= 220


def test_kiln_section3_is_sentence_completion() -> None:
    assert len(KILN_S3_QUESTIONS) == 10
    assert all(item["qtype"] == "completion" for item in KILN_S3_QUESTIONS)
    assert any(item["canonical"] == "Hatch 8" for item in KILN_S3_QUESTIONS)


def test_kiln_section4_is_lecture_mcq() -> None:
    assert len(KILN_S4_QUESTIONS) == 10
    assert all(item["qtype"] == "mcq" for item in KILN_S4_QUESTIONS)
    assert any(item["canonical"] == "B" for item in KILN_S4_QUESTIONS)


def test_kiln_paper_is_a_full_listening_exam() -> None:
    assert len(KILN_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in KILN_QUESTIONS)
    assert {item.get("audio_order") for item in KILN_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("notes") for item in KILN_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in KILN_QUESTIONS if item.get("options", {}).get("notes"))
    assert any(item["qtype"] == "mcq_multi" for item in KILN_QUESTIONS)
    assert any(item["qtype"] == "table_completion" for item in KILN_QUESTIONS)
    assert any(item["qtype"] == "completion" for item in KILN_QUESTIONS)
    assert any(item["qtype"] == "mcq" for item in KILN_QUESTIONS)
    assert [item["number"] for item in KILN_QUESTIONS] == list(range(1, 41))


def test_dome_form_is_a_boxed_form() -> None:
    assert len(DOME_FORM_QUESTIONS) == 10
    assert all(item["qtype"] == "form_completion" for item in DOME_FORM_QUESTIONS)
    assert all(item.get("options", {}).get("form") for item in DOME_FORM_QUESTIONS)
    assert not any(item.get("options", {}).get("notes") for item in DOME_FORM_QUESTIONS)
    assert any(item["canonical"] == "Okonkwo" for item in DOME_FORM_QUESTIONS)
    assert any(item["canonical"] == "OD-1" for item in DOME_FORM_QUESTIONS)


def test_dome_map_uses_unique_letters() -> None:
    assert len(DOME_MAP_QUESTIONS) == 10
    mapped = [item for item in DOME_MAP_QUESTIONS if item.get("options", {}).get("map")]
    assert len(mapped) == 7
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}
    assert all(item.get("options", {}).get("unique") for item in mapped)


def test_dome_brief_mixes_who_does_what_and_choose_two() -> None:
    assert len(DOME_BRIEF_QUESTIONS) == 10
    assert sum(1 for item in DOME_BRIEF_QUESTIONS if item["qtype"] == "matching_features") == 7
    assert sum(1 for item in DOME_BRIEF_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_dome_lecture_is_summary_completion() -> None:
    assert len(DOME_LECTURE_QUESTIONS) == 10
    assert sum(1 for item in DOME_LECTURE_QUESTIONS if item["qtype"] == "summary_completion") == 6
    assert any(item["canonical"] == "eyepiece rail" for item in DOME_LECTURE_QUESTIONS)


def test_dome_section_scripts_are_exam_length() -> None:
    assert len(DOME_S3.split()) >= 220
    assert len(DOME_S4.split()) >= 220


def test_dome_paper_is_a_full_listening_exam() -> None:
    assert len(DOME_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in DOME_QUESTIONS)
    assert {item.get("audio_order") for item in DOME_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in DOME_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in DOME_QUESTIONS)
    assert any(item["qtype"] == "mcq_multi" for item in DOME_QUESTIONS)
    assert any(item["qtype"] == "summary_completion" for item in DOME_QUESTIONS)
    assert [item["number"] for item in DOME_QUESTIONS] == list(range(1, 41))


def test_stake_section1_is_short_answers_not_a_form() -> None:
    assert len(STAKE_SHORT_QUESTIONS) == 10
    assert all(item["qtype"] == "short_answer" for item in STAKE_SHORT_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in STAKE_SHORT_QUESTIONS)
    assert not any(item.get("options", {}).get("notes") for item in STAKE_SHORT_QUESTIONS)
    assert any(item["canonical"] == "Voss" for item in STAKE_SHORT_QUESTIONS)
    assert any(item["canonical"] == "IC-2" for item in STAKE_SHORT_QUESTIONS)
    assert any(item["canonical"] == "14C" for item in STAKE_SHORT_QUESTIONS)


def test_stake_section2_is_an_object_diagram() -> None:
    assert len(STAKE_DIAGRAM_QUESTIONS) == 10
    assert sum(1 for item in STAKE_DIAGRAM_QUESTIONS if item.get("options", {}).get("diagram")) == 7
    assert any(item["canonical"] == "snow collar" for item in STAKE_DIAGRAM_QUESTIONS)
    assert any(item["canonical"] == "ablation disk" for item in STAKE_DIAGRAM_QUESTIONS)


def test_stake_section3_reuses_classification_letters() -> None:
    assert len(STAKE_CLASS_QUESTIONS) == 10
    matched = [item for item in STAKE_CLASS_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert not any(item.get("options", {}).get("unique") for item in matched)
    letters = [item["canonical"] for item in matched]
    assert letters.count("A") >= 2
    assert letters.count("C") >= 2
    assert sum(1 for item in STAKE_CLASS_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_stake_section_scripts_are_exam_length() -> None:
    assert len(STAKE_S3.split()) >= 220
    assert len(STAKE_S4.split()) >= 220


def test_stake_section4_is_sentence_completion() -> None:
    assert len(STAKE_SENTENCE_QUESTIONS) == 10
    assert sum(1 for item in STAKE_SENTENCE_QUESTIONS if item["qtype"] == "completion") >= 6
    assert any(item["canonical"] == "snow collar" for item in STAKE_SENTENCE_QUESTIONS)
    assert any(item["canonical"] == "IC-2" for item in STAKE_SENTENCE_QUESTIONS)


def test_stake_paper_is_a_full_listening_exam() -> None:
    assert len(STAKE_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in STAKE_QUESTIONS)
    assert {item.get("audio_order") for item in STAKE_QUESTIONS} == {1, 2, 3, 4}
    assert not any(item.get("options", {}).get("form") for item in STAKE_QUESTIONS)
    assert any(item.get("options", {}).get("diagram") for item in STAKE_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in STAKE_QUESTIONS)
    assert any(item["qtype"] == "completion" for item in STAKE_QUESTIONS)
    assert [item["number"] for item in STAKE_QUESTIONS] == list(range(1, 41))


def test_loom_section1_is_a_conversation() -> None:
    assert "Guide:" in LOOM_S1
    assert "Weaver:" in LOOM_S1
    assert len(LOOM_S1.split()) >= 220


def test_glacier_and_dome_academic_passages_are_exam_length() -> None:
    assert len(AC_P50.split()) >= 700
    assert len(AC_P51.split()) >= 700
    assert len(AC_P52.split()) >= 700
    assert len(GT_S70.split()) >= 700
    assert len(AC_P53.split()) >= 700
    assert len(AC_P54.split()) >= 700
    assert len(AC_P55.split()) >= 700
    assert len(GT_S74.split()) >= 700
    assert "form OD-1" in AC_P50
    assert "form IC-2" in AC_P53


def test_loom_academic_passages_are_exam_length() -> None:
    assert len(AC_P56.split()) >= 700
    assert len(AC_P57.split()) >= 700
    assert len(AC_P58.split()) >= 700
    assert len(GT_S78.split()) >= 700
    assert "form LM-8" in AC_P56
    assert "13 mid-size sheds" in AC_P56


def test_loom_section1_is_a_table_not_a_form() -> None:
    assert len(LOOM_TABLE_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in LOOM_TABLE_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in LOOM_TABLE_QUESTIONS)
    assert any(item["canonical"] == "7:05" for item in LOOM_TABLE_QUESTIONS)
    assert any(item["canonical"] == "Desk L" for item in LOOM_TABLE_QUESTIONS)


def test_loom_section2_is_a_flowchart() -> None:
    assert len(LOOM_FLOW_QUESTIONS) == 10
    assert all(item.get("options", {}).get("flowchart") or item["qtype"] == "flowchart_completion" for item in LOOM_FLOW_QUESTIONS)
    assert any(item["canonical"] == "warp beam" for item in LOOM_FLOW_QUESTIONS)


def test_loom_section3_uses_each_letter_once() -> None:
    matched = [item for item in LOOM_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert all(item.get("options", {}).get("unique") for item in matched)
    assert {item["canonical"] for item in matched} == {"A", "B", "C", "D", "E", "F", "G"}


def test_loom_talks_are_exam_length() -> None:
    assert len(LOOM_S1.split()) >= 180
    assert len(LOOM_S2.split()) >= 220
    assert len(LOOM_S3.split()) >= 220
    assert len(LOOM_S4.split()) >= 220
    assert len(LOOM_SUMMARY_QUESTIONS) == 10
    assert sum(1 for item in LOOM_SUMMARY_QUESTIONS if item["qtype"] == "summary_completion") == 6


def test_grass_section1_is_a_conversation() -> None:
    assert "Scientist:" in GRASS_S1
    assert "Volunteer:" in GRASS_S1
    assert len(GRASS_S1.split()) >= 220


def test_seagrass_academic_passages_are_exam_length() -> None:
    assert len(AC_P59.split()) >= 700
    assert len(AC_P60.split()) >= 700
    assert len(AC_P61.split()) >= 700
    assert len(GT_S82.split()) >= 700
    assert "Cafe surveys at 11 a.m." not in AC_P59
    assert "Cafe surveys at 11 a.m." not in AC_P60
    assert "Cafe surveys at 11 a.m." not in AC_P61
    clone = "Cafe surveys at 11 a.m."
    civic = (
        AC_P28, AC_P29, AC_P32, AC_P33, AC_P35, AC_P36, AC_P38, AC_P39,
        AC_P41, AC_P42, AC_P44, AC_P45, AC_P47, AC_P48, AC_P50, AC_P51,
        AC_P53, AC_P54, AC_P56, AC_P57,
    )
    assert all(clone not in passage for passage in civic)
    assert "Fountain clipboards at 11:00" in AC_P28
    assert "Tourist-rack counts at 11:00" in AC_P32
    assert "Harvest-box polls at 11:00" in AC_P35
    noon_clone = "Surveys at 11 a.m. in a cafe"
    assert noon_clone not in AC_P18
    assert noon_clone not in AC_P19
    assert noon_clone not in GT_S30
    assert noon_clone not in GT_S38
    assert noon_clone not in GT_S42
    assert "bakery-cafe clipboard at 11 a.m." in AC_P18
    assert "wellness-cafe book at 11 a.m." in GT_S42


def test_kiln_and_wash_academic_passages_are_exam_length() -> None:
    assert len(AC_P44.split()) >= 700
    assert len(AC_P45.split()) >= 700
    assert len(AC_P46.split()) >= 700
    assert len(GT_S62.split()) >= 700
    assert len(AC_P47.split()) >= 700
    assert len(AC_P48.split()) >= 700
    assert len(AC_P49.split()) >= 700
    assert len(GT_S66.split()) >= 700
    assert "form WL-4" in AC_P44
    assert "form KF-6" in AC_P47


def test_hub_and_repair_academic_passages_are_exam_length() -> None:
    assert len(AC_P38.split()) >= 700
    assert len(AC_P39.split()) >= 700
    assert len(AC_P40.split()) >= 700
    assert len(GT_S54.split()) >= 700
    assert len(AC_P41.split()) >= 700
    assert len(AC_P42.split()) >= 700
    assert len(AC_P43.split()) >= 700
    assert len(GT_S58.split()) >= 700
    assert "form RC-9" in AC_P38
    assert "form HB-2" in AC_P41


def test_fridge_and_locker_academic_passages_are_exam_length() -> None:
    assert len(AC_P32.split()) >= 700
    assert len(AC_P33.split()) >= 700
    assert len(AC_P34.split()) >= 700
    assert len(GT_S46.split()) >= 700
    assert len(AC_P35.split()) >= 700
    assert len(AC_P36.split()) >= 700
    assert len(AC_P37.split()) >= 700
    assert len(GT_S50.split()) >= 700
    assert "form NL-5" in AC_P32
    assert "form FS-3" in AC_P35


def test_mist_academic_passages_are_exam_length() -> None:
    assert len(AC_P29.split()) >= 700
    assert len(AC_P30.split()) >= 700
    assert len(AC_P31.split()) >= 700
    assert len(GT_S42.split()) >= 700
    assert "form MK-4" in AC_P29
    assert "Ada Okeke" in AC_P31


def test_rain_garden_academic_passages_are_exam_length() -> None:
    assert len(AC_P25.split()) >= 700
    assert len(AC_P26.split()) >= 700
    assert len(AC_P27.split()) >= 700
    assert len(AC_P28.split()) >= 700
    assert len(GT_S38.split()) >= 700
    assert "kerb inlet" in AC_P25
    assert "form RG-2" in AC_P27
    assert "spray ring" in AC_P28


def test_heat_and_lighting_academic_passages_are_exam_length() -> None:
    assert len(AC_P19.split()) >= 700
    assert len(AC_P20.split()) >= 700
    assert len(AC_P21.split()) >= 700
    assert len(GT_S30.split()) >= 700
    assert len(AC_P22.split()) >= 700
    assert len(AC_P23.split()) >= 700
    assert len(AC_P24.split()) >= 700
    assert len(GT_S34.split()) >= 700
    assert "48-hour replacement" in AC_P19
    assert "form CR-4" in AC_P23
    assert "courtyard sofa" in AC_P24


def test_gate_and_saltmarsh_academic_passages_are_exam_length() -> None:
    assert len(AC_P13.split()) >= 700
    assert len(AC_P14.split()) >= 700
    assert len(AC_P15.split()) >= 700
    assert len(AC_P16.split()) >= 700
    assert len(AC_P17.split()) >= 700
    assert len(AC_P18.split()) >= 700
    assert len(GT_S22.split()) >= 700
    assert len(GT_S26.split()) >= 700
    assert "managed-realignment" in AC_P13
    assert "4.2 metres" in AC_P16
    assert "20 miles per hour" in AC_P18


def test_early_academic_passages_are_exam_length() -> None:
    assert len(AC_P1.split()) >= 700
    assert len(AC_P2.split()) >= 700
    assert len(AC_P3.split()) >= 700
    assert len(AC_P4.split()) >= 700
    assert len(AC_P5.split()) >= 700
    assert len(AC_P6.split()) >= 700
    assert len(AC_P7.split()) >= 700
    assert len(AC_P8.split()) >= 700
    assert len(AC_P9.split()) >= 700
    assert len(AC_P10.split()) >= 700
    assert len(AC_P11.split()) >= 700
    assert len(AC_P12.split()) >= 700
    assert len(GT_S3.split()) >= 700
    assert len(GT_S6.split()) >= 700
    assert len(GT_S12.split()) >= 700
    assert len(GT_S17.split()) >= 700
    assert "waggle dance" in AC_P2
    assert "third consecutive night" in AC_P7
    assert "fifteen-minute" in AC_P10.lower()
    assert "00:30" in AC_P12


def test_grass_section1_is_notes_not_a_form() -> None:
    assert len(GRASS_NOTES_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in GRASS_NOTES_QUESTIONS)
    assert all(item.get("options", {}).get("notes") for item in GRASS_NOTES_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in GRASS_NOTES_QUESTIONS)
    assert any(item["canonical"] == "Hale" for item in GRASS_NOTES_QUESTIONS)
    assert any(item["canonical"] == "Bay 6" for item in GRASS_NOTES_QUESTIONS)
    assert any(item["canonical"] == "SK-4" for item in GRASS_NOTES_QUESTIONS)


def test_grass_section2_is_a_unique_map() -> None:
    mapped = [item for item in GRASS_MAP_QUESTIONS if item["qtype"] == "diagram_label"]
    assert len(mapped) == 7
    assert all(item.get("options", {}).get("unique") for item in mapped)
    assert {item["canonical"] for item in mapped} == {"A", "B", "C", "D", "E", "F", "G"}


def test_grass_section3_matches_speakers() -> None:
    matched = [item for item in GRASS_MATCH_QUESTIONS if item["qtype"] == "matching_features"]
    assert len(matched) == 7
    assert {item["canonical"] for item in matched} == {"A", "B", "C"}
    assert sum(1 for item in GRASS_MATCH_QUESTIONS if item["qtype"] == "mcq_multi") == 2


def test_grass_talks_are_exam_length() -> None:
    assert len(GRASS_S1.split()) >= 180
    assert len(GRASS_S2.split()) >= 180
    assert len(GRASS_S3.split()) >= 220
    assert len(GRASS_S4.split()) >= 220
    assert len(GRASS_FLOW_QUESTIONS) == 10
    assert all(item["qtype"] == "flowchart_completion" for item in GRASS_FLOW_QUESTIONS)


def test_loft_and_hub_section3_are_unique_exam_length() -> None:
    clone = "lock the briefing"
    civic = (LOFT_S3, HUB_S3, MIST_S3, BAY_S3, FRIDGE_S3, MATCH_S3, BRIEF_S3, KILN_S3, DOME_S3, GRASS_S3)
    for script in civic:
        assert len(script.split()) >= 220
        assert clone not in script
    assert "souvenir kit" in LOFT_S3
    assert "souvenir rack" in HUB_S3
    assert "fountain" in MIST_S3
    assert "padlock" in BAY_S3
    assert "harvest box" in FRIDGE_S3
    assert "night-bus demand" in MATCH_S3
    assert "tidal gate" in BRIEF_S3
    assert "extension six six three" in LOFT_S3
    assert "extension seven seven four" in HUB_S3
    assert "extension three zero eight" in MIST_S3
    assert "extension four four one" in BAY_S3
    assert "extension five five two" in FRIDGE_S3
    assert "form KF-6" in KILN_S3
    assert "postcard star chart" in DOME_S3
    assert "Bay 6 log" in GRASS_S3


def test_grass_paper_is_a_full_listening_exam() -> None:
    assert len(GRASS_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in GRASS_QUESTIONS)
    assert {item.get("audio_order") for item in GRASS_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("notes") for item in GRASS_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in GRASS_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in GRASS_QUESTIONS)
    assert any(item.get("options", {}).get("flowchart") for item in GRASS_QUESTIONS)
    assert [item["number"] for item in GRASS_QUESTIONS] == list(range(1, 41))


def test_loom_paper_is_a_full_listening_exam() -> None:
    assert len(LOOM_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in LOOM_QUESTIONS)
    assert {item.get("audio_order") for item in LOOM_QUESTIONS} == {1, 2, 3, 4}
    assert any(item["qtype"] == "table_completion" for item in LOOM_QUESTIONS)
    assert any(item.get("options", {}).get("flowchart") for item in LOOM_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in LOOM_QUESTIONS)
    assert any(item["qtype"] == "summary_completion" for item in LOOM_QUESTIONS)
    assert [item["number"] for item in LOOM_QUESTIONS] == list(range(1, 41))


def test_fridge_notes_are_not_a_form() -> None:
    assert len(FRIDGE_QUESTIONS) == 10
    assert all(item["qtype"] == "note_completion" for item in FRIDGE_QUESTIONS)
    assert all(item.get("options", {}).get("notes") for item in FRIDGE_QUESTIONS)
    assert not any(item.get("options", {}).get("form") for item in FRIDGE_QUESTIONS)
    assert any(item["canonical"] == "Ruiz" for item in FRIDGE_QUESTIONS)
    assert any(item["canonical"] == "FS-3" for item in FRIDGE_QUESTIONS)
    assert any(item["canonical"] == "Hatch 2" for item in FRIDGE_QUESTIONS)


def test_code_table_is_section2() -> None:
    assert len(CODE_QUESTIONS) == 10
    assert all(item["qtype"] == "table_completion" for item in CODE_QUESTIONS)
    assert all(item.get("options", {}).get("table") for item in CODE_QUESTIONS)
    assert any(item["canonical"] == "6:40" for item in CODE_QUESTIONS)
    assert any(item["canonical"] == "Window 7" for item in CODE_QUESTIONS)
    assert grade_item(qtype="table_completion", student_answer="Monday", canonical="Tuesday")["correct"] is False


def test_yard_paper_is_a_full_listening_exam() -> None:
    assert len(YARD_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in YARD_QUESTIONS)
    assert {item.get("audio_order") for item in YARD_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in YARD_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in YARD_QUESTIONS)
    assert any(item["qtype"] == "flowchart_completion" for item in YARD_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in YARD_QUESTIONS)
    assert [item["number"] for item in YARD_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in YARD_QUESTIONS if item.get("options", {}).get("map"))


def test_dock_paper_is_a_full_listening_exam() -> None:
    assert len(DOCK_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in DOCK_QUESTIONS)
    assert {item.get("audio_order") for item in DOCK_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in DOCK_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in DOCK_QUESTIONS)
    assert any(item.get("options", {}).get("diagram") for item in DOCK_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in DOCK_QUESTIONS)
    assert [item["number"] for item in DOCK_QUESTIONS] == list(range(1, 41))


def test_lane_paper_is_a_full_listening_exam() -> None:
    assert len(LANE_QUESTIONS) == 40
    assert not any(item["qtype"] == "tfng" for item in LANE_QUESTIONS)
    assert {item.get("audio_order") for item in LANE_QUESTIONS} == {1, 2, 3, 4}
    assert any(item.get("options", {}).get("form") for item in LANE_QUESTIONS)
    assert any(item.get("options", {}).get("map") for item in LANE_QUESTIONS)
    assert any(item["qtype"] == "matching_features" for item in LANE_QUESTIONS)
    assert [item["number"] for item in LANE_QUESTIONS] == list(range(1, 41))
    assert all(item.get("options", {}).get("unique") for item in LANE_QUESTIONS if item.get("options", {}).get("map"))
    assert any(item["canonical"] == "Malik" for item in KITCHEN_QUESTIONS)
    assert any(item["canonical"] == "41" for item in LIGHTING_QUESTIONS)


def test_speech_stem_prefers_unique_uri_prefix() -> None:
    asset = SimpleNamespace(uri="content/audio/listening_desk_s1_ab12cd.wav", section_label="section1")
    assert speech_stem_for(asset) == "listening_desk_s1"
    assert recording_stems_for(asset)[0] == "listening_desk_s1"
    stale = SimpleNamespace(uri="content/audio/listening_section1.wav", section_label="section1")
    assert speech_stem_for(stale) == "listening_section1"


def test_library_has_form_and_map() -> None:
    assert any(item["qtype"] == "note_completion" and item.get("options", {}).get("form") for item in LIBRARY_QUESTIONS)
    assert any(item["qtype"] == "diagram_label" and item.get("options", {}).get("map") for item in LIBRARY_QUESTIONS)
    assert {item.get("audio_order") for item in LIBRARY_QUESTIONS} == {1, 2, 3, 4}


def test_exam_week_plan_tightens_near_the_date() -> None:
    far = exam_week_plan(40, "listening")
    mid = exam_week_plan(14, "reading")
    near = exam_week_plan(5, "speaking")
    assert far[0]["title"] == "Timed paper"
    assert any("Writing block" in str(item["title"]) for item in mid)
    assert near[0]["title"] == "Full mock"
    assert near[0]["href"] == "/app/mock"
    assert all(item.get("href") for item in far + mid + near)
    assert exam_week_plan(0) == []
    typed = exam_week_plan(40, "reading", "matching_information")
    assert any("qtype=matching_information" in str(item.get("href")) for item in typed)
    assert exam_week_plan(5, "reading", "ynng")[1]["href"] == "/app/reading?qtype=ynng"
    writing = next(item for item in far if item["title"] == "Writing Task 2")
    assert "overview" not in str(writing["detail"]).lower()
    assert "conclusion" in str(writing["detail"]).lower()
    notes = exam_week_plan(40, "listening", "note_completion")
    assert any("notes" in str(item.get("detail", "")).lower() for item in notes)
    assert any("qtype=note_completion" in str(item.get("href")) for item in notes)
    headings = exam_week_plan(40, "reading", "matching_headings")
    assert any("only once" in str(item.get("detail", "")).lower() for item in headings)
    endings = exam_week_plan(40, "reading", "matching_sentence_endings")
    assert any("ending" in str(item.get("detail", "")).lower() for item in endings)


def test_weakest_focus_prefers_recency_band() -> None:
    skill, qtype = weakest_focus(
        [
            {"skill": "listening", "latest_band": 5.0, "recency_band": 7.0},
            {"skill": "reading", "latest_band": 8.0, "recency_band": 5.5},
            {"skill": "writing", "latest_band": 6.5, "recency_band": None},
        ],
        {
            "reading:ynng": {"skill": "reading", "qtype": "ynng", "correct": 1, "total": 10},
            "reading:tfng": {"skill": "reading", "qtype": "tfng", "correct": 8, "total": 10},
            "listening:map_label": {"skill": "listening", "qtype": "map_label", "correct": 0, "total": 10},
        },
    )
    assert skill == "reading"
    assert qtype == "ynng"
    assert weakest_focus([], {}) == (None, None)


def test_clinic_has_form_and_map() -> None:
    assert any(item["qtype"] == "note_completion" and item.get("options", {}).get("form") for item in CLINIC_QUESTIONS)
    assert any(item["qtype"] == "diagram_label" and item.get("options", {}).get("map") for item in CLINIC_QUESTIONS)
    assert {item.get("audio_order") for item in CLINIC_QUESTIONS} == {1, 2, 3, 4}


def test_listening_bank_items_have_keys() -> None:
    for bank in (
        CAMPUS_QUESTIONS,
        HOUSING_QUESTIONS,
        CLINIC_QUESTIONS,
        LIBRARY_QUESTIONS,
        RIVERSIDE_QUESTIONS,
        HARBOUR_QUESTIONS,
        SPORTS_QUESTIONS,
        GARDEN_QUESTIONS,
        SEMINAR_QUESTIONS,
        LECTURE_QUESTIONS,
        DESK_QUESTIONS,
        FERRY_QUESTIONS,
        CHOOSE_TWO_QUESTIONS,
        PASS_QUESTIONS,
        MATCH_QUESTIONS,
        QUAY_QUESTIONS,
        MUSEUM_QUESTIONS,
        WHARF_QUESTIONS,
        BRIEF_QUESTIONS,
        TIDAL_QUESTIONS,
        PIER_QUESTIONS,
        LANE_QUESTIONS,
        KITCHEN_QUESTIONS,
        NURSERY_QUESTIONS,
        CLUB_QUESTIONS,
        LIGHTING_QUESTIONS,
        STACK_QUESTIONS,
        KILN_QUESTIONS,
        DOME_QUESTIONS,
    ):
        for item in bank:
            assert validate_question(item) == []


def test_new_qtypes_are_allowed() -> None:
    assert "matching_sentence_endings" in ALLOWED_QTYPES
    assert "map_label" in ALLOWED_QTYPES
    assert "mcq_multi" in ALLOWED_QTYPES
    errors = validate_question(
        {
            "qtype": "matching_sentence_endings",
            "stem": "Article processing charges",
            "canonical": "A",
        }
    )
    assert errors == []


def test_map_label_grades_letters() -> None:
    assert grade_item(qtype="diagram_label", student_answer="A", canonical="A")["correct"] is True
    assert grade_item(qtype="diagram_label", student_answer="B", canonical="A")["correct"] is False
    over = grade_item(
        qtype="completion",
        student_answer="the last eighty metres",
        canonical="80",
        variants=["eighty"],
        word_limit=3,
    )
    assert over["correct"] is False
    assert over["details"]["reason"] == "word_limit"


def test_writing_bank_has_map_process_table() -> None:
    t1 = [row for row in CURATED_WRITING if row["module"] == "academic" and row["task"] == "task1"]
    kinds = {((row.get("payload") or {}).get("visual") or {}).get("kind") for row in t1}
    assert {"map", "process", "table", "combo"} <= kinds
    assert any((row.get("payload") or {}).get("model_answer") for row in t1)


def test_web_speaking_fallback_adds_three_part1_topics() -> None:
    from pathlib import Path

    source = Path(__file__).resolve().parents[2].joinpath("web/src/lib/speakingBank.ts").read_text(encoding="utf-8")
    assert "function part1Topics" in source
    assert "EXTRA_PART1" in source
    assert "Work or college / a course you took" in source
    assert "Transport / a journey at night" in source
    assert "Neighbours / a time you helped someone" in source
    assert "Transport / a time you waited after dark" in source
    assert "Environment / a planted street" in source
    assert "function part1TopicAt" in source
    shell = Path(__file__).resolve().parents[2].joinpath("web/src/components/AppShell.tsx").read_text(encoding="utf-8")
    assert '<main className="main" id="main">' in shell
    assert 'label: "Speak"' in shell
    assert "Skip to content" in shell
    progress = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/progress/page.tsx").read_text(
        encoding="utf-8"
    )
    assert "Practise" in progress
    assert "part1_topics: paper.speaking.part1_topics" in Path(__file__).resolve().parents[2].joinpath("web/src/app/app/speaking/page.tsx").read_text(encoding="utf-8")
    mockPage = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/mock/page.tsx").read_text(encoding="utf-8")
    assert "Clock starts when you begin Listening" in mockPage
    assert "beginSkill" in mockPage
    labels = Path(__file__).resolve().parents[2].joinpath("web/src/lib/labels.ts").read_text(encoding="utf-8")
    assert "choose-two" in labels
    assert "ferry-table" in labels
    assert "function matchesDrill" in labels
    visuals = Path(__file__).resolve().parents[2].joinpath("web/src/lib/taskVisuals.ts").read_text(encoding="utf-8")
    assert "harbour-ferry-table" in visuals
    assert "harbour-ferry passenger numbers" in visuals
    assert "tidal-gate-process" in visuals
    assert "night-bus-table" in visuals
    assert "repair-cafe-table" in visuals
    assert "cargo-hub-table" in visuals
    assert "glacier-melt-table" in visuals
    assert "id: \"glacierstake\"" in source or 'id: "glacierstake"' in source
    assert "id: \"handloom\"" in source or 'id: "handloom"' in source
    assert "hand-loom-combo" in visuals
    assert "seagrass-line" in visuals
    assert "id: \"seagrass\"" in source or 'id: "seagrass"' in source
    assert "Museums / a talk you attended" in source
    tts = Path(__file__).resolve().parents[1].joinpath("app/services/tts.py").read_text(encoding="utf-8")
    assert "def _render_sapi" in tts
    assert 'engine in {"auto", "sapi"}' in tts
    assert "Windows SAPI" in tts
    qtypes = Path(__file__).resolve().parents[2].joinpath("web/src/components/exam/QuestionTypes.tsx").read_text(
        encoding="utf-8"
    )
    assert "diagram_label" in qtypes
    assert "takenPlaces" in qtypes
    assert 'kind: "diagram"' in qtypes or "kind: \"diagram\"" in qtypes
    assert "ExamDiagram" in qtypes
    assert "disabled={locked || taken}" in qtypes
    assert "onKeyDown" in qtypes
    progress_src = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/progress/page.tsx").read_text(
        encoding="utf-8"
    )
    home_src = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/page.tsx").read_text(encoding="utf-8")
    assert "Recency" in progress_src
    assert "weakest_skill" in progress_src
    assert "focus skill" in progress_src
    assert "weakest_skill" in home_src
    assert "focus skill" in home_src
    schema_src = Path(__file__).resolve().parents[1].joinpath("app/schemas/evaluations.py").read_text(encoding="utf-8")
    assert "recency_band" in schema_src
    assert "weakest_skill" in schema_src
    assert "weakest_qtype" in schema_src
    practice = Path(__file__).resolve().parents[2].joinpath("web/src/components/ObjectivePractice.tsx").read_text(encoding="utf-8")
    assert "useTextHighlights" in practice
    assert "nb-qhl-" in practice
    assert "matchesDrill(item.slug, item.title, wantedType)" in practice
    results = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/results/[id]/page.tsx").read_text(encoding="utf-8")
    assert "grapheme-to-phoneme proxy" in results or "not a trained phoneme ASR" in results
    assert "word_limit" in results
    assert "automatic zero" in results
    assert results.count(")}\n          )}") == 0


def test_speaking_packs_have_three_part1_topics() -> None:
    for row in CURATED_SPEAKING:
        topics = (row.get("payload") or {}).get("speaking", {}).get("part1_topics") or []
        assert len(topics) >= 3


def test_recency_weights_newer_sits() -> None:
    assert recency_weighted_band([5.0, 7.0]) == 6.5
    assert recency_weighted_band([7.0]) == 7.0
    assert recency_weighted_band([]) is None


def test_flowchart_qtype_is_allowed() -> None:
    assert "flowchart_completion" in ALLOWED_QTYPES
    errors = validate_question(
        {
            "qtype": "flowchart_completion",
            "stem": "Chemical recycling breaks polymers back into ______.",
            "canonical": "feedstock",
        }
    )
    assert errors == []


def test_early_task1_papers_have_model_answers() -> None:
    slugs = {"w-ac-t1-households", "w-ac-t1-energy-mix", "w-ac-t1-internet", "w-ac-t1-library"}
    found = {
        row["slug"]
        for row in CURATED_WRITING
        if row["slug"] in slugs and (row.get("payload") or {}).get("model_answer")
    }
    assert slugs <= found
    assert any(row["slug"] == "w-ac-t1-museum-combo" and (row.get("payload") or {}).get("visual", {}).get("kind") == "combo" for row in CURATED_WRITING)
    t1 = [row for row in CURATED_WRITING if row["module"] == "academic" and row["task"] == "task1"]
    assert sum(1 for row in t1 if (row.get("payload") or {}).get("model_answer")) >= 9
    gt_letters = [row for row in CURATED_WRITING if row["module"] == "general" and row["task"] == "task1"]
    assert sum(1 for row in gt_letters if (row.get("payload") or {}).get("model_answer")) >= 8
    assert any(row["slug"] == "w-gt-t1-apprenticeship" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-hall" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t2-high-street" for row in CURATED_WRITING)
    t2 = [row for row in CURATED_WRITING if row["task"] == "task2"]
    assert sum(1 for row in t2 if (row.get("payload") or {}).get("model_answer")) == len(t2)
    assert len(CURATED_SPEAKING) >= 10
    assert any(row["slug"] == "s-work-college" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "s-harbour-shift" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t2-night-buses" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t1-harbour-ferry" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-fog-tour" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t2-harbour-tours" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t1-tidal-gate" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-gallery-ticket" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-surge-gates" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-crossings" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-neighbour-help" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-gt-t1-kitchen-sitting" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t1-night-bus" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-night-nursery" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-nursery-place" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-cool-roofs" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-friend-heat" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-heat-shade" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-rain-garden" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t1-mist-kiosk" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-mist-kiosk" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-night-locker" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-night-lockers" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-night-locker" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-night-locker" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-community-fridge" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-community-fridges" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-community-fridge" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-community-fridge" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-repair-cafe" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-repair-cafes" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-repair-cafe" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-repair-cafe" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-cargo-hub" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-cargo-hubs" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-cargo-hub" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-cargo-hub" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-wash-house" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-wash-houses" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-wash-house" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-wash-house" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-night-kiln" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-night-kilns" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-night-kiln" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-night-kiln" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-night-dome" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-night-domes" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-night-dome" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-night-dome" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "s-glacier-stake" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-glacier-stake" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-hand-loom" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-hand-loom" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-seagrass" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-seagrass" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-seagrass" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-seagrass" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-rain-gardens" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-rain-pit" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-rain-garden" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "s-night-bus-wait" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "s-museum-talk" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-cider-press" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-cider-press" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-cider-press" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-cider-press" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-osier-holt" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-osier-holt" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-osier-holt" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-osier-holt" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-lime-kiln" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-lime-kiln" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-lime-kiln" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-lime-kiln" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-reed-fen" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-reed-fen" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-reed-fen" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-reed-fen" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-brick-clamp" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-brick-clamp" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-brick-clamp" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-brick-clamp" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-peat-bog" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-peat-bog" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-peat-bog" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-peat-bog" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-charcoal-hearth" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-charcoal-hearth" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-charcoal-hearth" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-charcoal-hearth" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-pilchard-palace" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-pilchard-palace" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-pilchard-palace" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-pilchard-palace" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-slate-quarry" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-slate-quarry" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-slate-quarry" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-slate-quarry" for row in CURATED_SPEAKING)
    assert any(row["slug"] == "w-ac-t1-tin-stream" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-ac-t2-tin-stream" for row in CURATED_WRITING)
    assert any(row["slug"] == "w-gt-t1-tin-stream" for row in CURATED_WRITING)
    assert any(row["slug"] == "s-tin-stream" for row in CURATED_SPEAKING)
    assert "third consecutive night" in AC_P7
    assert "HLS-3" in GT_S7
    assert "heat pump" in AC_P8.lower()
    assert "Dock C" in GT_S8
    assert "digitisation" in AC_P9.lower() or "digitization" in AC_P9.lower()
    assert "RC-2" in GT_S9
    assert "Bay 2" in GT_S9
    assert "fifteen-minute" in AC_P10.lower()
    assert "LP-4" in GT_S10
    assert "Saturday schools" in AC_P11
    assert "PL-6" in GT_S11
    assert "HAC-9" in GT_S12
    assert "Block D" in GT_S12
    assert "Night buses" in AC_P12
    assert "00:30" in AC_P12
    assert "managed-realignment" in AC_P13
    assert "500 metres" in AC_P15
    assert "HV-3" in GT_S18
    assert "28 mid-size ports" in GT_S22
    assert "4.2 metres" in AC_P16
    assert "20 miles per hour" in AC_P18
    assert "PG-4" in GT_S23
    assert "30 mid-size gates" in GT_S26
    assert "41 mid-size corridors" in AC_P19
    assert "48-hour replacement" in AC_P19
    assert "harvest festival" in AC_P21
    assert "47 mid-size blocks" in AC_P22
    assert "courtyard sofa" in AC_P24
    assert "kerb inlet" in AC_P25
    assert "overflow weir" in AC_P25
    assert "29 mid-size streets" in AC_P26
    assert "form RG-2" in AC_P27
    assert "spray ring" in AC_P28
    assert "14 mid-size stops" in AC_P29
    assert "form MK-4" in AC_P30
    assert "11 mid-size yards" in AC_P32
    assert "locker 12B jammed" in AC_P33
    assert "18 mid-size depots" in AC_P34
    assert "form NL-5" in GT_S43
    assert "extension 441" in GT_S44
    assert "11 mid-size yards" in GT_S46
    assert "13 mid-size porches" in AC_P35
    assert "fridge CF-8 jammed" in AC_P36
    assert "17 mid-size fridges" in AC_P37
    assert "form FS-3" in GT_S47
    assert "extension 552" in GT_S48
    assert "13 mid-size porches" in GT_S50
    assert "14 mid-size workshops" in AC_P38
    assert "vice 7C jammed" in AC_P39
    assert "16 mid-size benches" in AC_P40
    assert "form RC-9" in GT_S51
    assert "extension 663" in GT_S52
    assert "14 mid-size workshops" in GT_S54
    assert "15 mid-size hubs" in AC_P41
    assert "hitch 3A jammed" in AC_P42
    assert "19 mid-size docks" in AC_P43
    assert "form HB-2" in GT_S55
    assert "extension 774" in GT_S56
    assert "15 mid-size hubs" in GT_S58
    assert "12 mid-size wash-houses" in AC_P44
    assert AC_P44.startswith("A\n")
    assert "\nF\n" in AC_P44
    assert "dryer 4B jammed" in AC_P45
    assert "21 mid-size drums" in AC_P46
    assert "form WL-4" in GT_S59
    assert "extension 881" in GT_S60
    assert "12 mid-size wash-houses" in GT_S62
    assert "11 mid-size kilns" in AC_P47
    assert "glaze 2C jammed" in AC_P48
    assert "18 mid-size shelves" in AC_P49
    assert "form KF-6" in GT_S63
    assert "extension 990" in GT_S64
    assert "11 mid-size kilns" in GT_S66
    assert "14 mid-size domes" in AC_P50
    assert "lens 5C jammed" in AC_P51
    assert "22 mid-size eyepieces" in AC_P52
    assert "form OD-1" in GT_S67
    assert "extension 883" in GT_S68
    assert "14 mid-size domes" in GT_S70
    assert "16 mid-size stakes" in AC_P53
    assert AC_P53.startswith("A\n")
    assert "\nF\n" in AC_P53
    assert "stake 14C jammed" in AC_P54
    assert "19 mid-size rods" in AC_P55
    assert "form IC-2" in GT_S71
    assert "extension 406" in GT_S72
    assert "16 mid-size stakes" in GT_S74
    assert "13 mid-size sheds" in AC_P56
    assert AC_P56.startswith("A\n")
    assert "loom 3B jammed" in AC_P57
    assert "17 mid-size looms" in AC_P58
    assert "form LM-8" in GT_S75
    assert "extension 519" in GT_S76
    assert "13 mid-size sheds" in GT_S78
    assert "3.2 tonnes" in AC_P59
    assert AC_P59.startswith("A\n")
    assert "Cafe surveys at 11 a.m." not in AC_P59
    assert "kit SK-4" in AC_P60
    assert "19 mid-size plots" in AC_P61
    assert "kit SK-4" in GT_S79
    assert "400 g bag" in GT_S80
    assert "cafe waiting-list" in GT_S81
    assert "14 mid-size plots" in GT_S82
    assert "MK-4" in GT_S39
    assert "extension 308" in GT_S40
    assert "14 mid-size stops" in GT_S42
    assert "RG-2" in GT_S35
    assert "extension 214" in GT_S36
    assert "29 mid-size streets" in GT_S38
    assert "CR-4" in GT_S31
    assert "form HW-1" in GT_S34
    assert "NN-3" in GT_S27
    assert "last 80 metres" in GT_S30
    assert "EM-1" in GT_S13
    assert "Tuesday basket" in GT_S17
    from pathlib import Path

    seed = Path(__file__).resolve().parents[1].joinpath("app/seed_content.py").read_text(encoding="utf-8")
    smoke = Path(__file__).resolve().parents[3].joinpath("e2e/studio-smoke.spec.ts").read_text(encoding="utf-8")
    assert "demo@northband.app" in smoke
    assert "Oast-house form, unique map" in smoke
    assert "Cider-press table, unique map" in smoke
    assert "Osier-holt short answers" in smoke
    assert "Lime-kiln notes, unique map" in smoke
    assert "Reed-fen table, packing flow-chart" in smoke
    assert "Brick-clamp form, packing flow-chart" in smoke
    assert "Peat-bog short answers, unique map" in smoke
    assert "Academic full mock v28" in smoke
    assert "Academic full mock v29" in smoke
    assert "Academic full mock v30" in smoke
    assert "Academic full mock v31" in smoke
    assert "Academic full mock v32" in smoke
    assert "Academic full mock v33" in smoke
    assert "Academic full mock v34" in smoke
    assert "Academic full mock v35" in smoke
    assert "Academic full mock v36" in smoke
    assert "Academic full mock v37" in smoke
    assert "Academic full mock v38" in smoke
    assert "Tin-stream table, unique map" in smoke
    assert "SEED_BANK_VERSION = 99" in seed
    assert "bank-seed-stamp" in seed
    assert "already current" in seed
    assert "prompt_version" in seed
    assert "listening-shared-fog-v1" in seed
    assert "reading-ac-exam-pack-v22" in seed
    assert "reading-gt-exam-pack-v22" in seed
    assert "Academic full mock v22" in seed
    assert "listening-shared-ice-v1" in seed
    assert "reading-ac-exam-pack-v23" in seed
    assert "reading-gt-exam-pack-v23" in seed
    assert "Academic full mock v23" in seed
    assert "listening-shared-rope-v1" in seed
    assert "reading-ac-exam-pack-v24" in seed
    assert "reading-gt-exam-pack-v24" in seed
    assert "Academic full mock v24" in seed
    assert "listening-shared-oyster-v1" in seed
    assert "reading-ac-exam-pack-v25" in seed
    assert "reading-gt-exam-pack-v25" in seed
    assert "Academic full mock v25" in seed
    assert "listening-shared-salt-v1" in seed
    assert "reading-ac-exam-pack-v26" in seed
    assert "reading-gt-exam-pack-v26" in seed
    assert "Academic full mock v26" in seed
    assert "listening-shared-mill-v1" in seed
    assert "reading-ac-exam-pack-v27" in seed
    assert "reading-gt-exam-pack-v27" in seed
    assert "Academic full mock v27" in seed
    assert "listening-shared-oast-v1" in seed
    assert "reading-ac-exam-pack-v28" in seed
    assert "reading-gt-exam-pack-v28" in seed
    assert "Academic full mock v28" in seed
    assert "listening-shared-cider-v1" in seed
    assert "reading-ac-exam-pack-v29" in seed
    assert "reading-gt-exam-pack-v29" in seed
    assert "Academic full mock v29" in seed
    assert "listening-shared-osier-v1" in seed
    assert "reading-ac-exam-pack-v30" in seed
    assert "reading-gt-exam-pack-v30" in seed
    assert "Academic full mock v30" in seed
    assert "listening-shared-lime-v1" in seed
    assert "reading-ac-exam-pack-v31" in seed
    assert "reading-gt-exam-pack-v31" in seed
    assert "Academic full mock v31" in seed
    assert "listening-shared-reed-v1" in seed
    assert "reading-ac-exam-pack-v32" in seed
    assert "reading-gt-exam-pack-v32" in seed
    assert "Academic full mock v32" in seed
    assert "listening-shared-clamp-v1" in seed
    assert "reading-ac-exam-pack-v33" in seed
    assert "reading-gt-exam-pack-v33" in seed
    assert "Academic full mock v33" in seed
    assert "listening-shared-peat-v1" in seed
    assert "reading-ac-exam-pack-v34" in seed
    assert "reading-gt-exam-pack-v34" in seed
    assert "Academic full mock v34" in seed
    assert "listening-shared-charcoal-v1" in seed
    assert "reading-ac-exam-pack-v35" in seed
    assert "reading-gt-exam-pack-v35" in seed
    assert "Academic full mock v35" in seed
    assert "listening-shared-pilchard-v1" in seed
    assert "reading-ac-exam-pack-v36" in seed
    assert "reading-gt-exam-pack-v36" in seed
    assert "Academic full mock v36" in seed
    assert "listening-shared-slate-v1" in seed
    assert "reading-ac-exam-pack-v37" in seed
    assert "reading-gt-exam-pack-v37" in seed
    assert "Academic full mock v37" in seed
    assert "listening-shared-tin-v1" in seed
    assert "reading-ac-exam-pack-v38" in seed
    assert "reading-gt-exam-pack-v38" in seed
    assert "Academic full mock v38" in seed
    assert "listening-shared-dome-v1" in seed
    assert "reading-ac-exam-pack-v18" in seed
    assert "reading-gt-exam-pack-v18" in seed
    assert "Academic full mock v18" in seed
    assert "listening-shared-stake-v1" in seed
    assert "reading-ac-exam-pack-v19" in seed
    assert "reading-gt-exam-pack-v19" in seed
    assert "Academic full mock v19" in seed
    assert "listening-shared-loom-v1" in seed
    assert "reading-ac-exam-pack-v20" in seed
    assert "reading-gt-exam-pack-v20" in seed
    assert "Academic full mock v20" in seed
    assert "listening-shared-dome-form-v1" in seed
    assert "listening-shared-kiln-v1" in seed
    assert "reading-ac-exam-pack-v17" in seed
    assert "reading-gt-exam-pack-v17" in seed
    assert "Academic full mock v17" in seed
    assert "listening-shared-kiln-notes-v1" in seed
    assert "wash_endings" in seed
    assert "listening-shared-stack-v1" in seed
    assert "reading-ac-exam-pack-v16" in seed
    assert "reading-gt-exam-pack-v16" in seed
    assert "Academic full mock v16" in seed
    assert "listening-shared-wash-form-v1" in seed
    assert "wash_headings" in seed
    assert '_headings("Paragraph A", "iii", wash_headings)' in seed
    assert "wash_info" in seed
    assert "_matching_info(" in seed
    assert "listening-shared-hub-v1" in seed
    assert "reading-ac-exam-pack-v15" in seed
    assert "reading-gt-exam-pack-v15" in seed
    assert "Academic full mock v15" in seed
    assert "listening-shared-hub-notes-v1" in seed
    assert "listening-shared-loft-v1" in seed
    assert "reading-ac-exam-pack-v14" in seed
    assert "reading-gt-exam-pack-v14" in seed
    assert "Academic full mock v14" in seed
    assert "listening-shared-loft-notes-v1" in seed
    assert "listening-shared-porch-v1" in seed
    assert "reading-ac-exam-pack-v13" in seed
    assert "reading-gt-exam-pack-v13" in seed
    assert "Academic full mock v13" in seed
    assert "listening-shared-fridge-notes-v1" in seed
    assert "listening-shared-code-table-v1" in seed
    assert "reading-ac-exam-pack-v12" in seed
    assert "reading-gt-exam-pack-v12" in seed
    assert "listening-shared-yard-v1" in seed
    assert "listening-shared-bay-v1" in seed
    assert "listening-shared-bay-map-v1" in seed
    assert "Academic full mock v12" in seed
    assert "listening-shared-locker-flow-v1" in seed
    assert "reading-ac-names-v1" in seed
    assert "listening-shared-summary-v1" in seed
    assert "listening-shared-basin-v1" in seed
    assert "listening-shared-kiosk-v1" in seed
    assert "listening-shared-mist-sentence-v1" in seed
    assert "reading-ac-exam-pack-v10" in seed
    assert "reading-gt-exam-pack-v10" in seed
    assert "reading-ac-exam-pack-v11" in seed
    assert "reading-gt-exam-pack-v11" in seed
    assert "Academic full mock v10" in seed
    assert "Academic full mock v11" in seed
    assert "reading-ac-classify-v1" in seed
    assert "reading-ac-choosetwo-v1" in seed
    assert "reading-ac-diagram-v1" in seed
    assert "listening-shared-diagram-v1" in seed
    assert "listening-shared-dock-v1" in seed
    assert "Academic full mock v9" in seed
    assert "reading-ac-exam-pack-v9" in seed
    assert "reading-gt-exam-pack-v9" in seed
    assert "reading, ar8," in seed or "ar8," in seed
    assert "reading-gt-features-v1" in seed
    assert '"word_limit": 3' in seed
    assert '_headings("Paragraph D", "vii"' in seed
    assert "reading-ac-exam-pack-v4" in seed
    assert "reading-gt-exam-pack-v4" in seed
    assert "reading-ac-exam-pack-v5" in seed
    assert "reading-gt-exam-pack-v5" in seed
    assert "reading-ac-exam-pack-v6" in seed
    assert "reading-gt-exam-pack-v6" in seed
    assert "reading-ac-exam-pack-v7" in seed
    assert "reading-ac-exam-pack-v8" in seed
    assert "reading-gt-exam-pack-v8" in seed
    assert "reading-ac-endings-v1" in seed
    assert "listening-shared-lane-v1" in seed
    assert "listening-shared-kitchen-v1" in seed
    assert "Academic full mock v8" in seed
    assert "reading-ac-information-v1" in seed
    assert "reading-ac-ynng-v1" in seed
    assert "reading-ac-summary-v1" in seed
    assert "reading-ac-short-v1" in seed
    assert "reading-ac-table-v1" in seed
    assert "reading-ac-notes-v1" in seed
    assert "listening-shared-sentence-v1" in seed
    assert "_matching_info(\"False closures when operators trusted a single tide gauge\"" in seed or "reading-ac-information-v1" in seed
    assert "reading-gt-exam-pack-v7" in seed
    assert "listening-shared-riverside-v1" in seed
    assert "listening-shared-harbour-v1" in seed
    assert "listening-shared-quay-v1" in seed
    assert "listening-shared-pier-v1" in seed
    assert "listening-shared-museum-v1" in seed
    assert "listening-shared-wharf-v1" in seed
    assert "listening-shared-match-v1" in seed
    assert "listening-shared-desk-v1" in seed
    assert "listening-shared-choose-two-v1" in seed
    assert "listening-shared-ferry-table-v1" in seed
    assert "listening-shared-pass-flow-v1" in seed
    assert "_headings(\"Paragraph A\", \"i\", night_bus_headings)" in seed or "night_bus_headings" in seed
    assert "mcq_multi" in seed
    assert "Academic full mock v4" in seed
    assert "Academic full mock v5" in seed
    assert "Academic full mock v6" in seed
    assert "General Training full mock v4" in seed
    assert "General Training full mock v5" in seed
    assert "General Training full mock v6" in seed
    assert "Academic full mock v7" in seed
    assert "General Training full mock v7" in seed
    assert "CURATED_SPEAKING[-1]" in seed
    assert seed.count("passage_order\": 3") >= 4


def test_gold_set_covers_task1_and_speaking_parts() -> None:
    writing_ids = {row["id"] for row in GOLD_WRITING}
    speaking_ids = {row["id"] for row in GOLD_SPEAKING}
    assert {
        "ac-t1-process-6",
        "ac-t1-map-7",
        "gt-t1-informal",
        "ac-t1-combo-7",
        "gt-t1-apprenticeship",
        "gt-t1-hall",
        "ac-t1-harbour-ferry",
        "gt-t1-fog-tour",
        "ac-t1-tidal-gate",
        "gt-t1-gallery-ticket",
        "ac-t2-crossings",
        "gt-t1-kitchen-sitting",
        "ac-t1-night-bus",
        "gt-t1-nursery-place",
        "ac-t2-cool-roofs",
        "gt-t1-friend-heat",
        "ac-t1-rain-garden",
        "ac-t2-rain-gardens",
        "gt-t1-rain-pit",
        "ac-t1-night-locker",
        "ac-t2-night-lockers",
        "gt-t1-night-locker",
        "ac-t1-community-fridge",
        "ac-t2-community-fridges",
        "gt-t1-community-fridge",
        "ac-t1-repair-cafe",
        "ac-t2-repair-cafes",
        "gt-t1-repair-cafe",
        "ac-t1-cargo-hub",
        "ac-t2-cargo-hubs",
        "gt-t1-cargo-hub",
        "ac-t1-wash-house",
        "ac-t2-wash-houses",
        "gt-t1-wash-house",
        "ac-t1-night-kiln",
        "ac-t2-night-kilns",
        "gt-t1-night-kiln",
        "ac-t1-night-dome",
        "ac-t2-night-domes",
        "gt-t1-night-dome",
    } <= writing_ids
    assert {"sp-p3-7", "sp-full-thin-5"} <= speaking_ids
    assert all("human_overall" in row for row in GOLD_WRITING)
    assert all("human_overall" in row for row in GOLD_SPEAKING)


def test_speaking_filler_rate_is_per_100_words() -> None:
    tools = analyze_text(
        text="Um I like the park. Uh that is it.",
        skill="speaking",
        module="academic",
        task="part1",
        prompt="hometown",
    )
    assert tools["filler_count"] >= 2
    assert tools["filler_per_100_words"] > 0


def test_analyze_text_flags_two_part_task2() -> None:
    one_side = analyze_text(
        text="I think night buses are useful. In my opinion every city should run them.",
        skill="writing",
        module="academic",
        task="task2",
        prompt="Discuss both views and give your own opinion about night buses.",
    )
    assert one_side["two_part_prompt"] is True
    assert one_side["two_part_covered"] is False
    both = analyze_text(
        text="Some people say night buses help workers. Others worry about noise. I think cities should keep them.",
        skill="writing",
        module="academic",
        task="task2",
        prompt="Discuss both views and give your own opinion about night buses.",
    )
    assert both["two_part_covered"] is True
    listed = analyze_text(
        text="The main advantage is cheaper travel. A disadvantage is lost shops in the high street.",
        skill="writing",
        module="academic",
        task="task2",
        prompt="Do the advantages of this outweigh the disadvantages?",
    )
    assert listed["two_part_covered"] is False
    verdict = analyze_text(
        text="The main advantage is cheaper travel. A disadvantage is lost shops. On balance the advantages outweigh the costs.",
        skill="writing",
        module="academic",
        task="task2",
        prompt="Do the advantages of this outweigh the disadvantages?",
    )
    assert verdict["two_part_covered"] is True
    simple = "Cities need night buses. People like them. Workers use them. Shops stay open. " * 20
    simple_tools = analyze_text(
        text=simple,
        skill="writing",
        module="academic",
        task="task2",
        prompt="Do the advantages of this outweigh the disadvantages?",
    )
    assert simple_tools["has_complex_syntax"] is False
    complex_tools = analyze_text(
        text=simple + "People use them because the last train has gone.",
        skill="writing",
        module="academic",
        task="task2",
        prompt="Do the advantages of this outweigh the disadvantages?",
    )
    assert complex_tools["has_complex_syntax"] is True
    informal = analyze_text(
        text="Hi Sam, thanks a lot — I can't wait to see you. See you soon, Ada",
        skill="writing",
        module="general",
        task="task1",
        prompt="Write a letter to your friend about a hot room.",
    )
    assert informal["letter_register_expected"] == "informal"
    assert informal["letter_register_ok"] is True
    no_opinion = analyze_text(
        text="There are many arguments about cool roofs. Cities have different budgets and streets.",
        skill="writing",
        module="academic",
        task="task2",
        prompt="To what extent do you agree or disagree that cities should fund cool roofs?",
    )
    assert no_opinion["opinion_required"] is True
    assert no_opinion["opinion_present"] is False
    off = analyze_text(
        text=(
            "A white roof can lower a satellite reading, but people walk at pavement height. "
            "I disagree that cool roofs should take the whole heat budget. "
            "Roofs matter on warehouses that renters cannot alter, yet without trees a reflected roof still cooks the bus stop. "
            "The useful pair is a mandatory cool-roof code for new sheds and a city that plants and waters pits for three years. "
            "A roof that looks white from space is not a cooler night for the person waiting at the kerb."
        ),
        skill="writing",
        module="academic",
        task="task2",
        prompt="Some people believe unpaid community service should be compulsory in high school. To what extent do you agree or disagree?",
    )
    assert off["off_topic"] is True


def test_password_change_fields_are_on_profile_schema() -> None:
    from pathlib import Path

    source = Path(__file__).resolve().parents[1].joinpath("app/schemas/auth.py").read_text(encoding="utf-8")
    assert "current_password" in source
    assert "new_password" in source
    assert "ForgotPasswordRequest" in source
    assert "ResetPasswordRequest" in source
    auth = Path(__file__).resolve().parents[1].joinpath("app/routers/auth.py").read_text(encoding="utf-8")
    assert "send_password_reset" in auth


def test_writing_editor_checks_overview_and_letter_bullets() -> None:
    from pathlib import Path

    source = Path(__file__).resolve().parents[2].joinpath("web/src/lib/labels.ts").read_text(encoding="utf-8")
    assert "export function writingChecks" in source
    assert "OVERVIEW_MARKERS" in source
    assert "missingBullets" in source
    assert "twoPartCovered" in source
    assert "letterRegisterOk" in source
    assert "opinionPresent" in source
    assert "task1PersonalOpinion" in source
    assert "offTopic" in source
    assert "copiedQuestion" in source
    assert "letterOpened" in source
    assert "opts?.unique" in source or "opts?.unique" in source
    assert "You may use each option only once." in source
    assert "You may use any option more than once." in source
    assert "missingVisualFeatures" in source
    assert "cannedEssay" in source
    assert "inventedFigures" in source
    assert "missingChartFigures" in source
    assert "weakParagraphs" in source
    assert "hasConclusion" in source
    assert "letterSignedOff" in source
    assert "hasComparison" in source
    assert "needsComparison" in source
    assert "hasProcessSequence" in source
    assert "needsProcessSequence" in source
    assert "colloquialEnglish" in source
    assert "hasExamples" in source
    assert "hasComplexSyntax" in source
    assert "visualFeatureLabels" in Path(__file__).resolve().parents[2].joinpath("web/src/lib/taskVisuals.ts").read_text(
        encoding="utf-8"
    )
    page = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/writing/page.tsx").read_text(encoding="utf-8")
    assert "write-checks" in page
    assert "Overview language detected" in page
    assert "Both parts of the question look covered" in page
    assert "A personal position is visible" in page
    assert "Formal register looks right for this reader" in page
    assert "Academic Task 1 should not include personal opinion" in page
    assert "The essay looks off-topic for this question" in page
    assert "Rewrite the question in your own words" in page
    assert "Open the letter" in page
    assert "Mention every category or stage" in page
    assert "Avoid memorised template phrases" in page
    assert "Use only figures from the chart or diagram" in page
    assert "Select and report figures from the chart or table" in page
    assert "Close with a conclusion that restates your position" in page
    assert "Close the letter" in page
    assert "Make comparisons where relevant" in page
    assert "Describe the stages in order" in page
    assert "Keep Task 2 formal" in page
    assert "Add a clear example" in page
    assert "Name both sides and say which outweighs" in page
    assert "Use some complex sentences" in page
    assert "findTaskVisual" in page
    speaking = Path(__file__).resolve().parents[2].joinpath("web/src/lib/speakingBank.ts").read_text(encoding="utf-8")
    assert "export function cueCoverage" in speaking
    assert "export function part3Abstract" in speaking
    assert "export function part1TooShort" in speaking
    assert "export function part2Canned" in speaking
    assert "export function part2OffTopic" in speaking
    assert "export function fillerDensity" in speaking
    assert "export function part3TooShort" in speaking
    speak_src = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/speaking/page.tsx").read_text(
        encoding="utf-8"
    )
    assert "Part 3 looks general, not only personal" in speak_src
    assert "Part 1 answers are short" in speak_src
    assert "Part 1 sounds memorised" in speak_src
    assert "Part 2 sounds memorised" in speak_src
    assert "Part 2 looks off the cue card" in speak_src
    assert "Too many fillers" in speak_src
    assert "paperError" in speak_src
    assert "Part 3 answers are short" in speak_src
    speak_page = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/speaking/page.tsx").read_text(
        encoding="utf-8"
    )
    assert "Cue-card bullets look covered" in speak_page
    objective = Path(__file__).resolve().parents[2].joinpath("web/src/components/ObjectivePractice.tsx").read_text(
        encoding="utf-8"
    )
    assert "Over the" in objective
    assert "word-over" in objective
    assert "nb-hl-" in objective
    assert "exam-notes" in objective
    assert "unique:" in objective
    assert "nb-notes-" in objective
    assert "nb-exam-" in objective
    assert "saved.remaining" in objective
    assert "submittedRef.current" in objective
    assert 'event.key === "f"' in objective or "event.key === 'f'" in objective
    assert "prefers-reduced-motion" in objective
    assert "Start the paper" in objective
    assert "awaitingStart" in objective
    assert "reloadToken" in objective
    assert "Try again" in objective
    assert "field?.focus()" in objective or "querySelector" in objective
    assert "Computer-delivered keys" in objective
    landing = Path(__file__).resolve().parents[2].joinpath("web/src/app/page.tsx").read_text(encoding="utf-8")
    assert 'href="#main"' in landing
    auth = Path(__file__).resolve().parents[2].joinpath("web/src/components/AuthForm.tsx").read_text(encoding="utf-8")
    assert 'id="main"' in auth
    assert "StudioErrorBoundary" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/components/AppShell.tsx"
    ).read_text(encoding="utf-8")
    assert "This page failed to load" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/components/StudioErrorBoundary.tsx"
    ).read_text(encoding="utf-8")
    assert "Full paper: mist form" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "Full paper: locker form" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "Full paper: wash-house form" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "Full paper: night-kiln notes" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "Full paper: observatory form" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "Full paper: glacier short answers" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "Full paper: mill table" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "night lockers, helmet waits" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "Matching names" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/coach/page.tsx"
    ).read_text(encoding="utf-8")
    assert "reloadToken" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/attempts/page.tsx"
    ).read_text(encoding="utf-8")
    assert "reloadToken" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/progress/page.tsx"
    ).read_text(encoding="utf-8")
    assert "reloadToken" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/mock/page.tsx"
    ).read_text(encoding="utf-8")
    assert "reloadToken" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/settings/page.tsx"
    ).read_text(encoding="utf-8")
    assert "reloadToken" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/app/app/page.tsx"
    ).read_text(encoding="utf-8")
    write_page = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/writing/page.tsx").read_text(
        encoding="utf-8"
    )
    assert "Ready to start Writing?" in write_page
    assert "20 minutes for Task 1 and 40 for Task 2" in write_page
    assert "paperError" in write_page
    assert "Try again" in write_page
    assert "removeItem(`nb-exam-" in objective or 'removeItem(`nb-exam-${detail.id}`)' in objective
    desk = Path(__file__).resolve().parents[2].joinpath("web/src/components/ListeningDesk.tsx").read_text(
        encoding="utf-8"
    )
    assert "!exam && (" in desk or "{!exam && (" in desk
    assert "Skip wait and play" in desk
    speaking_src = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/speaking/page.tsx").read_text(
        encoding="utf-8"
    )
    assert "nb-speak-draft" in speaking_src
    labels = Path(__file__).resolve().parents[2].joinpath("web/src/lib/labels.ts").read_text(encoding="utf-8")
    assert "export function criterionDescriptor" in labels
    results = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/results/[id]/page.tsx").read_text(
        encoding="utf-8"
    )
    assert "window.print()" in results
    mock_page = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/mock/page.tsx").read_text(
        encoding="utf-8"
    )
    assert "nb-mock-active" in mock_page
    assert "api.getMock" in mock_page
    assert "listMocks" in mock_page
    api_src = Path(__file__).resolve().parents[2].joinpath("web/src/lib/api.ts").read_text(encoding="utf-8")
    assert "listMocks" in api_src
    mocks = Path(__file__).resolve().parents[1].joinpath("app/routers/mocks.py").read_text(encoding="utf-8")
    assert 'prefix="/mocks"' in mocks
    assert "list_sessions" in mocks
    coach = Path(__file__).resolve().parents[2].joinpath("web/src/app/app/coach/page.tsx").read_text(encoding="utf-8")
    assert "GT Section 1: notices and ads" in coach
    assert "Choose TWO letters" in coach
    assert "Section 2 tables" in coach
    assert "Section 2: locker issue table" in coach
    assert "Section 1: notes, not a form" in coach
    assert "fridge notes, unique map" in coach
    assert "community fridges, empty shelves" in coach
    assert "repair-café notes, unique map" in coach
    assert "repair cafés, overdue tools" in coach
    assert "Section 1: repair-café notes" in coach
    assert "cargo-hub notes, unique map" in coach
    assert "cargo-bike hubs, overdue crates" in coach
    assert "Section 1: cargo-hub notes" in coach
    assert "ExamNotes" in objective
    assert "exam-notes-sheet" in Path(__file__).resolve().parents[2].joinpath(
        "web/src/components/exam/QuestionTypes.tsx"
    ).read_text(encoding="utf-8")
    assert "Section 4 flow-charts" in coach
    assert "gallery form, unique map" in coach
    assert "Which paragraph contains" in coach
    assert "Yes / No / Not Given" in coach
    assert "Summary completion" in coach
    assert "Sentence completion" in coach
    assert "Short-answer questions" in coach
    assert "Reading tables" in coach
    assert "Note completion" in coach
    assert "Matching headings" in coach
    assert "Matching sentence endings" in coach
    assert "Classification (A / B / both)" in coach
    assert "classify-v1" in labels
    assert "Choose TWO letters (Reading)" in coach
    assert "choosetwo-v1" in labels
    assert "Section 4 object diagrams" in coach
    assert "Section 4 summary completion" in coach
    assert "volunteer form, unique map, briefing, lecture summary" in coach
    assert "summary-v1" in labels
    assert "Reading diagrams (object labels)" in coach
    assert "diagram-v1" in labels
    assert "rain-garden" in labels
    assert "bay-v1" in labels
    assert "bay-map" in labels
    assert "code-table" in labels
    assert "fridge-notes" in labels
    assert "porch-map" in labels
    assert "loft-notes" in labels
    assert "loft-map" in labels
    assert "hub-notes" in labels
    assert "hub-map" in labels
    assert "form, unique map, briefing, object diagram" in coach
    assert "kitchen form, unique map" in coach
    assert 'href: "/app/reading?qtype=matching_headings"' in coach
    assert "notes-v1" in labels
    assert 'href: "/app/reading?qtype=tfng"' in coach
    assert "matching_information" in labels
    assert "information-v1" in labels
    assert "sentence-v1" in labels
    assert "short-v1" in labels
    assert "table-v1" in labels
    assert "features-v1" in labels
    assert "Paragraph " in objective
    assert "para-letter" in objective
    assert "Remove highlight" in objective
    assert "tabIndex={0}" in objective
    assert 'id={`q-${question.id}`}' in objective or 'id={`q-${question.id}`}' in objective
    assert "className=\"sr-only\"" in objective
