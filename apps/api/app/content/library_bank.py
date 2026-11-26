"""Original IELTS-style listening paper: library form + workshop map + seminar + lecture."""

from __future__ import annotations

LIBRARY_S1 = """
Narrator: You will hear a student joining a public library. First you have some time to look at questions 1 to 10.

Librarian: City Central Library, Noah speaking. If you rang for the gift-shop photograph queue, hang up. That queue is not a membership.

Student: I need a membership, not a cafe scan. My name is Omar Farid, F-A-R-I-D.

Librarian: Farid. Date of birth? Weekend cards are already a photograph queue.

Student: The third of July, two thousand and one.

Librarian: Third of July 2001. Address? A website scan after dusk is not a card.

Student: Flat 6, 18 Quay Street. That's Q-U-A-Y.

Librarian: Flat 6, 18 Quay Street. A mobile number?

Student: Zero seven seven zero zero, six one eight, two two nine.

Librarian: 07700 618229. Email?

Student: Omar, underscore, farid, at northband dot app.

Librarian: I'll send the PIN there. Do you want a standard card or a researcher card? The researcher card lets you reserve journals. A souvenir leaflet does not reserve a journal.

Student: Researcher, please. I have a student card from Northfield.

Librarian: I'll note student ID. There is a ten-pound deposit for the locker key. You get it back when you return the key. Book a laptop for at least twenty-four hours ahead. Under-sixteens need an adult signature; you don't.

Student: Can I use the silent floor tonight?

Librarian: Yes, after six you need the card. If you lose the card, call us the same day. A selfie at the desk is not a card. See you at the desk to collect it, Omar, and bring the student card, not a cafe leaflet.
""".strip()

LIBRARY_S2 = """
Narrator: You will hear a facilities manager describing a community workshop. Look at questions 11 to 20 and the plan.

Manager: Stay off the varnish selfie pole. I'm Helen, Riverside Workshop walk. A saw photograph is not a sitting. Keep the plan open. I will name the letters once.

You come in from the north, through the yard gate. Immediately on your right, labelled A, is the tool store. Do not take a saw from there without signing the sheet. A unsigned saw is how a blade goes missing. Opposite, at B, is the induction desk. Everyone starts there, even if you have used a makerspace before.

The long hall in the centre, C, is the wood shop. Dust masks are on the wall by the door. The east room, D, is the metal shop. It is closed on Mondays for extractor checks. A tourist cutting through D is not a member. South of the wood shop, E, is the finishing bay — varnish and paint only.

The west lean-to, F, is bike repair. Helmets are free to borrow. Next to it, G, is the classroom. Tonight's talk on safe routing starts at seven. The south fire door, H, leads to the towpath. That door is exit only after 6 p.m.

Toilets are behind the induction desk, not on your plan. No food in C or D. A bottle on a saw bench is a cancelled talk. If the fire alarm sounds, wait on the towpath, not in the yard. The towpath is the meeting point a night nurse can still find after seven.
""".strip()

LIBRARY_S3 = """
Narrator: You will hear two students and a librarian planning a dissertation search. Look at questions 21 to 30.

Librarian: Asha, Ben, stop treating this as a souvenir timetable. Keep the question on night-bus use, not on every form of transport. A festival leaflet about every tram is not a method page.

Asha: Can we use last year's council counts? The 2025 file looks tempting from the silent floor.

Librarian: Only the 2022 release. The 2025 file is still in draft. If you paste a 2025 cell I will mark the page wrong. Each of you presents for seven minutes, then three minutes of questions. If you run long I will stop you, and the last slide will not be marked.

Ben: Where do we present? The lecture theatre still has a gift-shop poster on the door.

Librarian: Meeting room 2, first floor, not the lecture theatre. Upload the slide deck by Wednesday noon. I will not open a late email. A stick in a pocket is not a submission.

Asha: Do we need a printed bibliography? I can print a blog overnight.

Librarian: No. Put it on the last slide. You need at least six peer-reviewed sources. A blog post can illustrate a point but does not count.

Ben: Can we interview a driver? I already have a phone in my bag.

Librarian: Yes, if they sign the consent form. Store the audio on the encrypted drive, not on a phone. The write-up is one thousand eight hundred words, excluding the appendix. Start with Scopus. Web of Science is the backup. See me Thursday at nine if the 2022 tables will not download. Do not invent a quote if a recording fails. Bring a note, not a souvenir photograph of the bus.
""".strip()

