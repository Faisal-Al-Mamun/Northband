"""Original IELTS-style listening paper: clinic form + museum map + seminar + lecture."""

from __future__ import annotations

CLINIC_S1 = """
Narrator: You will hear a student booking a physiotherapy appointment. First you have some time to look at questions 1 to 10.

Receptionist: Northfield Health Centre, Priya speaking. If you rang for the website-form photograph queue, hang up. That form is not a referral.

Student: I need physiotherapy, not a website scan. My name is Maya Chen, C-H-E-N.

Receptionist: Chen. Date of birth? Weekend slots are already a climbing-wall photograph queue.

Student: The fourteenth of March, nineteen ninety-eight.

Receptionist: Fourteenth of March 1998. We have a cancellation on Wednesday at four fifteen with Dr Hale — that's H-A-L-E. Tuesday at three fifteen is already full. A Tuesday selfie does not issue a slot.

Student: Wednesday at four fifteen is fine. I finish a lab at four, so I can reach the desk before it fills.

Receptionist: What needs treating?

Student: My left shoulder. I hurt it at the climbing wall.

Receptionist: Shoulder. Do you have insurance? A cafe stamp is not a policy.

Student: Yes. The policy number is N X four four zero one nine.

Receptionist: NX44019. A mobile number?

Student: Zero seven seven zero zero, five five two, eight one three.

Receptionist: 07700 552813. Any allergies we should flag?

Student: Penicillin. And I have a referral letter from my GP, not from the website form.

Receptionist: I'll mark penicillin and GP letter. Please arrive ten minutes early and bring a photo ID. If you need to cancel, give twenty-four hours' notice or there is a twelve-pound fee. See you Wednesday, Maya, and bring the letter, not a website scan.
""".strip()

CLINIC_S2 = """
Narrator: You will hear a guide describing the layout of a city museum. Look at questions 11 to 20 and the plan.

Guide: Stay off the gift-shop selfie pole. I'm Owen, Harbour Museum walk. A river-map photograph is not a sitting. Keep the plan open. I will name the letters once.

You enter from the south, through the main doors. Immediately on your left, labelled A, is the cloakroom. Leave large bags there — they are not allowed in the galleries. A bag in the Roman gallery is how a guide goes missing. Just inside the entrance, at B, is the ticket desk. Collect your audio guide there, not at the cloakroom.

The east wing, on your right as you come in, is the Roman gallery, labelled C. It is a permanent display. A tourist cutting through C is not a member. The central courtyard, D, is the cafe. It stays open until five. Next to the cafe, E, is the gift shop.

Go up the stairs on the west side for the lecture theatre, F. Today's talk on tidal mills starts at two. Do not try to take drinks into F. A bottle on a seat is a cancelled talk.

Past the stairs, at the north end, G is the temporary exhibition — this month, river maps. The south door, H, leads to the gardens. That exit is for ticket-holders only after ten a.m.

Toilets are behind the gift shop, not marked on your plan. Photography is allowed everywhere except the temporary exhibition. The last entry is at four thirty. If you get separated, wait at the ticket desk, not in the cafe. The desk is the meeting point a night nurse can still find after two.
""".strip()

CLINIC_S3 = """
Narrator: You will hear two students and a tutor planning a field report. Look at questions 21 to 30.

Tutor: Lina, Josh, stop treating this as a wind souvenir. The report is on tidal energy, not wind. Keep the scope tight. A turbine selfie is not a method page.

Lina: Can we use last year's harbour survey? The 2024 counts look tempting from the barrage stair.

Tutor: Only the 2021 file. The 2024 counts are still embargoed. If you paste a 2024 cell I will mark the page wrong. Each of you presents for six minutes, then four minutes of questions. Visuals must be readable from the back row. If you run long I will stop you.

Josh: Where do we present? The lecture theatre still has a gift-shop poster on the door.

Tutor: Seminar room C, second floor of the engineering block, not the lecture theatre. Upload slides by Thursday 5 p.m. I will not accept a memory stick on the day. A stick in a pocket is not a submission.

Lina: Do we need a handout? I can print a company brochure overnight.

Tutor: One side of A4. Put the bibliography on the last slide. You need at least five peer-reviewed sources. A company brochure does not count.

Josh: Can we interview a technician at the barrage? I already have a phone in my bag.

Tutor: Yes, if they agree to be named. Store the recording on the encrypted drive. The follow-up essay is one thousand six hundred words, excluding tables. Use Python. The campus licence covers it. Excel is fine for cleaning, not for the final figures. See me Tuesday at ten if the 2021 file will not open. Do not invent a quote if a recording fails. Bring a note, not a souvenir photograph of a turbine.
""".strip()

