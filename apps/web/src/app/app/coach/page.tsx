"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { EvaluationSummary, StudyPlanItem } from "@/lib/types";
import { Button } from "@/components/ui/Button";
import { PageHeader, PageSkeleton } from "@/components/ui/PageHeader";
import { drillHref } from "@/lib/labels";

const LESSONS = [
  {
    id: "listening-form-map",
    skill: "Listening",
    title: "Forms, notes and maps",
    body: "Section 1 is usually a form: names, numbers, dates, and spelling. Write exactly what you hear. Section 2 often labels a plan — read the question, then click the letter on the map. You hear each section once in exam mode.",
    href: "/app/listening?qtype=diagram_label",
  },
  {
    id: "reading-ng",
    skill: "Reading",
    title: "True / False / Not Given vs Yes / No / Not Given",
    body: "TFNG tests information. YNNG tests the writer’s claims. Not Given means the passage does not decide the statement — do not use outside knowledge. Matching headings: each heading is used once.",
    href: "/app/reading?qtype=tfng",
  },
  {
    id: "reading-ynng",
    skill: "Reading",
    title: "Yes / No / Not Given",
    body: "YNNG is the writer’s view, not a fact hunt. Yes means the passage states that claim. No means the writer says the opposite. Not Given means the writer never decides — a related fact in the same paragraph is not enough.",
    href: "/app/reading?qtype=ynng",
  },
  {
    id: "reading-summary",
    skill: "Reading",
    title: "Summary completion",
    body: "A summary follows passage order and the word limit on the question paper. Copy the word you see, not a synonym you prefer. If the gap is a noun, do not add an article the key does not have.",
    href: "/app/reading?qtype=summary_completion",
  },
  {
    id: "reading-short",
    skill: "Reading",
    title: "Short-answer questions",
    body: "The paper sets a word limit. A three-word answer to a two-word question is wrong even if the facts are right. Copy the word from the passage. A unit (minutes, metres) is part of the answer only when the question does not already give it.",
    href: "/app/reading?qtype=short_answer",
  },
  {
    id: "reading-table",
    skill: "Reading",
    title: "Reading tables",
    body: "A table follows passage order. Write the number or the exact word. If the question already names the unit — minutes, metres — do not repeat it. A related figure in the next row is a trap.",
    href: "/app/reading?qtype=table_completion",
  },
  {
    id: "reading-notes",
    skill: "Reading",
    title: "Note completion",
    body: "Notes follow the passage, usually down the page. Copy the word you see. If the heading already has the unit, do not repeat it. A name in passing is not the blank.",
    href: "/app/reading?qtype=note_completion",
  },
  {
    id: "reading-flow",
    skill: "Reading",
    title: "Flow-charts and processes",
    body: "A flow-chart follows the passage order. Read the whole chain first, then fill each blank with words from the text. Do not invent a stage that is only implied.",
    href: "/app/reading?qtype=flowchart_completion",
  },
  {
    id: "reading-headings",
    skill: "Reading",
    title: "Matching headings",
    body: "Each heading is used once. Read the whole paragraph, not the first line. A name in the first sentence is often a distractor. Cross off used headings so two paragraphs cannot steal the same Roman numeral.",
    href: "/app/reading?qtype=matching_headings",
  },
  {
    id: "reading-endings",
    skill: "Reading",
    title: "Matching sentence endings",
    body: "The stem is already half a sentence. The ending must be true in the passage and grammatically complete. You may use each ending only once. A word that appears in two endings is not the test — the whole claim is.",
    href: "/app/reading?qtype=matching_sentence_endings",
  },
  {
    id: "writing-t1",
    skill: "Writing",
    title: "Task 1 overview, maps and processes",
    body: "Academic Task 1 needs a clear overview (the main change or contrast) and no personal opinion. Maps compare before/after locations. Processes are linear: do not skip a stage. GT letters need purpose, tone, and every bullet.",
    href: "/app/writing",
  },
  {
    id: "writing-t2",
    skill: "Writing",
    title: "Task 2: position, then proof",
    body: "Answer the question in the first paragraph. Each body paragraph needs one reason and one example. Do not sit on the fence in an opinion essay. Leave two minutes to check articles and verb endings. A model answer is on the results page after you submit.",
    href: "/app/writing",
  },
  {
    id: "speaking-parts",
    skill: "Speaking",
    title: "Parts 1–3 timing",
    body: "Part 1 is three familiar topics, short extended answers. Part 2 is one minute of notes, then 1–2 minutes covering every cue. Part 3 is abstract: justify, compare, and speculate. Pronunciation uses WAV pitch, voicing and energy plus a grapheme-to-phoneme proxy — not a trained phoneme ASR.",
    href: "/app/speaking",
  },
  {
    id: "listening-s3-s4",
    skill: "Listening",
    title: "Section 3 and 4: speakers and lectures",
    body: "Section 3 is two or three speakers on a course task. Answers often turn on who decides, a deadline, or a software name. Section 4 is a lecture: write the number or the exact term. A first mention is often corrected — wait for the final figure.",
    href: "/app/listening?qtype=mcq",
  },
  {
    id: "reading-classify",
    skill: "Reading",
    title: "Classification (A / B / both)",
    body: "Classification is matching features with a short list — often a researcher, a city, or both. An option can be reused. Read the whole statement; a name in passing is not enough if the claim belongs to both groups.",
    href: "/app/reading?qtype=matching_features",
  },
  {
    id: "reading-names",
    skill: "Reading",
    title: "Matching names (who claims what)",
    body: "Academic papers often match a researcher to a claim. An option can be reused. Read the whole statement; a name in passing is not enough if the claim belongs to both people.",
    href: "/app/reading?qtype=matching_features",
  },
  {
    id: "reading-features",
    skill: "Reading",
    title: "Matching features and information",
    body: "Matching features can reuse an option. Matching information asks which paragraph contains an idea, not a heading. Scan for paraphrase, then check the whole paragraph so a name in passing does not steal the mark.",
    href: "/app/reading?qtype=matching_features",
  },
  {
    id: "reading-information",
    skill: "Reading",
    title: "Which paragraph contains…",
    body: "Matching information can reuse a paragraph. The question is where an idea sits, not a heading. A name in passing is not enough — the whole paragraph must carry the claim. Start at paragraph A only if the first mention is also the idea.",
    href: "/app/reading?qtype=matching_information",
  },
  {
    id: "reading-gt-notices",
    skill: "Reading",
    title: "GT Section 1: notices and ads",
    body: "General Training Section 1 is two or three short notices. Match the statement to the notice first, then hunt the number, form code, or closed day. If a notice does not mention the fact, it is False or Not Given — do not borrow a rule from another leaflet.",
    href: "/app/reading?qtype=matching_features",
  },
  {
    id: "reading-diagram",
    skill: "Reading",
    title: "Reading diagrams (object labels)",
    body: "Academic papers sometimes ask you to label a machine or cross-section with words from the passage — not map letters. Write NO MORE THAN TWO WORDS. The diagram is a drawing of the text, not extra facts. A flower photograph in a leaflet is not the kerb inlet.",
    href: "/app/reading?qtype=diagram_label",
  },
  {
    id: "reading-choose-two",
    skill: "Reading",
    title: "Choose TWO letters (Reading)",
    body: "Academic papers often ask which TWO statements are true. Either order is marked. One correct letter is one mark. A third click will not stick — deselect one first. A name in passing is not a claim the writer made.",
    href: "/app/reading?qtype=mcq_multi",
  },
  {
    id: "listening-choose-two",
    skill: "Listening",
    title: "Choose TWO letters",
    body: "Some questions ask for two letters from one list. Either order is marked. A third click will not stick — deselect one first. One correct letter is one mark; both are needed for the full pair.",
    href: "/app/listening?qtype=mcq_multi",
  },
  {
    id: "listening-object-diagram",
    skill: "Listening",
    title: "Section 4 object diagrams",
    body: "A lecture may ask you to label a machine or cross-section with words from the recording — not map letters. Write NO MORE THAN TWO WORDS. A first name is often a trap: wait for “do not write steel wall”.",
    href: "/app/listening?qtype=diagram_label",
  },
  {
    id: "listening-table",
    skill: "Listening",
    title: "Section 2 tables",
    body: "A table follows the talk order, usually left to right then down. Write the number or the exact word. If a speaker corrects a price or a pier, the second figure is the key.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-flow",
    skill: "Listening",
    title: "Section 4 flow-charts",
    body: "A lecture flow-chart is linear. Read the whole chain first. If a speaker says a form is returned, not refused, write the verb you hear. The brochure step is often the one they tell you to ignore.",
    href: "/app/listening?qtype=flowchart_completion",
  },
  {
    id: "listening-locker-flow",
    skill: "Listening",
    title: "Section 4: night-locker flow-chart",
    body: "A lecture flow-chart is linear. Read the whole chain first. Form NL-5 is not a souvenir padlock. If the speaker says the form is returned, not refused, write the verb you hear. Window 7 issues the code.",
    href: "/app/listening?qtype=flowchart_completion",
  },
  {
    id: "listening-summary",
    skill: "Listening",
    title: "Section 4 summary completion",
    body: "A lecture summary follows the talk order. Write NO MORE THAN TWO WORDS. A first name is often a trap: wait for “do not write flower bed”. Copy the last label you hear, not a synonym from the leaflet.",
    href: "/app/listening?qtype=summary_completion",
  },
  {
    id: "listening-sentence",
    skill: "Listening",
    title: "Sentence completion",
    body: "Read the whole sentence before the recording. The blank is often a number, a term, or a correction. Write the last figure you hear. If the speaker says ‘not the brochure’, the brochure word is a trap.",
    href: "/app/listening?qtype=completion",
  },
  {
    id: "listening-kiosk-exam",
    skill: "Listening",
    title: "Full paper: mist form, unique map, briefing, sentence lecture",
    body: "A later Computer-delivered paper mixes a Section 1 mist-kiosk volunteer form, a Section 2 Civic Square map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 sentence-completion lecture. Preview the form, then write the last two-word label — ‘fountain’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "listening-harbour-exam",
    skill: "Listening",
    title: "Full paper: form, table, choose TWO, flow-chart",
    body: "A Computer-delivered paper mixes Section 1 spelling on a form, a Section 2 table, a Section 3 choose-TWO pair, and a Section 4 flow-chart. Preview the blanks, then write the second figure when a speaker corrects a price or a pier.",
    href: "/app/listening",
  },
  {
    id: "listening-match-speakers",
    skill: "Listening",
    title: "Section 3: who does what",
    body: "Matching features can reuse a speaker. Listen for the last assignment — students often offer to swap, and the tutor says no. Names first, then the task.",
    href: "/app/listening?qtype=matching_features",
  },
  {
    id: "listening-pier-exam",
    skill: "Listening",
    title: "Full paper: gallery form, unique map, who-does-what, lecture",
    body: "A later Computer-delivered paper mixes a Section 1 gallery form, a Section 2 map that uses each letter once, a Section 3 who-does-what match, and a Section 4 lecture on a storm-surge gate. Preview the plan, then wait for the last assignment — students often offer to swap.",
    href: "/app/listening",
  },
  {
    id: "listening-basin-exam",
    skill: "Listening",
    title: "Full paper: volunteer form, unique map, briefing, lecture summary",
    body: "A later Computer-delivered paper mixes a Section 1 rain-garden volunteer form, a Section 2 East Kerb map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 lecture summary. Preview the form, then write the last two-word label — ‘flower bed’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "listening-dock-exam",
    skill: "Listening",
    title: "Full paper: form, unique map, briefing, object diagram",
    body: "A later Computer-delivered paper mixes a Section 1 desk form, a Section 2 garden map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 object diagram of a storm-surge gate. Preview the cross-section, then write the last two-word label — ‘steel wall’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "listening-lane-exam",
    skill: "Listening",
    title: "Full paper: kitchen form, unique map, briefing, lecture",
    body: "A later Computer-delivered paper mixes a Section 1 kitchen sitting form, a Section 2 nursery map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 lecture on last-mile lighting. Preview the form, then wait for the last assignment — the tutor often refuses a swap.",
    href: "/app/listening",
  },
  {
    id: "listening-porch-exam",
    skill: "Listening",
    title: "Full paper: fridge notes, unique map, briefing, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 notes (not a form), a Section 2 East Porch map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 lecture summary. Write chill tray — ‘harvest box’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-fridge-exam",
    skill: "Reading",
    title: "Full paper: community fridges, empty shelves, seven-day contracts",
    body: "A later Academic paper asks whether an empty porch is weather or a missing form. Write FS-3 and Hatch 2, not ‘harvest box’. The General Training companion uses a Friday sitting notice, a jammed-latch notice, and a handbook that keeps the sofa rule off the porch.",
    href: "/app/reading",
  },
  {
    id: "listening-fridge-notes",
    skill: "Listening",
    title: "Section 1: notes, not a form",
    body: "Some Section 1 papers are notes, not a boxed form. Copy the last label. Fridge CF-8 is East Porch — the tourist rack is a trap. Form FS-3, Hatch 2, extension 552. Do not write ‘padlock’ for the latch.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-loft-notes",
    skill: "Listening",
    title: "Section 1: repair-café notes",
    body: "Another notes paper, not a boxed form. Copy the last label. Tool TL-6 is West Loft — the souvenir kit box is a trap. Form RC-9, Hatch 3, extension 663. Do not write ‘padlock’ for the vice.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-loft-exam",
    skill: "Listening",
    title: "Full paper: repair-café notes, unique map, briefing, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 notes (not a form), a Section 2 West Loft map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 lecture summary. Write peg rail — ‘souvenir kit’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-loft-exam",
    skill: "Reading",
    title: "Full paper: repair cafés, overdue tools, nine-day contracts",
    body: "A later Academic paper asks whether a closed loft is weather or a missing form. Write RC-9 and Hatch 3, not ‘souvenir kit’. The General Training companion uses a Friday sitting notice, a jammed-vice notice, and a handbook that keeps the sofa rule off the loft.",
    href: "/app/reading",
  },
  {
    id: "listening-hub-notes",
    skill: "Listening",
    title: "Section 1: cargo-hub notes",
    body: "Another notes paper, not a boxed form. Copy the last label. Bike CB-4 is North Yard — the souvenir rack is a trap. Form HB-2, Hatch 5, extension 774. Do not write ‘padlock’ for the hitch.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-hub-exam",
    skill: "Listening",
    title: "Full paper: cargo-hub notes, unique map, briefing, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 notes (not a form), a Section 2 North Yard map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 lecture summary. Write dock rail — ‘souvenir rack’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-hub-exam",
    skill: "Reading",
    title: "Full paper: cargo-bike hubs, overdue crates, eleven-day contracts",
    body: "A later Academic paper asks whether a closed yard is weather or a missing form. Write HB-2 and Hatch 5, not ‘souvenir rack’. The General Training companion uses a Wednesday sitting notice, a jammed-hitch notice, and a handbook that keeps the sofa rule off the yard.",
    href: "/app/reading",
  },
  {
    id: "listening-wash-form",
    skill: "Listening",
    title: "Section 1: wash-house booking form",
    body: "A boxed form is not a notes sheet. Copy the last label. House WH-7 is South Stack — the souvenir rack is a trap. Form WL-4, Window 5, extension 881. Do not write ‘padlock’ for the dryer.",
    href: "/app/listening?qtype=form_completion",
  },
  {
    id: "listening-wash-table",
    skill: "Listening",
    title: "Section 2: wash-house issue table",
    body: "A Section 2 table follows the talk order. South Stack opens at 5:45 and stays closed on Tuesday. Night Depot’s last card is Window 5, not Window 2. Maps sit on the yellow board.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-wash-match",
    skill: "Listening",
    title: "Section 3: unique wash-house matching",
    body: "You may use each letter only once. A is the coin hopper, E is Window 5, G is the notice board. Souvenir rack is a trap for the hopper.",
    href: "/app/listening?qtype=matching_features",
  },
  {
    id: "listening-wash-flow",
    skill: "Listening",
    title: "Section 4: wash-house cycle flow-chart",
    body: "Write the stages in order: sort clothes, check pockets, load the drum, add soap powder, start the cycle. The useful inspection is eight days. Read chapter four.",
    href: "/app/listening?qtype=flowchart_completion",
  },
  {
    id: "listening-wash-exam",
    skill: "Listening",
    title: "Full paper: wash-house form, issue table, unique matching, flow-chart",
    body: "A later Computer-delivered paper mixes a Section 1 boxed form, a Section 2 issue table, Section 3 matching that uses each letter once, and a Section 4 cycle flow-chart. Write coin hopper — ‘souvenir rack’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-wash-exam",
    skill: "Reading",
    title: "Full paper: wash-houses, jammed dryers, eight-day contracts",
    body: "A later Academic paper opens with matching headings on six labelled paragraphs — each heading is used once — then matching information that may reuse a letter, then sentence endings used once. Write WL-4 and Window 5, not ‘souvenir rack’. The General Training companion uses a Monday sitting notice, a jammed-dryer notice, and a handbook that keeps the sofa rule off the stack.",
    href: "/app/reading",
  },
  {
    id: "listening-kiln-notes",
    skill: "Listening",
    title: "Section 1: night-kiln notes",
    body: "A notes sheet is not a boxed form. Copy the last label. Kiln NK-3 is West Kiln — the gift-shop mug is a trap. Form KF-6, Hatch 8, extension 990. Do not write ‘padlock’ for the glaze.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-kiln-table",
    skill: "Listening",
    title: "Section 2: choose TWO, then a firing table",
    body: "Leave food and bikes at Gate 9. Night-shift potters and a named officer may book after 21:00. West Kiln opens at 9:20 and stays closed on Wednesday. Last card is Hatch 8.",
    href: "/app/listening?qtype=mcq_multi",
  },
  {
    id: "listening-kiln-sentence",
    skill: "Listening",
    title: "Section 3: night-kiln sentence completion",
    body: "Finish each sentence with words from the briefing. Write KF-6, Friday 9:20, Hatch 8, extension 990. Gift-shop mug is a trap.",
    href: "/app/listening?qtype=completion",
  },
  {
    id: "listening-kiln-exam",
    skill: "Listening",
    title: "Full paper: night-kiln notes, choose TWO & table, sentences, lecture MCQ",
    body: "A later Computer-delivered paper mixes Section 1 notes, a Section 2 choose-TWO plus firing table, Section 3 sentence completion, and a Section 4 lecture of ten multiple-choice questions. Write glaze rail — ‘gift-shop mug’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-kiln-exam",
    skill: "Reading",
    title: "Full paper: night kilns, jammed glaze, nine-day contracts",
    body: "A later Academic paper opens with matching headings, then matching information, then sentence endings. Write KF-6 and Hatch 8, not ‘gift-shop mug’. The General Training companion uses a Friday sitting notice, a jammed-glaze notice, and a handbook that keeps the sofa rule off the studio.",
    href: "/app/reading",
  },
  {
    id: "listening-dome-form",
    skill: "Listening",
    title: "Section 1: night-observatory form",
    body: "A boxed form is not a notes sheet. Copy the last label. Telescope TO-5 is East Dome — the postcard star chart is a trap. Form OD-1, Hatch 6, extension 883.",
    href: "/app/listening?qtype=form_completion",
  },
  {
    id: "listening-dome-exam",
    skill: "Listening",
    title: "Full paper: observatory form, unique map, who-does-what, lecture summary",
    body: "A later Computer-delivered paper mixes a Section 1 boxed form, a Section 2 East Dome map that uses each letter once, a Section 3 briefing with choose TWO, and a Section 4 lecture summary. Write eyepiece rail — ‘postcard star chart’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-dome-exam",
    skill: "Reading",
    title: "Full paper: night observatories, jammed lenses, fourteen-day contracts",
    body: "A later Academic paper opens with matching headings, then matching information, then sentence endings. Write OD-1 and Hatch 6, not ‘postcard star chart’. Academic Task 1 is a pie of viewing share — night-shift 42%, not another overdue-items table.",
    href: "/app/reading",
  },
  {
    id: "listening-stake-short",
    skill: "Listening",
    title: "Section 1: glacier-camp short answers",
    body: "A later Section 1 is short answers, not a boxed form. Copy the last name or number. Stake 14C is East Tongue — the souvenir flag is a trap. Form IC-2, Hut 3, extension 406.",
    href: "/app/listening?qtype=short_answer",
  },
  {
    id: "listening-stake-exam",
    skill: "Listening",
    title: "Full paper: glacier short answers, object diagram, classification, lecture sentences",
    body: "A later Computer-delivered paper mixes Section 1 short answers, a Section 2 ablation-stake object diagram, a Section 3 classification that may reuse letters, and Section 4 sentence completion. Write snow collar — ‘souvenir flag’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-stake-exam",
    skill: "Reading",
    title: "Full paper: ablation stakes, jammed disks, twenty-one-day contracts",
    body: "A later Academic paper opens with matching headings, then matching information, then sentence endings. Write IC-2 and Hut 3, not ‘souvenir flag’. Academic Task 1 is a melt table — North 31 cm in July, not another viewing-share pie.",
    href: "/app/reading",
  },
  {
    id: "listening-loom-table",
    skill: "Listening",
    title: "Section 1: hand-loom issue table",
    body: "A later Section 1 is a table, not a boxed form. Copy the last time. Loom 3B opens at 7:05 and stays closed on Friday. Desk L is the last cloth-dock window — Desk C is a trap.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-loom-exam",
    skill: "Listening",
    title: "Full paper: mill table, warp flow-chart, unique matching, lecture summary",
    body: "A later Computer-delivered paper mixes a Section 1 issue table, a Section 2 warp-to-cloth flow-chart, Section 3 matching that uses each letter once, and a Section 4 lecture summary. Write warp beam — ‘souvenir scarf’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-loom-exam",
    skill: "Reading",
    title: "Full paper: hand-loom mills, jammed shuttles, twelve-day contracts",
    body: "A later Academic paper opens with matching headings, then matching information, then sentence endings. Write LM-8 and Desk L, not ‘souvenir scarf’. Academic Task 1 is a combo of cloth output and dawn hours — Shed 4 at 36 km, not another melt table.",
    href: "/app/reading",
  },
  {
    id: "listening-grass-notes",
    skill: "Listening",
    title: "Section 1: seagrass field notes",
    body: "A later Section 1 is a notes sheet, not a boxed form. Copy the last figure. Bay 6 dives at 6:40 with kit SK-4. Write orange float and 18 cm — plastic seaweed is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-grass-exam",
    skill: "Listening",
    title: "Full paper: seagrass notes, unique map, speaker matching, planting flow-chart",
    body: "A later Computer-delivered paper mixes Section 1 field notes, a Section 2 meadow map that uses each letter once, Section 3 who-does-what, and a Section 4 planting flow-chart. Write rhizome peg — ‘plastic seaweed’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-grass-exam",
    skill: "Reading",
    title: "Full paper: seagrass carbon, propeller scars, twenty-one-day surveys",
    body: "A later Academic paper is marine science, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write SK-4 and 3.2 tonnes, not ‘plastic seaweed’. Academic Task 1 is a line graph of cover in hectares — Bay 6 falls to 18, West recovers to 21.",
    href: "/app/reading",
  },
  {
    id: "listening-fog-form",
    skill: "Listening",
    title: "Section 1: fog-watch booking form",
    body: "A later Section 1 is a boxed form, not meadow notes. Copy the last figure. East Horn watches at 4:05 on form FH-7. Write yellow vest and Hatch 4 — souvenir lighthouse is a trap.",
    href: "/app/listening?qtype=form_completion",
  },
  {
    id: "listening-fog-exam",
    skill: "Listening",
    title: "Full paper: fog-watch form, unique map, unique matching, horn diagram",
    body: "A later Computer-delivered paper mixes a Section 1 booking form, a Section 2 yard map that uses each letter once, Section 3 matching that uses each letter once, and a Section 4 object diagram. Write reed plate — ‘souvenir lighthouse’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-fog-exam",
    skill: "Reading",
    title: "Full paper: fog signals, jammed compressors, sixteen-day watches",
    body: "A later Academic paper is coastal acoustics, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write FH-7 and 2.4 kilometres, not ‘souvenir lighthouse’. Academic Task 1 is a table of watch hours — East Horn 86 in January, not another seagrass line.",
    href: "/app/reading",
  },
  {
    id: "listening-ice-notes",
    skill: "Listening",
    title: "Section 1: ice-house field notes",
    body: "A later Section 1 is a notes sheet, not a boxed form. Copy the last figure. Pond 3 cuts at 5:10 with kit IH-9. Write green flag and 40 cm — souvenir ice is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-ice-exam",
    skill: "Listening",
    title: "Full paper: ice-house notes, packing flow-chart, classification, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 field notes, a Section 2 packing flow-chart, Section 3 classification that may reuse letters, and a Section 4 lecture summary. Write sawdust — ‘souvenir ice’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-ice-exam",
    skill: "Reading",
    title: "Full paper: ice-houses, jammed hatches, eighteen-day stores",
    body: "A later Academic paper is food history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write IH-9 and 1.6 tonnes, not ‘souvenir ice’. Academic Task 1 is a process diagram — pond to Hold 2, not another fog table.",
    href: "/app/reading",
  },
  {
    id: "listening-rope-table",
    skill: "Listening",
    title: "Section 1: rope-walk issue table",
    body: "A later Section 1 is an issue table, not a boxed form. Copy the last figure. Walk 4 lays at 6:20 with kit RW-4. Write orange flag and Bay 5 — souvenir rope is a trap.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-rope-exam",
    skill: "Listening",
    title: "Full paper: rope-walk table, unique map, sentence completion, jack diagram",
    body: "A later Computer-delivered paper mixes a Section 1 issue table, a Section 2 yard map that uses each letter once, Section 3 sentence completion, and a Section 4 object diagram. Write hook — ‘souvenir rope’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-rope-exam",
    skill: "Reading",
    title: "Full paper: rope-walks, jammed flyers, fourteen-day yards",
    body: "A later Academic paper is harbour history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write RW-4 and 2.1 kilometres, not ‘souvenir rope’. Academic Task 1 is a before-and-after map — East Walk 2010 versus 2024, not another ice process.",
    href: "/app/reading",
  },
  {
    id: "listening-oyster-form",
    skill: "Listening",
    title: "Section 1: oyster-bed booking form",
    body: "A later Section 1 is a boxed form, not notes. Copy the last figure. South Bed seeds at 7:15 with kit OB-5. Write blue vest and Crate 6 — souvenir oyster is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-oyster-exam",
    skill: "Listening",
    title: "Full paper: oyster-bed form, packing flow-chart, unique matching, lecture MCQs",
    body: "A later Computer-delivered paper mixes a Section 1 booking form, a Section 2 packing flow-chart, Section 3 matching that uses each letter once, and a Section 4 lecture of multiple-choice questions. Write spat — ‘souvenir oyster’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-oyster-exam",
    skill: "Reading",
    title: "Full paper: oyster-beds, jammed trestles, twenty-one-day stores",
    body: "A later Academic paper is food history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write OB-5 and 3.2 tonnes, not ‘souvenir oyster’. Academic Task 1 is a pie of harvest shares — South Bed 41 percent, not another East Walk map.",
    href: "/app/reading",
  },
  {
    id: "listening-salt-short",
    skill: "Listening",
    title: "Section 1: salt-pan short answers",
    body: "A later Section 1 is short answers, not a boxed form. Copy the last figure. West Pan cuts at 8:40 with kit SP-8. Write red flag and Pan 2 — souvenir salt is a trap.",
    href: "/app/listening?qtype=short_answer",
  },
  {
    id: "listening-salt-exam",
    skill: "Listening",
    title: "Full paper: salt-pan short answers, unique map, classification, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 short answers, a Section 2 yard map that uses each letter once, Section 3 classification that may reuse letters, and a Section 4 lecture summary. Write brine rake — ‘souvenir salt’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-salt-exam",
    skill: "Reading",
    title: "Full paper: salt-pans, jammed crystallisers, eleven-day stores",
    body: "A later Academic paper is food history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write SP-8 and 4.1 tonnes, not ‘souvenir salt’. Academic Task 1 is a bar chart of harvest tonnes — West Pan 64 in Q1, not another oyster pie.",
    href: "/app/reading",
  },
  {
    id: "listening-mill-notes",
    skill: "Listening",
    title: "Section 1: tide-mill field notes",
    body: "A later Section 1 is a notes sheet, not a boxed form. Copy the last figure. East Mill grinds at 9:25 with kit TM-3. Write white flag and Sluice 4 — souvenir flour is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-mill-exam",
    skill: "Listening",
    title: "Full paper: tide-mill notes, unique map, sentence completion, lecture MCQs",
    body: "A later Computer-delivered paper mixes Section 1 field notes, a Section 2 yard map that uses each letter once, Section 3 sentence completion plus choose-TWO, and a Section 4 lecture of multiple-choice questions. Write sluice pin — ‘souvenir flour’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-mill-exam",
    skill: "Reading",
    title: "Full paper: tide-mills, jammed wheels, thirteen-day stores",
    body: "A later Academic paper is food history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write TM-3 and 5.4 tonnes, not ‘souvenir flour’. Academic Task 1 is a combo bar of grain tonnes plus a table of sluice hours — East Mill 71 in Q1, not another salt bar.",
    href: "/app/reading",
  },
  {
    id: "listening-oast-form",
    skill: "Listening",
    title: "Section 1: oast-house booking form",
    body: "A later Section 1 is a boxed form, not notes. Copy the last figure. North Oast picks at 6:50 with kit OH-4. Write gold flag and Cowl 2 — souvenir hops is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-oast-exam",
    skill: "Listening",
    title: "Full paper: oast-house form, unique map, classification, lecture summary",
    body: "A later Computer-delivered paper mixes a Section 1 booking form, a Section 2 yard map that uses each letter once, Section 3 classification that may reuse letters, and a Section 4 lecture summary. Write hop rake — ‘souvenir hops’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-oast-exam",
    skill: "Reading",
    title: "Full paper: oast-houses, jammed kilns, fourteen-day stores",
    body: "A later Academic paper is food history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write OH-4 and 3.8 tonnes, not ‘souvenir hops’. Academic Task 1 is a line graph of hop tonnes — North Oast 71 in 2024, not another mill combo.",
    href: "/app/reading",
  },
  {
    id: "listening-cider-table",
    skill: "Listening",
    title: "Section 1: cider-press issue table",
    body: "A later Section 1 is a table, not a boxed form. Copy the last time you hear. West Press mills at 4:40 with kit CP-7. Write copper flag and Rack 5 — souvenir cider is a trap.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-cider-exam",
    skill: "Listening",
    title: "Full paper: cider-press table, unique map, packing flow-chart, lecture MCQs",
    body: "A later Computer-delivered paper mixes a Section 1 issue table, a Section 2 yard map that uses each letter once, a Section 3 packing flow-chart plus choose-TWO, and a Section 4 lecture of multiple-choice questions. Write mill stone — ‘souvenir cider’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-cider-exam",
    skill: "Reading",
    title: "Full paper: cider-presses, jammed beams, eleven-day stores",
    body: "A later Academic paper is food history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write CP-7 and 2.6 tonnes, not ‘souvenir cider’. Academic Task 1 is a combo bar of cider tonnes plus a table of rack hours — West Press 64 in Q1, not another oast line.",
    href: "/app/reading",
  },
  {
    id: "listening-osier-short",
    skill: "Listening",
    title: "Section 1: osier-holt short answers",
    body: "A later Section 1 is short answers, not a boxed form. Copy the last time you hear. South Holt cuts at 7:15 with kit OS-6. Write indigo flag and Bed 4 — souvenir willow is a trap.",
    href: "/app/listening?qtype=short_answer",
  },
  {
    id: "listening-osier-exam",
    skill: "Listening",
    title: "Full paper: osier-holt short answers, packing flow-chart, unique matching, cleave diagram",
    body: "A later Computer-delivered paper mixes Section 1 short answers, a Section 2 packing flow-chart, a Section 3 unique-matching discussion that uses each letter once, and a Section 4 object diagram of a willow cleave. Write withy cleave — ‘souvenir willow’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-osier-exam",
    skill: "Reading",
    title: "Full paper: osier-holts, jammed beds, twelve-day stores",
    body: "A later Academic paper is craft history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write OS-6 and 4.7 tonnes, not ‘souvenir willow’. Academic Task 1 is a pie of holt harvest plus a table of soak hours — South Holt 48 percent, not another cider bar.",
    href: "/app/reading",
  },
  {
    id: "listening-lime-notes",
    skill: "Listening",
    title: "Section 1: lime-kiln field notes",
    body: "A later Section 1 is a notes sheet, not a boxed form. Copy the last time you hear. East Quay burns at 5:05 with kit LK-2. Write ochre flag and Chamber 3 — souvenir lime is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-lime-exam",
    skill: "Listening",
    title: "Full paper: lime-kiln notes, unique map, unique matching, kiln diagram",
    body: "A later Computer-delivered paper mixes Section 1 field notes, a Section 2 yard map that uses each letter once, a Section 3 unique-matching discussion, and a Section 4 object diagram of a lime kiln. Write draw bar — ‘souvenir lime’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-lime-exam",
    skill: "Reading",
    title: "Full paper: lime-kilns, jammed chambers, fifteen-day stores",
    body: "A later Academic paper is harbour history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write LK-2 and 3.3 tonnes, not ‘souvenir lime’. Academic Task 1 is a process diagram — hopper to Chamber 3, not another osier pie.",
    href: "/app/reading",
  },
  {
    id: "listening-reed-table",
    skill: "Listening",
    title: "Section 1: reed-fen issue table",
    body: "A later Section 1 is a table, not a boxed form. Copy the last time you hear. North Fen cuts at 3:20 with kit RF-9. Write russet flag and Cut 6 — souvenir reed is a trap.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-reed-exam",
    skill: "Listening",
    title: "Full paper: reed-fen table, packing flow-chart, classification, lecture summary",
    body: "A later Computer-delivered paper mixes a Section 1 issue table, a Section 2 packing flow-chart, a Section 3 classification that reuses letters, and a Section 4 lecture summary. Write reed knife — ‘souvenir reed’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-reed-exam",
    skill: "Reading",
    title: "Full paper: reed-fens, jammed sheaves, sixteen-day stores",
    body: "A later Academic paper is fen history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write RF-9 and 5.1 tonnes, not ‘souvenir reed’. Academic Task 1 is a line graph of reed tonnes — North Fen 64 in 2024, not another lime process.",
    href: "/app/reading",
  },
  {
    id: "listening-clamp-form",
    skill: "Listening",
    title: "Section 1: brick-clamp booking form",
    body: "A later Section 1 is a boxed form, not a notes sheet. Copy the last time you hear. South Clamp fires at 8:10 with kit BC-4. Write umber flag and Bay 3 — souvenir brick is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-clamp-exam",
    skill: "Listening",
    title: "Full paper: brick-clamp form, packing flow-chart, classification, clamp diagram",
    body: "A later Computer-delivered paper mixes a Section 1 booking form, a Section 2 packing flow-chart, a Section 3 classification that reuses letters, and a Section 4 object diagram of a brick clamp. Write scove — ‘souvenir brick’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-clamp-exam",
    skill: "Reading",
    title: "Full paper: brick-clamps, jammed bays, seventeen-day stores",
    body: "A later Academic paper is clamp history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write BC-4 and 6.2 tonnes, not ‘souvenir brick’. Academic Task 1 is a bar of clamp harvest — South Clamp 68 tonnes in Q1, not another reed line.",
    href: "/app/reading",
  },
  {
    id: "listening-peat-short",
    skill: "Listening",
    title: "Section 1: peat-bog short answers",
    body: "A later Section 1 is numbered short answers, not a boxed form. Copy the last time you hear. West Bog cuts at 10:45 with kit PB-5. Write tawny flag and Bank 2 — souvenir peat is a trap.",
    href: "/app/listening?qtype=short_answer",
  },
  {
    id: "listening-peat-exam",
    skill: "Listening",
    title: "Full paper: peat-bog short answers, unique map, packing flow-chart, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 short answers, a Section 2 yard map that uses each letter once, a Section 3 packing flow-chart, and a Section 4 lecture summary. Write peat iron — ‘souvenir peat’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-peat-exam",
    skill: "Reading",
    title: "Full paper: peat-bogs, jammed banks, nineteen-day stores",
    body: "A later Academic paper is bog history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write PB-5 and 7.4 tonnes, not ‘souvenir peat’. Academic Task 1 is a table of peat tonnes — Bank 2 from 28 to 47, not another clamp bar.",
    href: "/app/reading",
  },
  {
    id: "listening-charcoal-notes",
    skill: "Listening",
    title: "Section 1: charcoal-hearth field notes",
    body: "A later Section 1 is field notes, not a boxed form. Copy the last time you hear. East Hearth fires at 11:30 with kit CH-8. Write slate flag and Ring 5 — souvenir charcoal is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-charcoal-exam",
    skill: "Listening",
    title: "Full paper: charcoal-hearth notes, unique map, packing flow-chart, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 field notes, a Section 2 yard map that uses each letter once, a Section 3 packing flow-chart, and a Section 4 lecture summary. Write charcoal rake — ‘souvenir charcoal’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-charcoal-exam",
    skill: "Reading",
    title: "Full paper: charcoal-hearths, jammed rings, twenty-one-day stores",
    body: "A later Academic paper is hearth history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write CH-8 and 8.6 tonnes, not ‘souvenir charcoal’. Academic Task 1 is a process diagram — Stack the wood to Hatch 1, not another peat table.",
    href: "/app/reading",
  },
  {
    id: "listening-pilchard-form",
    skill: "Listening",
    title: "Section 1: pilchard-palace booking form",
    body: "A later Section 1 is a boxed form, not field notes. Copy the last time you hear. South Palace presses at 8:55 with kit PP-9. Write crimson flag and Cell 7 — souvenir pilchard is a trap.",
    href: "/app/listening?qtype=note_completion",
  },
  {
    id: "listening-pilchard-exam",
    skill: "Listening",
    title: "Full paper: pilchard-palace form, unique map, packing flow-chart, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 a boxed form, a Section 2 yard map that uses each letter once, a Section 3 packing flow-chart, and a Section 4 lecture summary. Write pilchard press — ‘souvenir pilchard’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-pilchard-exam",
    skill: "Reading",
    title: "Full paper: pilchard-palaces, jammed bulkheads, eighteen-day stores",
    body: "A later Academic paper is palace history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write PP-9 and 9.2 tonnes, not ‘souvenir pilchard’. Academic Task 1 is a pie of store share — Cell 7 at 52%, not another charcoal process.",
    href: "/app/reading",
  },
  {
    id: "listening-slate-short",
    skill: "Listening",
    title: "Section 1: slate-quarry short answers",
    body: "A later Section 1 is numbered short answers, not a boxed form. Copy the last time you hear. North Gallery splits at 2:40 with kit SQ-3. Write pewter flag and Face 6 — souvenir slate is a trap.",
    href: "/app/listening?qtype=short_answer",
  },
  {
    id: "listening-slate-exam",
    skill: "Listening",
    title: "Full paper: slate-quarry short answers, unique map, unique matching, lecture summary",
    body: "A later Computer-delivered paper mixes Section 1 short answers, a Section 2 yard map that uses each letter once, a Section 3 matching task that uses each letter once, and a Section 4 lecture summary. Write slate chisel — ‘souvenir slate’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-slate-exam",
    skill: "Reading",
    title: "Full paper: slate-quarries, jammed adits, twenty-three-day stores",
    body: "A later Academic paper is quarry history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write SQ-3 and 11.8 tonnes, not ‘souvenir slate’. Academic Task 1 is a bar of gallery harvest — North Gallery 71 tonnes in Q1, not another pilchard pie.",
    href: "/app/reading",
  },
  {
    id: "listening-tin-table",
    skill: "Listening",
    title: "Section 1: tin-stream issue table",
    body: "A later Section 1 is an issue table, not a boxed form. Copy the last time you hear. East Leat streams at 6:15 with kit TS-4. Write amber flag and Sett 9 — souvenir tin is a trap.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-tin-exam",
    skill: "Listening",
    title: "Full paper: tin-stream table, unique map, classification, object diagram",
    body: "A later Computer-delivered paper mixes a Section 1 issue table, a Section 2 yard map that uses each letter once, a Section 3 classification that may reuse a letter, and a Section 4 object diagram. Write tin shovel — ‘souvenir tin’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-tin-exam",
    skill: "Reading",
    title: "Full paper: tin-streams, jammed sluices, nineteen-day stores",
    body: "A later Academic paper is stream history, not another civic-amenity clone. It opens with matching headings, then matching information, then sentence endings. Write TS-4 and 7.4 tonnes, not ‘souvenir tin’. Academic Task 1 is a table of leat recovery — Sett 9 at 74 kilograms in spring, not another slate bar.",
    href: "/app/reading",
  },

  {
    id: "listening-code-table",
    skill: "Listening",
    title: "Section 2: locker issue table",
    body: "A Section 2 table follows the talk order. Write the last time you hear. Night Depot issues at 6:40 and stays closed on Tuesday — Monday is a ferry trap. Window 3 is for lost keys; the last Civic Square code is Window 7.",
    href: "/app/listening?qtype=table_completion",
  },
  {
    id: "listening-yard-exam",
    skill: "Listening",
    title: "Full paper: locker form, unique map, briefing, flow-chart",
    body: "A later Computer-delivered paper mixes a Section 1 night-locker form, a Section 2 Night Depot map that uses each letter once, a Section 3 who-does-what briefing, and a Section 4 flow-chart. Preview the form, then write the last label — ‘padlock’ is a trap.",
    href: "/app/listening",
  },
  {
    id: "reading-locker-exam",
    skill: "Reading",
    title: "Full paper: night lockers, helmet waits, six-month contracts",
    body: "A later Academic paper matches locker researchers, then asks whether a jammed bay is weather or a missing form. Write NL-5 and Window 7, not ‘padlock’. The General Training companion uses a Thursday sitting notice, a jammed-locker notice, and a handbook that keeps the sofa rule off the yard.",
    href: "/app/reading",
  },
];

