from pathlib import Path

from app.content.listening_bank import DESK_S1, MUSEUM_S1, all_listening_scripts
from app.services.tts_script import parse_script, script_fingerprint, wav_duration_seconds


def test_all_listening_scripts_are_unique() -> None:
    rows = all_listening_scripts()
    stems = [row["stem"] for row in rows]
    assert len(stems) == len(set(stems))
    assert len(rows) >= 24
    assert "listening_desk_s1" in stems
    assert "listening_museum_s1" in stems
    assert "listening_clinic_s1" in stems
    assert "listening_library_s1" in stems
    assert "listening_gate_s4" in stems
    assert "listening_rain_s4" in stems
    assert "listening_pit_s1" in stems
    assert "listening_pit_s2" in stems
    assert "listening_bay_s1" in stems
    assert "listening_bay_s2" in stems
    assert "listening_bay_s3" in stems
    assert "listening_lock_s4" in stems
    assert "listening_code_s2" in stems
    assert "listening_fridge_s1" in stems
    assert "listening_fridge_s2" in stems
    assert "listening_fridge_s3" in stems
    assert "listening_fridge_s4" in stems
    assert "listening_loft_s1" in stems
    assert "listening_loft_s2" in stems
    assert "listening_loft_s3" in stems
    assert "listening_loft_s4" in stems
    assert "listening_hub_s1" in stems
    assert "listening_hub_s2" in stems
    assert "listening_hub_s3" in stems
    assert "listening_hub_s4" in stems
    assert "listening_wash_s1" in stems
    assert "listening_wash_s2" in stems
    assert "listening_wash_s3" in stems
    assert "listening_wash_s4" in stems
    assert "listening_kiln_s1" in stems
    assert "listening_kiln_s2" in stems
    assert "listening_kiln_s3" in stems
    assert "listening_kiln_s4" in stems
    assert "listening_dome_s1" in stems
    assert "listening_dome_s2" in stems
    assert "listening_dome_s3" in stems
    assert "listening_dome_s4" in stems
    assert "listening_stake_s1" in stems
    assert "listening_stake_s2" in stems
    assert "listening_stake_s3" in stems
    assert "listening_stake_s4" in stems
    assert "listening_loom_s1" in stems
    assert "listening_loom_s2" in stems
    assert "listening_loom_s3" in stems
    assert "listening_loom_s4" in stems
    assert "listening_grass_s1" in stems
    assert "listening_grass_s2" in stems
    assert "listening_grass_s3" in stems
    assert "listening_grass_s4" in stems
    assert "listening_fog_s1" in stems
    assert "listening_fog_s2" in stems
    assert "listening_fog_s3" in stems
    assert "listening_fog_s4" in stems
    assert "listening_ice_s1" in stems
    assert "listening_ice_s2" in stems
    assert "listening_ice_s3" in stems
    assert "listening_ice_s4" in stems
    assert "listening_rope_s1" in stems
    assert "listening_rope_s2" in stems
    assert "listening_rope_s3" in stems
    assert "listening_rope_s4" in stems
    assert "listening_oyster_s1" in stems
    assert "listening_oyster_s2" in stems
    assert "listening_oyster_s3" in stems
    assert "listening_oyster_s4" in stems
    assert "listening_salt_s1" in stems
    assert "listening_salt_s2" in stems
    assert "listening_salt_s3" in stems
    assert "listening_salt_s4" in stems
    assert "listening_mill_s1" in stems
    assert "listening_mill_s2" in stems
    assert "listening_mill_s3" in stems
    assert "listening_mill_s4" in stems
    assert "listening_oast_s1" in stems
    assert "listening_oast_s2" in stems
    assert "listening_oast_s3" in stems
    assert "listening_oast_s4" in stems
    assert "listening_cider_s1" in stems
    assert "listening_cider_s2" in stems
    assert "listening_cider_s3" in stems
    assert "listening_cider_s4" in stems
    assert "listening_osier_s1" in stems
    assert "listening_osier_s2" in stems
    assert "listening_osier_s3" in stems
    assert "listening_osier_s4" in stems
    assert "listening_lime_s1" in stems
    assert "listening_lime_s2" in stems
    assert "listening_lime_s3" in stems
    assert "listening_lime_s4" in stems
    assert "listening_reed_s1" in stems
    assert "listening_reed_s2" in stems
    assert "listening_reed_s3" in stems
    assert "listening_reed_s4" in stems
    assert "listening_clamp_s1" in stems
    assert "listening_clamp_s2" in stems
    assert "listening_clamp_s3" in stems
    assert "listening_clamp_s4" in stems
    assert "listening_peat_s1" in stems
    assert "listening_peat_s2" in stems
    assert "listening_peat_s3" in stems
    assert "listening_peat_s4" in stems
    assert "listening_charcoal_s1" in stems
    assert "listening_charcoal_s2" in stems
    assert "listening_charcoal_s3" in stems
    assert "listening_charcoal_s4" in stems
    assert "listening_pilchard_s1" in stems
    assert "listening_pilchard_s2" in stems
    assert "listening_pilchard_s3" in stems
    assert "listening_pilchard_s4" in stems
    assert "listening_slate_s1" in stems
    assert "listening_slate_s2" in stems
    assert "listening_slate_s3" in stems
    assert "listening_slate_s4" in stems
    assert "listening_tin_s1" in stems
    assert "listening_tin_s2" in stems
    assert "listening_tin_s3" in stems
    assert "listening_tin_s4" in stems
    assert all(row["transcript"].strip() for row in rows)