LIBRARY_S4 = """
Narrator: You will hear a lecture on digital lending in public libraries. Look at questions 31 to 40.

Lecturer: Stay off the vendor one-pager. Digital lending looks simple: a card, an app, a book that vanishes after three weeks. The constraint is the licence, not the file. A publisher often sells a library one concurrent use, so a popular title still has a queue. A selfie of an empty shelf is not a checkout.

A survey of sixty urban systems found that about thirty percent of adult loans were e-books or audiobooks, up from twelve percent a decade earlier. The rise was steepest among readers aged thirty-five to fifty-four, not among teenagers. Teenagers still borrowed more print graphic novels than any digital format. Write those figures as a set: sixty systems, about thirty percent digital loans, and a twelve percent share a decade earlier. A brochure that shows only an app invites a selfie.

Waiting times matter. When the median hold exceeded twenty-one days, a third of patrons cancelled and bought the title instead. That is a leak the library cannot see if it only counts checkouts. The lecture's claim is narrower than “print is dying”. It is that a licence designed for one reader at a time will keep producing queues even when the file costs nothing to copy. A twenty-one-day hold is the point where many patrons leave.

A digital copy often cannot be shared across a county line. That is why the next sitting on this module is inter-library loans, not another vendor tour. Read chapter four before that sitting. Leave the vendor one-pager on the course page unopened. A one-pager is not a licence, and a cafe stamp is not a hold.
""".strip()

LIBRARY_AUDIO = [
    {"order": 1, "section_label": "section1", "accent": "en-GB", "stem": "listening_library_s1", "transcript": LIBRARY_S1},
    {"order": 2, "section_label": "section2", "accent": "en-AU", "stem": "listening_library_s2", "transcript": LIBRARY_S2},
    {"order": 3, "section_label": "section3", "accent": "en-US", "stem": "listening_library_s3", "transcript": LIBRARY_S3},
    {"order": 4, "section_label": "section4", "accent": "en-IE", "stem": "listening_library_s4", "transcript": LIBRARY_S4},
]