export default function CoachPage() {
  const [plan, setPlan] = useState<StudyPlanItem[]>([]);
  const [recent, setRecent] = useState<EvaluationSummary[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([api.studyPlan(), api.listEvaluations("?limit=8")])
      .then(([items, rows]) => {
        setPlan(items.filter((item) => item.status !== "done").slice(0, 6));
        setRecent(rows);
      })
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <PageSkeleton />;

  return (
    <div className="section-gap">
      <PageHeader
        eyebrow="Coach"
        title="Band-boost studio"
        lede="Short lessons for official task types, then a drill from your last reports. This is practice, not an official course."
      />
      <div className="grid-2">
        {LESSONS.map((lesson) => (
          <article className="lesson-card" key={lesson.id}>
            <p className="eyebrow">{lesson.skill}</p>
            <h2>{lesson.title}</h2>
            <p className="muted">{lesson.body}</p>
            <Button href={lesson.href} size="sm" variant="secondary">
              Practise this
            </Button>
          </article>
        ))}
      </div>
      <div className="card section-gap">
        <h2>Open drills</h2>
        {plan.length === 0 ? (
          <p className="muted">Finish a scored paper and the coach will add timed drills here.</p>
        ) : (
          plan.map((item) => (
            <div className="plan-item" key={item.id}>
              <strong>{item.title}</strong>
              <p className="muted">{item.detail}</p>
              <Button href={drillHref(item)} size="sm">
                Start drill
              </Button>
            </div>
          ))
        )}
      </div>
      {recent.length > 0 && (
        <div className="card">
          <h2>Recent sits</h2>
          {recent.slice(0, 4).map((item) => (
            <p key={item.id} className="muted">
              {item.skill} · {item.overall_band != null ? `band ${item.overall_band.toFixed(1)}` : item.status}
            </p>
          ))}
          <Button href="/app/attempts" variant="ghost" size="sm">
            All attempts
          </Button>
        </div>
      )}
    </div>
  );
}