CLINIC_S4 = """
Narrator: You will hear a lecture on tidal energy. Look at questions 31 to 40.

Lecturer: Stay off the vendor white paper. Tidal energy is predictable in a way that wind is not. The tide table for a given site can be forecast years ahead. That does not make every estuary a good site. You need a large tidal range and a channel that will not destroy a fishery or a mudflat used by birds. A souvenir photograph of a barrage is not a consent.

A review of forty-eight proposals found that only about one in five went on to construction. The usual blocker was environmental consent, not the turbines. Where schemes did go ahead, average capacity factors sat around thirty-five percent — higher than many onshore wind sites, lower than a well-placed offshore wind farm. Write those figures as a set: forty-eight proposals, about twenty percent reaching construction, and a thirty-five percent typical capacity factor. A brochure that shows only a spinning blade invites a selfie.

Critics point to cost. Barrages are civil-engineering projects first and power plants second. Lagoons, which hold water behind a wall rather than damming a whole estuary, are often easier to consent but still expensive per megawatt. The lecture's point is not that tidal is free. It is that predictability has a value on a grid that already has a lot of wind. A wall is still a wall even when the leaflet calls it a lagoon.

A predictable tide still arrives at night when demand is low. That is why the next sitting on this module is storage, not another vendor tour. Read chapter eight before that sitting. Leave the vendor white paper I mentioned in the seminar on the cafe table. A white paper is not a tide table, and a cafe stamp is not consent.
""".strip()

CLINIC_AUDIO = [
    {"order": 1, "section_label": "section1", "accent": "en-US", "stem": "listening_clinic_s1", "transcript": CLINIC_S1},
    {"order": 2, "section_label": "section2", "accent": "en-GB", "stem": "listening_clinic_s2", "transcript": CLINIC_S2},
    {"order": 3, "section_label": "section3", "accent": "en-AU", "stem": "listening_clinic_s3", "transcript": CLINIC_S3},
    {"order": 4, "section_label": "section4", "accent": "en-IE", "stem": "listening_clinic_s4", "transcript": CLINIC_S4},
]

CLINIC_FORM = {"id": "physio", "title": "Physiotherapy booking form"}
MUSEUM_MAP = {
    "id": "harbour-museum",
    "title": "Harbour Museum plan",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 56, "name": "Cloakroom"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Ticket desk"},
        {"id": "C", "label": "C", "x": 78, "y": 42, "name": "Roman gallery"},
        {"id": "D", "label": "D", "x": 50, "y": 38, "name": "Cafe"},
        {"id": "E", "label": "E", "x": 66, "y": 30, "name": "Gift shop"},
        {"id": "F", "label": "F", "x": 22, "y": 24, "name": "Lecture theatre"},
        {"id": "G", "label": "G", "x": 50, "y": 14, "name": "Temporary exhibition"},
        {"id": "H", "label": "H", "x": 50, "y": 66, "name": "Garden exit"},
    ],
}


def _form(stem: str, answer: str, variants: list[str], field: str, limit: int = 3, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "note_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": limit,
        "skill_tags": tags or ["note_completion", "section1"],
        "options": {"form": {**CLINIC_FORM, "field": field}},
    }


def _map(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "diagram_label",
        "stem": stem,
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["diagram_label", "section2", "map"],
        "options": {
            "map": MUSEUM_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in MUSEUM_MAP["places"]],
            "unique": True,
        },
    }


def _mcq(stem: str, choices: list[str], answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "mcq",
        "stem": stem,
        "options": {"choices": choices},
        "canonical": answer,
        "variants": [answer.lower()],
        "skill_tags": tags or ["mcq"],
    }


def _comp(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "skill_tags": tags or ["completion"],
    }


def _short(stem: str, answer: str, variants: list[str], limit: int, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "short_answer",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": limit,
        "skill_tags": tags or ["short_answer"],
    }