LIBRARY_FORM = {"id": "library-join", "title": "Library membership form"}
WORKSHOP_MAP = {
    "id": "riverside-workshop",
    "title": "Riverside Workshop plan",
    "places": [
        {"id": "A", "label": "A", "x": 78, "y": 18, "name": "Tool store"},
        {"id": "B", "label": "B", "x": 22, "y": 18, "name": "Induction desk"},
        {"id": "C", "label": "C", "x": 50, "y": 36, "name": "Wood shop"},
        {"id": "D", "label": "D", "x": 80, "y": 40, "name": "Metal shop"},
        {"id": "E", "label": "E", "x": 50, "y": 54, "name": "Finishing bay"},
        {"id": "F", "label": "F", "x": 18, "y": 48, "name": "Bike repair"},
        {"id": "G", "label": "G", "x": 18, "y": 64, "name": "Classroom"},
        {"id": "H", "label": "H", "x": 50, "y": 70, "name": "Towpath exit"},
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
        "options": {"form": {**LIBRARY_FORM, "field": field}},
    }


def _map(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "diagram_label",
        "stem": stem,
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["diagram_label", "section2", "map"],
        "options": {
            "map": WORKSHOP_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in WORKSHOP_MAP["places"]],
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


LIBRARY_QUESTIONS = [
    {**_form("Surname", "Farid", ["farid"], "Surname", 1), "number": 1, "audio_order": 1},
    {**_form("Date of birth", "3 July 2001", ["3/7/2001", "3.7.2001", "July 3 2001", "3rd July 2001"], "Date of birth", 4), "number": 2, "audio_order": 1},
    {**_form("Address", "Flat 6, 18 Quay Street", ["18 Quay Street", "flat 6 18 quay street"], "Address", 6), "number": 3, "audio_order": 1},
    {**_form("Mobile number", "07700618229", ["07700 618229", "07700 618 229"], "Mobile", 3), "number": 4, "audio_order": 1},
    {**_form("Email", "omar_farid@northband.app", ["omar_farid at northband.app"], "Email", 3), "number": 5, "audio_order": 1},
    {**_form("Card type", "researcher", ["researcher card"], "Card type", 2), "number": 6, "audio_order": 1},
    {**_form("Proof shown", "student card", ["student ID", "northfield student card"], "Proof", 3), "number": 7, "audio_order": 1},
    {**_form("Locker deposit", "£10", ["10 pounds", "10", "ten pounds"], "Deposit", 2), "number": 8, "audio_order": 1},
    {**_form("Laptop booking notice", "24 hours", ["twenty-four hours", "24 hrs"], "Laptop booking", 2), "number": 9, "audio_order": 1},
    {**_form("After 6 p.m. you need a", "card", ["the card", "membership card"], "Evening entry", 2), "number": 10, "audio_order": 1},
    {**_map("Sign the sheet before taking a saw", "A"), "number": 11, "audio_order": 2},
    {**_map("Everyone starts here, even regulars", "B"), "number": 12, "audio_order": 2},
    {**_map("Dust masks are on the wall here", "C"), "number": 13, "audio_order": 2},
    {**_map("Closed on Mondays for extractor checks", "D"), "number": 14, "audio_order": 2},
    {**_map("Varnish and paint only", "E"), "number": 15, "audio_order": 2},
    {**_map("Free helmets to borrow", "F"), "number": 16, "audio_order": 2},
    {**_comp("Tonight's talk on safe routing starts at ______.", "7", ["7 p.m.", "7pm", "seven"], ["completion", "section2"]), "number": 17, "audio_order": 2},
    {**_short("Where is the south fire door exit?", "H", ["towpath", "towpath exit"], 2, ["short_answer", "section2"]), "number": 18, "audio_order": 2},
    {**_mcq("Food is not allowed in:", ["A The classroom", "B The wood shop and metal shop", "C Bike repair", "D The yard"], "B", ["mcq", "section2"]), "number": 19, "audio_order": 2},
    {**_comp("If the alarm sounds, wait on the ______.", "towpath", ["the towpath"], ["completion", "section2"]), "number": 20, "audio_order": 2},
    {**_mcq("The search topic must stay on:", ["A All transport", "B Night-bus use", "C Rail strikes", "D Bike lanes"], "B", ["mcq", "section3"]), "number": 21, "audio_order": 3},
    {**_comp("Use only the ______ council counts.", "2022", ["2022 release"], ["completion", "section3"]), "number": 22, "audio_order": 3},
    {**_short("Speaking time per student in minutes", "7", ["seven"], 1, ["short_answer", "section3", "numbers"]), "number": 23, "audio_order": 3},
    {**_mcq("They will present in:", ["A The lecture theatre", "B Meeting room 2", "C The silent floor", "D The yard"], "B", ["mcq", "section3"]), "number": 24, "audio_order": 3},
    {**_comp("Upload slides by Wednesday at ______.", "noon", ["12", "12 p.m.", "12pm", "midday"], ["completion", "section3"]), "number": 25, "audio_order": 3},
    {**_short("Minimum peer-reviewed sources", "6", ["six"], 1, ["short_answer", "section3", "numbers"]), "number": 26, "audio_order": 3},
    {**_mcq("A driver interview is allowed if the person:", ["A Stays off the record", "B Signs the consent form", "C Emails a blog post", "D Speaks for seven minutes"], "B", ["mcq", "section3"]), "number": 27, "audio_order": 3},
    {**_comp("Store the interview audio on the ______ drive.", "encrypted", ["encrypted drive"], ["completion", "section3"]), "number": 28, "audio_order": 3},
    {**_short("Write-up word count (excluding appendix)", "1800", ["1,800", "one thousand eight hundred"], 1, ["short_answer", "section3", "numbers"]), "number": 29, "audio_order": 3},
    {**_mcq("The first database to search is:", ["A Web of Science", "B Google", "C Scopus", "D A blog"], "C", ["mcq", "section3"]), "number": 30, "audio_order": 3},
    {**_mcq("The lecturer says the main constraint on digital lending is the:", ["A File size", "B Licence", "C App design", "D Teenagers"], "B", ["mcq", "section4"]), "number": 31, "audio_order": 4},
    {**_comp("The survey covered ______ urban systems.", "60", ["sixty"], ["completion", "section4", "numbers"]), "number": 32, "audio_order": 4},
    {**_short("About what share of adult loans were digital?", "30%", ["30 percent", "thirty percent", "30"], 3, ["short_answer", "section4", "numbers"]), "number": 33, "audio_order": 4},
    {**_comp("A decade earlier that share was about ______ percent.", "12", ["twelve"], ["completion", "section4", "numbers"]), "number": 34, "audio_order": 4},
    {**_mcq("The steepest rise in digital loans was among:", ["A Teenagers", "B Readers aged 35–54", "C Children", "D Retired readers only"], "B", ["mcq", "section4"]), "number": 35, "audio_order": 4},
    {**_comp("Teenagers still borrowed more print ______ than any digital format.", "graphic novels", ["graphic novel"], ["completion", "section4"]), "number": 36, "audio_order": 4},
    {**_short("Hold length after which many patrons cancelled (days)", "21", ["21 days", "twenty-one"], 2, ["short_answer", "section4", "numbers"]), "number": 37, "audio_order": 4},
    {**_mcq("When holds exceeded that wait, about a third of patrons:", ["A Renewed print", "B Cancelled and bought the title", "C Used inter-library loan", "D Read the vendor one-pager"], "B", ["mcq", "section4"]), "number": 38, "audio_order": 4},
    {**_comp("Next week's lecture is on ______.", "inter-library loans", ["interlibrary loans", "inter-library loan"], ["completion", "section4"]), "number": 39, "audio_order": 4},
    {**_short("Which chapter should students read?", "chapter 4", ["chapter four", "4"], 2, ["short_answer", "section4"]), "number": 40, "audio_order": 4},
]