def test_host_parse_splits_desk_and_museum() -> None:
    desk = {role for role, _text in parse_script(DESK_S1)}
    museum = {role for role, _text in parse_script(MUSEUM_S1)}
    assert {"Narrator", "Clerk", "Visitor"} <= desk
    assert {"Narrator", "Clerk", "Visitor"} <= museum
    assert script_fingerprint("hello", "en-GB") != script_fingerprint("hello", "en-AU")


def test_rendered_recordings_cover_the_catalog_when_present() -> None:
    dest = Path(__file__).resolve().parents[1] / "uploads" / "content" / "recordings"
    if not dest.exists():
        return
    missing = []
    short = []
    for row in all_listening_scripts():
        path = dest / f"{row['stem']}.wav"
        if not path.exists():
            missing.append(row["stem"])
            continue
        if wav_duration_seconds(path) < 3:
            short.append(row["stem"])
    assert missing == []
    assert short == []
    for stem, floor in (
        ("listening_dome_s3", 120),
        ("listening_dome_s4", 110),
        ("listening_stake_s3", 120),
        ("listening_stake_s4", 110),
        ("listening_loom_s1", 90),
        ("listening_loom_s2", 90),
        ("listening_loom_s3", 90),
        ("listening_loom_s4", 110),
        ("listening_grass_s1", 90),
        ("listening_grass_s2", 90),
        ("listening_grass_s3", 90),
        ("listening_grass_s4", 90),
        ("listening_loft_s3", 120),
        ("listening_hub_s3", 120),
        ("listening_mist_s3", 120),
        ("listening_bay_s3", 120),
        ("listening_fridge_s3", 120),
        ("listening_match_s3", 110),
        ("listening_brief_s3", 110),
        ("listening_pit_s1", 90),
        ("listening_mist_s1", 90),
        ("listening_bay_s1", 90),
        ("listening_fridge_s1", 90),
        ("listening_loft_s1", 90),
        ("listening_hub_s1", 90),
        ("listening_wash_s1", 90),
        ("listening_pit_s2", 90),
        ("listening_mist_s2", 90),
        ("listening_bay_s2", 90),
        ("listening_fridge_s2", 90),
        ("listening_loft_s2", 90),
        ("listening_hub_s2", 90),
        ("listening_dome_s2", 90),
        ("listening_kiln_s1", 90),
        ("listening_dome_s1", 90),
        ("listening_garden_s2", 90),
        ("listening_wharf_s2", 90),
        ("listening_nursery_s2", 90),
        ("listening_ferry_s2", 90),
        ("listening_code_s2", 90),
        ("listening_wash_s2", 90),
        ("listening_numbers_s1", 90),
        ("listening_kiln_s2", 90),
        ("listening_seminar_s3", 90),
        ("listening_choose_two_s3", 90),
        ("listening_club_s3", 90),
        ("listening_wash_s3", 90),
        ("listening_pass_s4", 90),
        ("listening_lock_s4", 90),
        ("listening_desk_s1", 90),
        ("listening_museum_s1", 90),
        ("listening_clinic_s1", 90),
        ("listening_clinic_s2", 90),
        ("listening_library_s1", 90),
        ("listening_library_s2", 90),
        ("listening_library_s3", 90),
        ("listening_sports_s1", 90),
        ("listening_kitchen_s1", 90),
        ("listening_housing_s1", 90),
        ("listening_housing_s2", 90),
        ("listening_housing_s3", 90),
        ("listening_clinic_s3", 90),
        ("listening_housing_s4", 90),
        ("listening_clinic_s4", 90),
        ("listening_library_s4", 90),
        ("listening_campus_s2", 90),
        ("listening_lecture_s4", 90),
        ("listening_tidal_s4", 90),
        ("listening_lighting_s4", 90),
        ("listening_pass_s4", 90),
        ("listening_lock_s4", 90),
        ("listening_stake_s1", 90),
        ("listening_stake_s2", 90),
        ("listening_wash_s4", 90),
        ("listening_fog_s1", 90),
        ("listening_fog_s2", 90),
        ("listening_fog_s3", 90),
        ("listening_fog_s4", 90),
        ("listening_ice_s1", 90),
        ("listening_ice_s2", 90),
        ("listening_ice_s3", 90),
        ("listening_ice_s4", 90),
        ("listening_rope_s1", 90),
        ("listening_rope_s2", 90),
        ("listening_rope_s3", 90),
        ("listening_rope_s4", 90),
        ("listening_oyster_s1", 90),
        ("listening_oyster_s2", 90),
        ("listening_oyster_s3", 90),
        ("listening_oyster_s4", 90),
        ("listening_salt_s1", 90),
        ("listening_salt_s2", 90),
        ("listening_salt_s3", 90),
        ("listening_salt_s4", 90),
        ("listening_mill_s1", 90),
        ("listening_mill_s2", 90),
        ("listening_mill_s3", 90),
        ("listening_mill_s4", 90),
        ("listening_oast_s1", 90),
        ("listening_oast_s2", 90),
        ("listening_oast_s3", 90),
        ("listening_oast_s4", 90),
        ("listening_cider_s1", 90),
        ("listening_cider_s2", 90),
        ("listening_cider_s3", 90),
        ("listening_cider_s4", 90),
        ("listening_osier_s1", 90),
        ("listening_osier_s2", 90),
        ("listening_osier_s3", 90),
        ("listening_osier_s4", 90),
        ("listening_lime_s1", 90),
        ("listening_lime_s2", 90),
        ("listening_lime_s3", 90),
        ("listening_lime_s4", 90),
        ("listening_reed_s1", 90),
        ("listening_reed_s2", 90),
        ("listening_reed_s3", 90),
        ("listening_reed_s4", 90),
        ("listening_clamp_s1", 90),
        ("listening_clamp_s2", 90),
        ("listening_clamp_s3", 90),
        ("listening_clamp_s4", 90),
        ("listening_peat_s1", 90),
        ("listening_peat_s2", 90),
        ("listening_peat_s3", 90),
        ("listening_peat_s4", 90),
        ("listening_charcoal_s1", 90),
        ("listening_charcoal_s2", 90),
        ("listening_charcoal_s3", 90),
        ("listening_charcoal_s4", 90),
        ("listening_pilchard_s1", 90),
        ("listening_pilchard_s2", 90),
        ("listening_pilchard_s3", 90),
        ("listening_pilchard_s4", 90),
        ("listening_slate_s1", 90),
        ("listening_slate_s2", 90),
        ("listening_slate_s3", 90),
        ("listening_slate_s4", 90),
        ("listening_tin_s1", 90),
        ("listening_tin_s2", 90),
        ("listening_tin_s3", 90),
        ("listening_tin_s4", 90),
    ):
        path = dest / f"{stem}.wav"
        if path.exists():
            assert wav_duration_seconds(path) >= floor, stem