CLINIC_QUESTIONS = [
    {**_form("Surname", "Chen", ["chen"], "Surname", 1), "number": 1, "audio_order": 1},
    {**_form("Date of birth", "14 March 1998", ["14/3/1998", "14.3.1998", "March 14 1998", "14th March 1998"], "Date of birth", 4), "number": 2, "audio_order": 1},
    {**_form("Appointment day", "Wednesday", ["wed"], "Day", 1), "number": 3, "audio_order": 1},
    {**_form("Appointment time", "4:15", ["4.15", "16:15", "quarter past four"], "Time", 2), "number": 4, "audio_order": 1},
    {**_form("Practitioner", "Dr Hale", ["Hale", "doctor Hale", "Dr. Hale"], "Practitioner", 3), "number": 5, "audio_order": 1},
    {**_form("Area to treat", "shoulder", ["left shoulder"], "Treatment", 2), "number": 6, "audio_order": 1},
    {**_form("Insurance number", "NX44019", ["NX 44019", "nx44019"], "Insurance no.", 2), "number": 7, "audio_order": 1},
    {**_form("Mobile number", "07700552813", ["07700 552813", "07700 552 813"], "Mobile", 3), "number": 8, "audio_order": 1},
    {**_form("Allergy", "penicillin", ["Penicillin"], "Allergy", 1), "number": 9, "audio_order": 1},
    {**_form("Referral from", "GP letter", ["GP", "gp letter", "doctor letter"], "Referral", 2), "number": 10, "audio_order": 1},
    {**_map("Leave large bags here", "A"), "number": 11, "audio_order": 2},
    {**_map("Collect the audio guide here", "B"), "number": 12, "audio_order": 2},
    {**_map("Permanent Roman display", "C"), "number": 13, "audio_order": 2},
    {**_map("Place to have lunch", "D"), "number": 14, "audio_order": 2},
    {**_map("This month's river-map show", "G"), "number": 15, "audio_order": 2},
    {**_map("Garden exit for ticket-holders", "H"), "number": 16, "audio_order": 2},
    {**_comp("The cafe stays open until ______.", "5", ["five", "5 p.m.", "5pm"], ["completion", "section2"]), "number": 17, "audio_order": 2},
    {**_short("Start time of the talk on tidal mills", "2", ["2 p.m.", "2pm", "two"], 2, ["short_answer", "section2"]), "number": 18, "audio_order": 2},
    {**_mcq("Photography is not allowed in:", ["A The Roman gallery", "B The cafe", "C The temporary exhibition", "D The gardens"], "C", ["mcq", "section2"]), "number": 19, "audio_order": 2},
    {**_comp("Last entry is at ______.", "4:30", ["4.30", "half past four", "16:30"], ["completion", "section2"]), "number": 20, "audio_order": 2},
    {**_mcq("The report topic must stay on:", ["A Wind energy", "B Tidal energy", "C Solar farms", "D Harbour tourism"], "B", ["mcq", "section3"]), "number": 21, "audio_order": 3},
    {**_comp("Use only the ______ harbour survey file.", "2021", ["2021 file"], ["completion", "section3"]), "number": 22, "audio_order": 3},
    {**_short("Speaking time per student in minutes", "6", ["six"], 1, ["short_answer", "section3", "numbers"]), "number": 23, "audio_order": 3},
    {**_mcq("They will present in:", ["A The lecture theatre", "B Seminar room C", "C The cafe", "D The museum"], "B", ["mcq", "section3"]), "number": 24, "audio_order": 3},
    {**_comp("Upload slides by Thursday at ______.", "5 p.m.", ["5pm", "17:00", "5 pm"], ["completion", "section3"]), "number": 25, "audio_order": 3},
    {**_short("Handout maximum", "one side of A4", ["1 side of A4", "one side A4"], 5, ["short_answer", "section3"]), "number": 26, "audio_order": 3},
    {**_comp("Minimum peer-reviewed sources: ______", "5", ["five"], ["completion", "section3", "numbers"]), "number": 27, "audio_order": 3},
    {**_mcq("A barrage technician interview is allowed if the person:", ["A Stays anonymous", "B Agrees to be named", "C Sends a brochure", "D Speaks for six minutes"], "B", ["mcq", "section3"]), "number": 28, "audio_order": 3},
    {**_short("Follow-up essay word count (excluding tables)", "1600", ["1,600", "one thousand six hundred"], 1, ["short_answer", "section3", "numbers"]), "number": 29, "audio_order": 3},
    {**_mcq("Final charts should be made in:", ["A Excel", "B PowerPoint", "C Python", "D Word"], "C", ["mcq", "section3"]), "number": 30, "audio_order": 3},
    {**_mcq("The lecturer says tidal energy is especially:", ["A Free to build", "B Unpredictable", "C Predictable", "D Better than every wind farm"], "C", ["mcq", "section4"]), "number": 31, "audio_order": 4},
    {**_comp("The review looked at ______ proposals.", "48", ["forty-eight", "forty eight"], ["completion", "section4", "numbers"]), "number": 32, "audio_order": 4},
    {**_short("About what share reached construction? (e.g. 20%)", "20%", ["20 percent", "one in five", "20"], 3, ["short_answer", "section4", "numbers"]), "number": 33, "audio_order": 4},
    {**_comp("Typical capacity factor: about ______ percent.", "35", ["thirty-five"], ["completion", "section4", "numbers"]), "number": 34, "audio_order": 4},
    {**_mcq("The usual blocker for schemes was:", ["A Turbine design", "B Environmental consent", "C Night-time demand", "D Vendor white papers"], "B", ["mcq", "section4"]), "number": 35, "audio_order": 4},
    {**_comp("Lagoons hold water behind a ______.", "wall", ["a wall"], ["completion", "section4"]), "number": 36, "audio_order": 4},
    {**_mcq("Compared with onshore wind, the capacity factor mentioned is:", ["A Lower", "B Higher", "C The same", "D Unknown"], "B", ["mcq", "section4"]), "number": 37, "audio_order": 4},
    {**_comp("Next week's lecture is on ______.", "storage", ["energy storage"], ["completion", "section4"]), "number": 38, "audio_order": 4},
    {**_short("Which chapter should students read?", "chapter 8", ["chapter eight", "8"], 2, ["short_answer", "section4"]), "number": 39, "audio_order": 4},
    {**_mcq("Students should not use as the main reading:", ["A Chapter eight", "B The vendor white paper", "C Their own notes", "D The 2021 survey"], "B", ["mcq", "section4"]), "number": 40, "audio_order": 4},
]
