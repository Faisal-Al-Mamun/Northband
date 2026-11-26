"""Original IELTS-style writing and speaking papers.

These are practice materials written for Northband. They are not copied from
Cambridge, British Council, or IDP papers.
"""

from __future__ import annotations

from typing import Any

PROMPT_BANK_VERSION = 45

T2_INSTRUCTION = (
    "Give reasons for your answer and include any relevant examples from your own knowledge or experience."
)
T1_AC_INSTRUCTION = (
    "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
)
SPEAK_P2_EXAMINER = (
    "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. "
    "Before you talk, you will have one minute to think about what you are going to say. "
    "You can make some notes if you wish. Do you understand?"
)
SPEAK_P1_EXAMINER = "Now, in this first part, I'd like to ask you some questions about yourself."

TEAL = "#1b4d4a"
GOLD = "#8a6328"
SLATE = "#3d6b7a"


def _visual(
    *,
    vid: str,
    kind: str,
    title: str,
    x_key: str,
    series: list[dict[str, str]],
    rows: list[dict[str, Any]],
    y_label: str | None = None,
) -> dict[str, Any]:
    spec: dict[str, Any] = {
        "id": vid,
        "kind": kind,
        "title": title,
        "xKey": x_key,
        "series": series,
        "rows": rows,
    }
    if y_label:
        spec["yLabel"] = y_label
    return spec


def format_writing_prompt(
    *,
    topic: str,
    instruction: str = "",
    bullets: list[str] | None = None,
    bullet_lead: str = "",
) -> str:
    parts = [topic.strip()]
    if instruction:
        parts.append(instruction.strip())
    if bullets:
        lead = bullet_lead or "In your letter:"
        parts.append("\n".join([lead, *[f"- {item}" for item in bullets]]))
    return "\n\n".join(parts)


def format_speaking_prompt(part: str, pack: dict[str, Any]) -> str:
    if part == "part1":
        topics = pack.get("part1_topics") or [pack["part1"]]
        return "\n\n".join(
            ["\n".join([item["topic"], *[f"- {q}" for q in item["questions"]]]) for item in topics]
        )
    if part == "part2":
        p2 = pack["part2"]
        return "\n".join(
            [
                p2["topic"],
                "You should say:",
                *[f"- {item}" for item in p2["bullets"]],
                f"- and explain {p2['explain']}",
            ]
        )
    if part == "full":
        return "\n\n".join(
            [
                "Part 1 — Interview",
                format_speaking_prompt("part1", pack),
                "Part 2 — Long turn",
                format_speaking_prompt("part2", pack),
                "Part 3 — Discussion",
                format_speaking_prompt("part3", pack),
            ]
        )
    return "\n".join([f"- {q}" for q in pack["part3"]["questions"]])


def _writing(
    slug: str,
    module: str,
    task: str,
    title: str,
    topic: str,
    instruction: str = "",
    bullets: list[str] | None = None,
    bullet_lead: str = "",
    visual: dict[str, Any] | None = None,
    model_answer: str | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {}
    if visual:
        payload["visual"] = visual
    if model_answer:
        payload["model_answer"] = model_answer
    return {
        "slug": slug,
        "skill": "writing",
        "module": module,
        "task": task,
        "title": title,
        "prompt": format_writing_prompt(
            topic=topic, instruction=instruction, bullets=bullets, bullet_lead=bullet_lead
        ),
        "payload": payload,
    }


def _speaking(slug: str, title: str, pack: dict[str, Any]) -> dict[str, Any]:
    pack = {**pack, "id": slug, "title": title}
    return {
        "slug": slug,
        "skill": "speaking",
        "module": "shared",
        "task": "pack",
        "title": title,
        "prompt": format_speaking_prompt("full", pack),
        "payload": {"speaking": pack},
    }


CURATED_WRITING: list[dict[str, Any]] = [
    _writing(
        "w-ac-t1-households",
        "academic",
        "task1",
        "Households owned vs rented",
        "The chart below shows the percentage of households in owned and rented accommodation in England and Wales between 1918 and 2011.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="households-ew",
            kind="line",
            title="Households in owned and rented accommodation, England and Wales, 1918–2011",
            y_label="Percentage of households",
            x_key="year",
            series=[
                {"key": "Owned", "label": "Owned", "color": TEAL},
                {"key": "Rented", "label": "Rented", "color": GOLD},
            ],
            rows=[
                {"year": "1918", "Owned": 23, "Rented": 77},
                {"year": "1939", "Owned": 32, "Rented": 68},
                {"year": "1953", "Owned": 32, "Rented": 68},
                {"year": "1961", "Owned": 42, "Rented": 58},
                {"year": "1971", "Owned": 50, "Rented": 50},
                {"year": "1981", "Owned": 58, "Rented": 42},
                {"year": "1991", "Owned": 67, "Rented": 33},
                {"year": "2001", "Owned": 69, "Rented": 31},
                {"year": "2011", "Owned": 64, "Rented": 36},
            ],
        ),
        model_answer=(
            "The line graph compares the share of households in owned and rented accommodation in England and Wales "
            "from 1918 to 2011. Overall, ownership rose from a minority position to the dominant tenure, while renting "
            "followed the opposite path, with a slight reversal after 2001.\n\n"
            "In 1918 only 23% of households owned their home and 77% rented. Ownership climbed steadily to 50% by 1971 "
            "and peaked at 69% in 2001, before easing to 64% in 2011. Renting fell from 77% to 31% over the same period, "
            "then recovered to 36% in 2011. The two lines crossed around 1971, after which owners outnumbered renters "
            "in every later year shown."
        ),
    ),
    _writing(
        "w-ac-t1-energy-mix",
        "academic",
        "task1",
        "Energy by source, 2000 and 2020",
        "The charts below show the proportion of energy produced from coal, gas, nuclear and renewables in a European country in 2000 and 2020.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="energy-mix-2000-2020",
            kind="bar",
            title="Energy produced by source in a European country, 2000 and 2020",
            y_label="Percentage of total energy produced",
            x_key="source",
            series=[
                {"key": "y2000", "label": "2000", "color": TEAL},
                {"key": "y2020", "label": "2020", "color": GOLD},
            ],
            rows=[
                {"source": "Coal", "y2000": 42, "y2020": 18},
                {"source": "Gas", "y2000": 28, "y2020": 31},
                {"source": "Nuclear", "y2000": 22, "y2020": 21},
                {"source": "Renewables", "y2000": 8, "y2020": 30},
            ],
        ),
        model_answer=(
            "The charts compare the share of energy produced from four sources in a European country in 2000 and 2020. "
            "Overall, the mix shifted away from coal towards renewables, while gas rose slightly and nuclear stayed almost "
            "unchanged.\n\n"
            "Coal was the largest source in 2000 at 42%, but it fell sharply to 18% by 2020. Renewables grew from 8% to "
            "30%, overtaking coal and almost matching gas. Gas increased modestly from 28% to 31%, and nuclear edged down "
            "from 22% to 21%. The main comparison is that a coal-heavy system became a more balanced mix led by gas and "
            "renewables."
        ),
    ),
    _writing(
        "w-ac-t1-internet",
        "academic",
        "task1",
        "Internet users 2000–2020",
        "The graph below shows internet users as a percentage of the population in three countries between 2000 and 2020.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="internet-users",
            kind="line",
            title="Internet users as a percentage of the population, 2000–2020",
            y_label="Percentage of population",
            x_key="year",
            series=[
                {"key": "UK", "label": "UK", "color": TEAL},
                {"key": "USA", "label": "USA", "color": GOLD},
                {"key": "China", "label": "China", "color": SLATE},
            ],
            rows=[
                {"year": "2000", "UK": 27, "USA": 43, "China": 2},
                {"year": "2005", "UK": 70, "USA": 68, "China": 9},
                {"year": "2010", "UK": 85, "USA": 72, "China": 34},
                {"year": "2015", "UK": 92, "USA": 75, "China": 50},
                {"year": "2020", "UK": 95, "USA": 89, "China": 70},
            ],
        ),
        model_answer=(
            "The graph shows internet users as a percentage of the population in the UK, the USA and China between 2000 "
            "and 2020. Overall, usage rose in all three countries, with the UK remaining highest for most of the period "
            "and China growing fastest from a very low base.\n\n"
            "In 2000 the USA led at 43%, ahead of the UK (27%) and China (2%). By 2005 the UK had overtaken the USA "
            "(70% against 68%) and then climbed to 95% in 2020. US use rose more slowly to 89%. China increased from "
            "2% to 70%, with the steepest gains after 2005. The gap between the UK and China narrowed from 25 points "
            "in 2000 to 25 points still in 2020 in absolute terms, but China closed far more of the relative gap."
        ),
    ),
    _writing(
        "w-ac-t1-library",
        "academic",
        "task1",
        "Reasons for library visits",
        "The chart below shows reasons for visiting a public library in a survey of 1,000 adults.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="library-visits",
            kind="pie",
            title="Reasons for visiting a public library (survey of 1,000 adults)",
            x_key="reason",
            series=[{"key": "Percent", "label": "Percent", "color": TEAL}],
            rows=[
                {"reason": "Borrow books", "Percent": 38},
                {"reason": "Study / work", "Percent": 24},
                {"reason": "Use computers", "Percent": 18},
                {"reason": "Children’s activities", "Percent": 12},
                {"reason": "Other", "Percent": 8},
            ],
        ),
        model_answer=(
            "The pie chart shows why 1,000 adults visited a public library. Overall, borrowing books was the most common "
            "reason, while children’s activities and other uses were the least common.\n\n"
            "Borrowing books accounted for 38% of visits, well ahead of study or work at 24% and computer use at 18%. "
            "Children’s activities made up 12% and other reasons 8%. Taken together, study, work and computers (42%) "
            "slightly exceeded book borrowing, which shows that libraries were used as workplaces as well as lending "
            "points, even though a single purpose — borrowing — remained the largest slice."
        ),
    ),
    _writing(
        "w-ac-t1-energy-sector",
        "academic",
        "task1",
        "Energy use by sector",
        "The chart below shows the share of energy use by sector in 2020.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="energy-2020",
            kind="bar",
            title="Share of energy use by sector, 2020",
            y_label="Percentage of total energy use",
            x_key="sector",
            series=[{"key": "Share", "label": "Share", "color": TEAL}],
            rows=[
                {"sector": "Transport", "Share": 29},
                {"sector": "Industry", "Share": 25},
                {"sector": "Residential", "Share": 22},
                {"sector": "Commercial", "Share": 15},
                {"sector": "Agriculture & other", "Share": 9},
            ],
        ),
        model_answer=(
            "The bar chart shows how energy use was split across five sectors in 2020. Overall, transport and industry "
            "together accounted for more than half of demand, while agriculture and other uses were the smallest share.\n\n"
            "Transport used 29% of energy, slightly ahead of industry at 25%. Residential use was 22% and commercial "
            "buildings 15%. Agriculture and other uses made up the remaining 9%. The main contrast is between the two "
            "largest sectors, which together reached 54%, and the combined residential and commercial share of 37%."
        ),
    ),
    _writing(
        "w-ac-t1-commute",
        "academic",
        "task1",
        "How people travelled to work",
        "The graph below shows how people in a city travelled to work in 1990, 2005 and 2020.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="commute-modes",
            kind="bar",
            title="Main mode of travel to work in a city, 1990–2020",
            y_label="Percentage of workers",
            x_key="mode",
            series=[
                {"key": "y1990", "label": "1990", "color": TEAL},
                {"key": "y2005", "label": "2005", "color": GOLD},
                {"key": "y2020", "label": "2020", "color": SLATE},
            ],
            rows=[
                {"mode": "Car", "y1990": 62, "y2005": 58, "y2020": 44},
                {"mode": "Bus", "y1990": 18, "y2005": 16, "y2020": 14},
                {"mode": "Rail", "y1990": 9, "y2005": 12, "y2020": 18},
                {"mode": "Cycle / walk", "y1990": 8, "y2005": 10, "y2020": 16},
                {"mode": "Work from home", "y1990": 3, "y2005": 4, "y2020": 8},
            ],
        ),
        model_answer=(
            "The chart compares how people in a city travelled to work in 1990, 2005 and 2020. Overall, car use remained "
            "the largest mode but declined, while rail, walking or cycling, and working from home all increased.\n\n"
            "Cars carried 62% of workers in 1990, 58% in 2005 and 44% in 2020. Bus use fell slowly from 18% to 14%. Rail "
            "rose from 9% to 18%, and cycle or walk from 8% to 16%. Working from home doubled from 3% to 8%, with most "
            "of that rise after 2005. The pattern is a shift from private cars towards a more mixed set of options."
        ),
    ),
    _writing(
        "w-ac-t1-enrolment",
        "academic",
        "task1",
        "University enrolment by field",
        "The chart below shows university enrolment by field of study in a country in 2010 and 2022.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="uni-enrolment",
            kind="bar",
            title="University enrolment by field, 2010 and 2022",
            y_label="Percentage of students",
            x_key="field",
            series=[
                {"key": "y2010", "label": "2010", "color": TEAL},
                {"key": "y2022", "label": "2022", "color": GOLD},
            ],
            rows=[
                {"field": "Business", "y2010": 28, "y2022": 24},
                {"field": "STEM", "y2010": 22, "y2022": 31},
                {"field": "Health", "y2010": 14, "y2022": 18},
                {"field": "Arts & humanities", "y2010": 21, "y2022": 15},
                {"field": "Education", "y2010": 15, "y2022": 12},
            ],
        ),
        model_answer=(
            "The chart compares university enrolment by field in a country in 2010 and 2022. Overall, STEM and health "
            "gained share, while business, arts and humanities, and education all declined.\n\n"
            "STEM rose from 22% to 31% and became the largest field. Health increased from 14% to 18%. Business remained "
            "large but fell from 28% to 24%. Arts and humanities dropped from 21% to 15%, and education from 15% to 12%. "
            "The main shift is towards STEM and health at the expense of the other three groups."
        ),
    ),
    _writing(
        "w-ac-t1-water",
        "academic",
        "task1",
        "Freshwater use",
        "The chart below shows how freshwater was used in a country in 2021.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="water-use",
            kind="pie",
            title="Freshwater use by sector, 2021",
            x_key="sector",
            series=[{"key": "Percent", "label": "Percent", "color": TEAL}],
            rows=[
                {"sector": "Agriculture", "Percent": 54},
                {"sector": "Industry", "Percent": 22},
                {"sector": "Households", "Percent": 16},
                {"sector": "Energy", "Percent": 5},
                {"sector": "Other", "Percent": 3},
            ],
        ),
        model_answer=(
            "The pie chart shows how freshwater was used in a country in 2021. Overall, agriculture took more than half "
            "of the water, and the remaining use was split mainly between industry and households.\n\n"
            "Agriculture accounted for 54%, more than industry (22%) and households (16%) combined. Energy used 5% and "
            "other uses 3%. The chart therefore shows a farm-dominated water budget, with industrial and domestic demand "
            "as the next two slices and only a small share left for energy and other purposes."
        ),
    ),
    _writing(
        "w-ac-t2-community-service",
        "academic",
        "task2",
        "Compulsory community service",
        "Some people believe that unpaid community service should be a compulsory part of high school programmes. To what extent do you agree or disagree?",
        T2_INSTRUCTION,
        model_answer=(
            "Unpaid community service can teach teenagers responsibility, but making it compulsory in every high school "
            "is a blunt tool. I agree that schools should include a short, structured placement, yet I disagree with a "
            "heavy mandate that crowds out study.\n\n"
            "A limited programme helps students see work that does not appear in a textbook. Helping in a library or "
            "visiting an older neighbour builds communication and shows how public services actually run. If the hours "
            "stay modest, the pressure on exam years remains manageable.\n\n"
            "A full-time requirement is different. Many students already work part-time or care for relatives, and a "
            "long unpaid placement can become box-ticking rather than useful service. Schools in poorer areas may also "
            "struggle to find safe placements, so a national duty would be uneven.\n\n"
            "In conclusion, a short community module should be part of high school, but it must stay limited and well "
            "supervised so that it adds experience instead of replacing academic work."
        ),
    ),
    _writing(
        "w-ac-t2-university-purpose",
        "academic",
        "task2",
        "Purpose of university",
        "Some people think universities should provide graduates with the knowledge and skills needed in the workplace. Others think the true function of a university is to give access to knowledge for its own sake. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "Universities are asked both to prepare people for jobs and to keep knowledge that has no immediate "
            "price. I think a good university must do both, but it should not become a short training course.\n\n"
            "Employers want graduates who can write, analyse data, and work in a team. A medical or engineering "
            "degree that ignores the workplace leaves students with theory and no licence to practise. Work "
            "placements and studio projects can sit inside a degree without turning every module into a CV workshop.\n\n"
            "The other view is also right. History, mathematics and languages have value even when a firm does not "
            "advertise for them this year. If universities only taught what last quarter’s job ads asked for, they "
            "would drop the subjects that later invent the next job. Access to knowledge for its own sake is also "
            "a public good for people who will never work in that field.\n\n"
            "In conclusion, the workplace should shape part of the timetable, not the whole purpose. A university "
            "that cannot name a job its graduates can do has a problem; a university that can name nothing else "
            "has a smaller one."
        ),
    ),
    _writing(
        "w-ac-t2-prison",
        "academic",
        "task2",
        "Prison vs other ways to cut crime",
        "Some people think the best way to reduce crime is to give longer prison sentences. Others believe there are better ways. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "Longer prison sentences are one response to crime, but they are a poor single tool. I think prison is "
            "needed for violent offences, while education, work, and treatment do more to cut the bulk of offending.\n\n"
            "Supporters of longer terms argue that a person who is locked up cannot offend, and that a serious sentence "
            "signals that the law is real. For dangerous offenders that is fair. The problem is that most recorded crime "
            "is not of that kind. People leave prison with the same debts, the same addiction, and fewer legal job "
            "options, so reconviction stays high.\n\n"
            "Other measures attack those causes. Basic literacy, a job on release, and treatment for drug dependence "
            "cost less than an extra year inside and have a clearer record of reducing theft and street crime. They "
            "do not replace prison for people who hurt others.\n\n"
            "In conclusion, governments should keep prison for harm, and spend the rest of the budget on the routes "
            "that stop a first offence becoming a career."
        ),
    ),
    _writing(
        "w-ac-t2-technology-children",
        "academic",
        "task2",
        "Technology in childhood",
        "Nowadays children spend a large amount of time using phones and computers. Do the advantages of this outweigh the disadvantages?",
        T2_INSTRUCTION,
        model_answer=(
            "Children now use phones and computers for school, games, and talking to friends. I think the advantages "
            "outweigh the disadvantages only when adults set hours and content; unmanaged screen time does not.\n\n"
            "The gains are real. A child can look up a map, practise a language, or join a class that their town does "
            "not offer. During illness or a long commute, a device keeps them in touch with schoolwork and with family "
            "who live far away.\n\n"
            "The costs are also real. Late-night use cuts sleep, and a feed designed to hold attention can crowd out "
            "reading and outdoor play. Younger children cannot judge ads or strangers. Schools that hand out tablets "
            "without a rule about when they go away simply move the problem into the evening.\n\n"
            "In conclusion, devices are useful tools when sleep, homework, and a daily stretch of time without a screen "
            "are protected. Without those limits, the disadvantages win."
        ),
    ),
    _writing(
        "w-ac-t2-remote-work",
        "academic",
        "task2",
        "Working from home",
        "More people are choosing to work from home rather than in an office. Is this a positive or negative development?",
        T2_INSTRUCTION,
        model_answer=(
            "Working from home has become common in jobs that already use email and video calls. I think this is a "
            "largely positive development for people who have a quiet room and a clear task, but it can be negative "
            "for juniors and for cities that depend on office trade.\n\n"
            "The main gain is time. A two-hour commute becomes an extra hour of work or rest, and parents can cover "
            "school runs without leaving a job. Writing, analysis and many design tasks also improve when the calendar "
            "is not full of unplanned desk conversations.\n\n"
            "The cost is uneven. Staff in a shared flat, or on expensive mobile data, experience remote work as a tax. "
            "Junior employees lose the overheard conversation that used to explain how a client actually likes a report. "
            "A city that lived on office lunches and rail season tickets can lose footfall that housing conversion will "
            "not replace quickly.\n\n"
            "In conclusion, hybrid work is useful when organisations measure output rather than presence. Fully remote "
            "as a fashion is not. The development is positive only if firms pay for the home workplace and still teach "
            "the people who have not yet learned the job."
        ),
    ),
    _writing(
        "w-ac-t2-advertising",
        "academic",
        "task2",
        "Advertising and consumer choice",
        "Some people say that advertising encourages us to buy things we do not need. Others say it is useful because it informs us about new products. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "Advertising can both inform and push people to buy. I think it is useful when it describes a product "
            "clearly, but much of it is designed to create a want that was not there.\n\n"
            "The useful side is information. A new bus app, a cheaper energy tariff, or a recall notice only reaches "
            "people if someone pays to show it. Small firms also need ads to be found next to larger brands.\n\n"
            "The other view is also true. Many ads sell a feeling — status, fear of missing out — rather than a fact. "
            "Children and tired adults are easy to steer toward snacks and gadgets they will not use. That is not "
            "information; it is pressure.\n\n"
            "In conclusion, advertising should be allowed to describe products, and it should be limited where it "
            "targets children or hides the cost. Information helps; manufactured want does not."
        ),
    ),
    _writing(
        "w-ac-t2-gap-year",
        "academic",
        "task2",
        "Gap years",
        "In some countries, young people take a year off between school and university. What are the advantages and disadvantages of this?",
        T2_INSTRUCTION,
        model_answer=(
            "A gap year can mature a student, but it can also become a long holiday that delays study. The value "
            "depends on whether the year has a plan.\n\n"
            "The main advantage is experience. Work, volunteering, or travel can show a person whether they actually "
            "want the degree they chose at seventeen. Earning money also reduces the shock of living away from home.\n\n"
            "The disadvantage is drift. A year without a job or a course can erase exam habits, and some students "
            "never start university. Families with less money cannot offer the same travel year, so the gap can "
            "widen inequality if universities treat it as a virtue.\n\n"
            "In conclusion, a planned year of work or service is useful. An unplanned year is mostly a delay."
        ),
    ),
    _writing(
        "w-ac-t2-public-transport",
        "academic",
        "task2",
        "Cars vs public transport",
        "Governments should spend more money on public transport and less on roads for private cars. To what extent do you agree or disagree?",
        T2_INSTRUCTION,
        model_answer=(
            "I agree that most cities should put new money into buses, rail, and safe walking rather than extra car "
            "lanes. Roads still need repair, but extra capacity for private cars usually fills up.\n\n"
            "Public transport moves more people in the same street. A bus lane and a reliable timetable cut the "
            "need for a second family car, which also cuts air pollution at the kerb. People who cannot drive — "
            "the young, the old, and many disabled residents — gain a city they can use.\n\n"
            "Cars will not vanish. Deliveries, night-shift workers, and rural trips still need roads that are safe "
            "and maintained. The argument is about new spending, not about deleting the road network.\n\n"
            "In conclusion, governments should maintain roads and spend the growth budget on shared transport, "
            "because another lane rarely solves congestion for long. Night buses for shift workers belong in that "
            "growth budget, not in a leftover entertainment line."
        ),
    ),
    _writing(
        "w-ac-t2-night-buses",
        "academic",
        "task2",
        "Night buses and shift work",
        "Some people think governments should spend more on public transport, including night buses, rather than on new roads. To what extent do you agree or disagree?",
        T2_INSTRUCTION,
        model_answer=(
            "I agree that new money should go to buses, rail, and night routes that serve shift work, not to extra "
            "car lanes. Roads still need repair, but another lane rarely stays empty.\n\n"
            "A night bus is infrastructure for nurses, cleaners, and warehouse staff whose shifts miss the last "
            "train. Cutting a 00:30 corridor often reappears as taxi vouchers and missed clock-ins, not as a real "
            "saving. Frequency matters: a bus every 45 minutes is a gamble, not a network.\n\n"
            "Cars will not vanish for deliveries or rural trips. The argument is about growth spending. A named "
            "spare bus and a driver rota that does not steal the last vehicle for the morning peak keep people off "
            "unlit roads.\n\n"
            "In conclusion, governments should maintain roads and put new money into shared transport, including "
            "night services that hospitals and warehouses actually use."
        ),
    ),
    _writing(
        "w-ac-t2-international-news",
        "academic",
        "task2",
        "Local vs international news",
        "Some people believe that international news is of little interest to ordinary people. Others think it is essential. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "Some people skip foreign news because it feels far from the rent and the school run. Others say it is "
            "essential. I think ordinary people need a short, clear view of the world, even if local news comes first.\n\n"
            "Local stories decide daily life: a bus cut, a hospital wait, a flood on your street. A diet of only "
            "distant wars can make people feel helpless and then switch off.\n\n"
            "International news still matters. Prices, viruses, and wars travel. A factory closure in another country "
            "can take a local job. Citizens who vote on trade and climate without any foreign context are guessing.\n\n"
            "In conclusion, the useful mix is local news first and a small, reliable window on the rest of the world, "
            "not a feed that treats every distant crisis as entertainment."
        ),
    ),
    _writing(
        "w-ac-t2-art-funding",
        "academic",
        "task2",
        "Public funding for the arts",
        "Some people think governments should fund artists and musicians. Others think this money should be spent on more important things. Discuss both views and give your own opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "Public money is limited, so hospitals and schools should come first. I still think a small, open arts "
            "budget is justified, because a city without shared culture is poorer in a way that a clinic cannot fix.\n\n"
            "Critics are right that an emergency ward is more important than a new sculpture. If the choice is a "
            "nurse or a festival, the nurse should win.\n\n"
            "The arts argument is not that every painter needs a salary. It is that libraries, music in schools, and "
            "a public gallery give people a common life after work. Private donors pick fashionable names; they do "
            "not fund a town choir.\n\n"
            "In conclusion, governments should keep arts spending modest and transparent, and never treat it as a "
            "rival to health or housing — only as a small public good beside them."
        ),
    ),
    _writing(
        "w-ac-t2-online-learning",
        "academic",
        "task2",
        "Online courses vs campus study",
        "Online education is becoming more popular than studying on a university campus. Do you think this is a positive or negative development?",
        T2_INSTRUCTION,
        model_answer=(
            "Online courses have opened degrees to people who cannot move city or leave a job. I think that is a "
            "positive development for taught knowledge, and a negative one if it replaces every campus for the young.\n\n"
            "The gain is access. A parent, a night-shift worker, or a student in a town without a campus can take a "
            "module that used to require a train and a rent. Recorded lectures also let people replay a hard proof.\n\n"
            "The loss is the unplanned part of campus: a lab partner, a tutor who sees you are stuck, a library that "
            "is not your kitchen. First-year students who have never studied alone often drop out of a fully online "
            "year. Some subjects still need rooms and equipment.\n\n"
            "In conclusion, online study is a good extra route. Making it the default for eighteen-year-olds is a "
            "narrower, cheaper university, not a better one."
        ),
    ),
    _writing(
        "w-ac-t2-animal-testing",
        "academic",
        "task2",
        "Animals in scientific research",
        "Some people think it is acceptable to use animals in scientific research. Others believe it is never justified. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "Animal research is a moral cost. I think it can be justified for serious medical work when there is no "
            "good alternative, and it is not justified for cosmetics or for repeating a known result.\n\n"
            "Those who accept it point to vaccines and surgical techniques that were unsafe to try first on people. "
            "A complete ban would slow some treatments, and computer models do not yet replace every living system.\n\n"
            "Those who reject it say that causing pain to a creature that cannot consent is wrong even if humans "
            "benefit. They also note that some studies are poorly designed and waste animals. That criticism is fair.\n\n"
            "In conclusion, a narrow licence — pain limits, no cosmetics, and a duty to use a non-animal method "
            "when it exists — is better than either a blank cheque or an absolute ban."
        ),
    ),
    _writing(
        "w-gt-t1-hotel",
        "general",
        "task1",
        "Letter about a hotel stay",
        "You recently stayed in a hotel and had several problems with the room and service. Write a letter to the hotel manager.",
        bullets=["describe the problems", "explain how they affected your stay", "say what you would like the manager to do"],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam,\n\n"
            "I am writing about my stay at the Harbour View Hotel from 3 to 5 May. The room I was given, 412, had a "
            "broken shower and the air-conditioning made a loud rattle all night. When I asked reception for help on "
            "the first evening, I waited more than an hour and was told no other room was free.\n\n"
            "As a result I slept poorly and missed an early meeting the next morning. I had booked the hotel for a "
            "work trip and expected a quiet, clean room.\n\n"
            "I would like a partial refund of the two-night rate and an explanation of how you will prevent this for "
            "later guests. I can be reached at this email.\n\n"
            "Yours faithfully,\nAlex Rahman"
        ),
    ),
    _writing(
        "w-gt-t1-neighbour",
        "general",
        "task1",
        "Noise from a neighbour",
        "You have a neighbour who plays loud music late at night. Write a letter to your neighbour.",
        bullets=["explain the problem", "say how it is affecting you", "suggest what they could do"],
        bullet_lead="In your letter:",
        model_answer=(
            "Hi Jamie,\n\n"
            "I hope you are well. I am writing because the music from your flat has been very loud after 11 pm most "
            "nights this week. I can hear the bass through the bedroom wall, and it does not stop until after midnight.\n\n"
            "I start work at 7 am, so I have been sleeping badly and arriving tired. I do not mind music in the evening, "
            "but the late volume is becoming a problem.\n\n"
            "Could you use headphones after 10.30 pm, or move the speaker away from the shared wall? I would be grateful "
            "if we could sort this out between us.\n\n"
            "Thanks,\nMei"
        ),
    ),
    _writing(
        "w-gt-t1-course",
        "general",
        "task1",
        "Enquiry about an evening course",
        "You want to join an evening course at a local college. Write a letter to the college.",
        bullets=["say which course you are interested in", "ask about times, fees and entry requirements", "explain why you want to take the course"],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam,\n\n"
            "I would like to join your evening General English course at B1 level, starting this September. I work "
            "full time, so a class after 18:00 on weekdays would suit me.\n\n"
            "Could you tell me the days and times, the fee for a twelve-week term, and whether I need a placement "
            "test? I already have a B1 certificate from last year, but I am happy to sit a short test if you require it.\n\n"
            "I want the course because I need clearer writing for reports at work, not only conversation. Please "
            "let me know how to enrol and whether the coursebook is included.\n\n"
            "Yours faithfully,\nOmar Farid"
        ),
    ),
    _writing(
        "w-gt-t1-job-thanks",
        "general",
        "task1",
        "Thank a manager after work experience",
        "You recently completed two weeks of unpaid work experience. Write a letter to the manager.",
        bullets=["thank them for the opportunity", "describe what you learned", "say how you hope to use this experience in the future"],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Ms Adeyemi,\n\n"
            "Thank you for letting me spend two weeks with the reception team at Westbridge Clinic. I learned how to "
            "use the booking screen, how to greet patients who were anxious, and how the morning list is checked "
            "against the night notes.\n\n"
            "The most useful part was sitting with the supervisor while she handled a double-booked slot. I had not "
            "seen how a calm explanation and a later appointment can stop a complaint.\n\n"
            "I hope to use this when I apply for a part-time reception job next month, and later if I study nursing. "
            "Please pass on my thanks to the team.\n\n"
            "Yours sincerely,\nAsha Rahman"
        ),
    ),
    _writing(
        "w-gt-t1-lost-item",
        "general",
        "task1",
        "Lost bag on a train",
        "You left a bag on a train. Write a letter to the lost property office.",
        bullets=["describe the bag and its contents", "say where and when you left it", "explain how the office can contact you"],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Lost Property team,\n\n"
            "I left a black rucksack on the 17:40 service from Northfield to Harbour on Tuesday 4 May. I sat in "
            "coach C, near the doors. The bag has a small green tag on the zip and contains a blue notebook, a "
            "phone charger, and a pair of glasses in a brown case.\n\n"
            "I noticed it was missing when I changed at Harbour at about 18:20. I asked the platform staff, who "
            "sent me to your office.\n\n"
            "Please email me at this address or call 07700 618229 if the bag is handed in. I can collect it on "
            "weekday evenings after 18:00.\n\n"
            "Yours faithfully,\nOmar Farid"
        ),
    ),
    _writing(
        "w-gt-t1-complaint-shop",
        "general",
        "task1",
        "Faulty item from an online shop",
        "You bought an item online and it arrived damaged. Write a letter to the company.",
        bullets=["describe the item and the problem", "explain what you have already done", "say what you want the company to do"],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Customer Service,\n\n"
            "I ordered a desk lamp, order number NB-4419, on 28 April. It arrived yesterday with a cracked shade and "
            "a bent switch. The box was torn at one corner.\n\n"
            "I have photographs of the damage and I have not used the lamp. I emailed the shop inbox yesterday but "
            "have not had a reply.\n\n"
            "Please send a replacement or a full refund, including the return postage, within seven days. I can drop "
            "the lamp at a collection point if you send a label.\n\n"
            "Yours faithfully,\nAlex Rahman"
        ),
    ),
    _writing(
        "w-gt-t1-invitation",
        "general",
        "task1",
        "Invite a friend to visit",
        "A friend from another country is planning to visit your town. Write a letter to your friend.",
        bullets=["suggest when they should come", "describe two places you could visit together", "explain what they should bring"],
        bullet_lead="In your letter:",
        model_answer=(
            "Hi Sam,\n\n"
            "I am so glad you can visit. Come in late May if you can — the evenings are long and the harbour market "
            "is open then, but it is not yet the school-holiday crowds.\n\n"
            "We should walk the river path to the old mill, and then go to the city museum. The mill has a cafe, and "
            "the museum has a small Roman gallery that you would like. If it rains we can swap the path for the indoor "
            "market.\n\n"
            "Bring a waterproof jacket and comfortable shoes. A travel card is cheaper than single tickets. You can "
            "stay in our spare room, so you do not need a hotel.\n\n"
            "See you soon,\nMei"
        ),
    ),
    _writing(
        "w-gt-t1-landlord",
        "general",
        "task1",
        "Repair request to a landlord",
        "There is a problem with the heating in your rented flat. Write a letter to the landlord.",
        bullets=["describe the problem", "explain how it is affecting you", "say what you would like the landlord to do and by when"],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Mr Khan,\n\n"
            "I am writing about the heating in Flat 6, 18 Quay Street. The living-room radiator has been cold since "
            "Friday, and the thermostat does not change the temperature. I bled the radiator yesterday; it made no "
            "difference.\n\n"
            "The flat is now too cold to work from home, and I have had to sleep in the bedroom with an extra "
            "blanket. I am also worried about damp on the external wall.\n\n"
            "Please send a heating engineer this week, ideally before Thursday, and let me know the appointment "
            "time so I can be in. If a part has to be ordered, I would like a temporary heater until it is fixed.\n\n"
            "Yours sincerely,\nMei Chen"
        ),
    ),
    _writing(
        "w-gt-t1-hall",
        "general",
        "task1",
        "Hire the Oak Room",
        "You want to hire the Oak Room at City Hall for an evening class. Write a letter to the bookings officer.",
        bullets=["say what the class is", "ask about times, fees and the piano", "explain any catering you need"],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Bookings Officer,\n\n"
            "I would like to hire the Oak Room on Thursday evenings in May for an adult literacy class of about "
            "twelve people. We need tables, not theatre rows.\n\n"
            "Please tell me whether 18:00–20:00 is available, what the evening hire fee is after 17:00, and whether "
            "I can use the piano. I understand a £40 deposit is returned if we leave the room as we found it.\n\n"
            "We do not need a kettle. Tea and coffee for twelve at £1.20 a head would be enough, and I can bring "
            "biscuits. Please confirm how to pay on form CH-8.\n\n"
            "Yours sincerely,\nMei Chen"
        ),
    ),
    _writing(
        "w-gt-t2-high-street",
        "general",
        "task2",
        "Independent high-street shops",
        "Independent high-street shops are closing in many towns. What problems does this cause, and what measures could be taken to support remaining shops?",
        T2_INSTRUCTION,
        model_answer=(
            "When the last grocer or chemist closes, people who walk or take a bus lose Tuesday shopping, not only "
            "a pretty front. The cost is longer trips, poorer food, and a street that looks busy on Saturday and "
            "empty when residents need it.\n\n"
            "The problems are practical. A supermarket five kilometres away is not a substitute if there is no car. "
            "Delivery fees eat a small budget. Empty units also attract graffiti and make the remaining shops look "
            "like a risk.\n\n"
            "Useful measures are dull: lower rates for shops that sell food or fill a prescription and stay open on "
            "a Tuesday, cheaper card fees for a £12 basket, and rents that do not assume a chain coffee shop. Murals "
            "and festivals do not replace a chemist.\n\n"
            "In conclusion, councils should count the Tuesday basket. A high street that only works as a weekend set "
            "has already failed the people who live there."
        ),
    ),
    _writing(
        "w-gt-t1-apprenticeship",
        "general",
        "task1",
        "Adult apprenticeship enquiry",
        "You want to join an adult apprenticeship programme at a local college. Write a letter to the course coordinator.",
        bullets=[
            "explain why you are interested",
            "describe your relevant experience",
            "ask about the application deadline and any placement rules",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Coordinator,\n\n"
            "I am writing to ask about the two-year technician apprenticeship at Harbour City College. I left school "
            "with Level 2 English and maths, and I now want a job with classes attached rather than a classroom-only "
            "diploma.\n\n"
            "For the last four years I have worked on a warehouse night shift, so I am used to safety boots, machine "
            "time, and following a rota. I can also read a job sheet, though I would welcome the Saturday maths "
            "workshop if the diagnostic is in exam language.\n\n"
            "Please tell me the last date for form HAC-9, whether late forms still go on the reserve list, and what "
            "happens if a placement falls through in the first months. I would also like to know whether travel is "
            "refunded when the workplace is more than ten miles from home.\n\n"
            "Yours sincerely,\nOmar Farouk"
        ),
    ),
    _writing(
        "w-gt-t2-vocational",
        "general",
        "task2",
        "Apprenticeships versus degrees",
        "Some people say that vocational apprenticeships are more useful than university degrees. To what extent do you agree or disagree?",
        T2_INSTRUCTION,
        model_answer=(
            "Apprenticeships are more useful than degrees for many technical jobs, but they are not a replacement "
            "for every kind of study. Usefulness depends on the work, not on a slogan.\n\n"
            "A trainee who spends three days on a placement and two days in college learns the paperwork, the tools, "
            "and the wage at the same time. That route is honest for technicians, cooks, and many care roles. A "
            "degree that never leaves the lecture hall is a weaker start for those jobs.\n\n"
            "Degrees still matter where the work is research, law, or medicine, and where a licence requires them. "
            "The mistake is to treat one route as a consolation prize. Adults who left school years ago need a "
            "diagnostic they can actually sit, not a brochure photograph.\n\n"
            "In conclusion, I agree that apprenticeships are often more useful, provided they stay a real job with "
            "classes attached and do not become a cheap substitute for training."
        ),
    ),
    _writing(
        "w-gt-t2-living-longer",
        "general",
        "task2",
        "People living longer",
        "In many countries, people are living longer. What problems does this cause for individuals and society? What measures could be taken to address these problems?",
        T2_INSTRUCTION,
        model_answer=(
            "Rising life expectancy is a social achievement, yet it strains pensions, hospitals, and family carers. "
            "Individuals may spend more years with chronic illness, and societies must fund benefits from a smaller "
            "working base.\n\n"
            "For families, the main cost is unpaid care. An adult child who reduces hours to look after a parent "
            "loses income and rest. Health systems face more long-term conditions that are expensive to treat and "
            "hard to discharge. Governments feel the same pressure in pension bills.\n\n"
            "Useful measures are gradual rises in retirement age where work is not physical, more respite services "
            "for carers, and preventive care that keeps people independent. Building more care homes is not enough "
            "if staff are not paid enough to stay.\n\n"
            "In conclusion, longevity creates fiscal and medical strain, but staged pension reform and community "
            "care can reduce the burden without treating older people as a problem to be stored."
        ),
    ),
    _writing(
        "w-gt-t2-fast-food",
        "general",
        "task2",
        "Fast food and health",
        "Fast food is becoming more popular, and this is having a negative effect on health. What are the causes of this, and what solutions can you suggest?",
        T2_INSTRUCTION,
        model_answer=(
            "Fast food is popular because it is cheap, quick, and close to work or school. The health cost is real: "
            "more sugar, salt, and sitting.\n\n"
            "The causes are time and price. Long commutes and two-job households leave little energy to cook. A "
            "burger at the bus stop costs less, in minutes and often in money, than fresh food in a small shop. "
            "Advertising aimed at children also makes the habit start early.\n\n"
            "Solutions have to change the easy option. Cities can keep late markets and canteens that sell a hot "
            "meal for the same price as a combo. Schools can stop daily takeaway vans at the gate. Labels that show "
            "sugar in teaspoons help, but they do not help a tired parent at 9 p.m. unless a decent meal is nearby.\n\n"
            "In conclusion, fast food wins because it fits modern hours. Healthier food has to fit those hours too, "
            "not only appear in a campaign."
        ),
    ),
    _writing(
        "w-gt-t2-city-vs-country",
        "general",
        "task2",
        "City or countryside",
        "Some people prefer to live in a city. Others prefer the countryside. Discuss both views and give your own opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "City life and country life suit different people. I prefer a small city with parks, but I understand "
            "why others want a village.\n\n"
            "Cities offer work, hospitals, and evening classes. A person without a car can still get to a job and "
            "see friends. The cost is noise, rent, and less space for children to play.\n\n"
            "The countryside is quieter and often cheaper for a house. It is harder if the bus is rare and the "
            "nearest clinic is an hour away. Young people often leave because there is no first job.\n\n"
            "In conclusion, the better choice is the place that has work and a bit of quiet, not a romantic idea "
            "of either the skyline or the field."
        ),
    ),
    _writing(
        "w-gt-t2-shopping-online",
        "general",
        "task2",
        "Shopping online",
        "More people now shop online instead of going to local shops. Do the advantages of this outweigh the disadvantages?",
        T2_INSTRUCTION,
        model_answer=(
            "Online shopping is convenient, and for many goods the advantages outweigh the disadvantages. The cost "
            "is empty high streets and more vans.\n\n"
            "The gains are time, price, and range. A person in a small town can buy a size or a book that the local "
            "shop never stocked. Disabled shoppers and night-shift workers can order when the street is closed. "
            "Comparison is easier, so overpaying is harder.\n\n"
            "The losses are civic. A closed grocer is not only a lost job; it is a street with fewer eyes and a "
            "longer walk for people without a card or a phone. Returns and packaging also create waste that a "
            "counter sale does not.\n\n"
            "In conclusion, online retail should stay, and towns should keep the shops that are actually social "
            "infrastructure — food, pharmacy, and a post desk — rather than pretending every boutique can survive "
            "a warehouse price."
        ),
    ),
    _writing(
        "w-gt-t2-volunteer",
        "general",
        "task2",
        "Volunteering",
        "Some people think everyone should do unpaid volunteer work in their free time. To what extent do you agree or disagree?",
        T2_INSTRUCTION,
        model_answer=(
            "Volunteer work can help a neighbourhood, but I disagree that everyone must do it in their free time. "
            "Free time is not free for people who already care for children or work two jobs.\n\n"
            "Where volunteering works, it is chosen. A person who wants to walk dogs at a shelter or teach reading "
            "will show up. A duty that looks like unpaid labour will be box-ticking, and charities will spend "
            "their hours managing reluctant helpers.\n\n"
            "Schools and firms can still invite people in — a Saturday morning, a skill share — without making it "
            "a moral test. Those who have money and spare evenings can give more; those who do not should not be "
            "shamed.\n\n"
            "In conclusion, unpaid help should stay voluntary. A society that needs care should also pay for the "
            "jobs that cannot run on goodwill alone."
        ),
    ),
    _writing(
        "w-gt-t2-phones-meals",
        "general",
        "task2",
        "Phones at mealtimes",
        "Many families now use phones at mealtimes instead of talking to each other. Why is this happening, and what can be done about it?",
        T2_INSTRUCTION,
        model_answer=(
            "Phones at the table are common because the device is always in reach and meals are often short. Work "
            "messages, school groups, and short videos all arrive at the same moment as the food.\n\n"
            "It happens for three reasons. Meals are no longer the only daily meeting, so people treat them as "
            "another slot to clear a screen. Parents model the habit when they answer email at dinner. Children "
            "copy that, and a quiet table feels awkward, so the phone fills the gap.\n\n"
            "The fix is a house rule that is easy to keep: phones in a box for twenty minutes, not a lecture about "
            "family values. Restaurants can offer a hook under the table. Schools can ask for one device-free "
            "meal in homework diaries so the habit has a name.\n\n"
            "In conclusion, the phones are not the whole problem; the missing conversation is. A short, repeatable "
            "rule works better than blaming the child who was handed the device."
        ),
    ),
    _writing(
        "w-gt-t2-job-satisfaction",
        "general",
        "task2",
        "Job satisfaction vs high salary",
        "Some people think job satisfaction is more important than a high salary. Others disagree. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A job that you can stand and a wage that covers rent are both necessary. I think satisfaction matters "
            "more once the bills are paid, and salary matters more when they are not.\n\n"
            "People who put pay first are not shallow. Housing, debt, and children make a low-paid ‘dream job’ a "
            "luxury. A higher salary also buys time — fewer extra shifts, a shorter commute if you can live nearer "
            "work.\n\n"
            "Satisfaction still decides whether you stay. A well-paid role that humiliates people or has no meaning "
            "leads to burnout and sick days. Useful work, fair supervisors, and a chance to get better at a skill "
            "keep people longer than a bonus that arrives once.\n\n"
            "In conclusion, earn enough first, then choose the work you can respect. Asking everyone to pick only "
            "passion or only money is a false exam question."
        ),
    ),
    _writing(
        "w-gt-t2-tourism",
        "general",
        "task2",
        "Tourism in small towns",
        "Tourism is growing in many small towns. What problems can this cause, and how can they be solved?",
        T2_INSTRUCTION,
        model_answer=(
            "Tourism can keep a small town alive, and it can also price residents out. The problems are housing, "
            "crowds, and a high street that sells souvenirs instead of bread.\n\n"
            "When visitors outnumber locals, rents rise because rooms become short lets. Parking and waste follow. "
            "A cafe that served workers starts serving weekend menus, and the people who clean the rooms cannot "
            "live nearby.\n\n"
            "Solutions are dull and useful: a cap on short lets, a tourist tax that pays for bins and buses, and "
            "rules that keep a grocer and a clinic on the main street. Visitor numbers can be spread across the "
            "week with cheaper midweek tickets, not only advertised for Saturday.\n\n"
            "In conclusion, small-town tourism works when the town still functions on a Tuesday. If it only works "
            "as a weekend set, the problem will keep returning with the coaches."
        ),
    ),
    _writing(
        "w-ac-t1-island-map",
        "academic",
        "task1",
        "Island before and after a resort",
        "The maps below show an island before and after the construction of a tourist resort.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="island-resort",
            kind="map",
            title="An island before and after the construction of a tourist resort",
            x_key="label",
            series=[{"key": "n", "label": "n", "color": TEAL}],
            rows=[{"label": "Before", "n": 1}],
        )
        | {
            "before": [
                {"id": "b1", "label": "Beach", "x": 22, "y": 62},
                {"id": "b2", "label": "Palm trees", "x": 48, "y": 40},
                {"id": "b3", "label": "Pier", "x": 78, "y": 58},
            ],
            "after": [
                {"id": "a1", "label": "Reception", "x": 48, "y": 36},
                {"id": "a2", "label": "Hotel", "x": 30, "y": 28},
                {"id": "a3", "label": "Restaurant", "x": 68, "y": 30},
                {"id": "a4", "label": "Pier", "x": 80, "y": 58},
                {"id": "a5", "label": "Swim", "x": 22, "y": 62},
            ],
        },
        model_answer=(
            "The two maps compare an island before and after a tourist resort was built. Overall, the island "
            "changed from an almost undeveloped site with a beach, trees and a small pier into a compact resort "
            "with accommodation, dining and a reception, while the pier remained in the same position.\n\n"
            "Before development, the western shore was a beach, the centre was covered with palm trees, and a "
            "pier stood on the eastern coast. After construction, a reception building occupies the centre. A hotel "
            "stands to the west of the reception and a restaurant to the east. The beach is marked as a swimming "
            "area, and the pier is unchanged. The maps therefore show a shift from natural cover to tourist "
            "facilities, with the coastline access points largely retained."
        ),
    ),
    _writing(
        "w-ac-t1-cement-process",
        "academic",
        "task1",
        "Cement and concrete process",
        "The diagram below shows how cement is produced and then used to make concrete.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="cement-process",
            kind="process",
            title="How cement is produced and used to make concrete",
            x_key="step",
            series=[{"key": "n", "label": "n", "color": TEAL}],
            rows=[{"step": "start", "n": 1}],
        )
        | {
            "steps": [
                {"id": "s1", "label": "Limestone + clay"},
                {"id": "s2", "label": "Crusher"},
                {"id": "s3", "label": "Mixer"},
                {"id": "s4", "label": "Rotating heater"},
                {"id": "s5", "label": "Grinder"},
                {"id": "s6", "label": "Cement bags"},
                {"id": "s7", "label": "Cement + water + sand + gravel → concrete"},
            ]
        },
        model_answer=(
            "The diagram illustrates the stages in producing cement and then mixing it to make concrete. Overall, "
            "cement is manufactured from limestone and clay through crushing, heating and grinding, after which it "
            "is combined with water, sand and gravel.\n\n"
            "In the first stage, limestone and clay are crushed and mixed. The mixture then passes through a "
            "rotating heater and is ground into powder, which is packed in bags as cement. In the final stage, "
            "cement is mixed with water, sand and gravel to produce concrete. The process is linear: raw materials "
            "are refined into a powder, then combined on site into a building material."
        ),
    ),
    _writing(
        "w-ac-t1-school-hours",
        "academic",
        "task1",
        "School subject hours by country",
        "The table below shows the average weekly hours of selected subjects in three countries in 2022.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="school-subjects",
            kind="table",
            title="Average weekly hours of selected subjects in three countries, 2022",
            y_label="Hours per week",
            x_key="subject",
            series=[
                {"key": "A", "label": "Country A", "color": TEAL},
                {"key": "B", "label": "Country B", "color": GOLD},
                {"key": "C", "label": "Country C", "color": SLATE},
            ],
            rows=[
                {"subject": "Maths", "A": 5.0, "B": 4.5, "C": 6.0},
                {"subject": "Science", "A": 4.0, "B": 3.5, "C": 5.0},
                {"subject": "Language", "A": 6.5, "B": 7.0, "C": 5.5},
                {"subject": "Arts", "A": 2.0, "B": 3.0, "C": 1.5},
                {"subject": "PE", "A": 2.5, "B": 2.0, "C": 2.0},
            ],
        ),
        model_answer=(
            "The table compares average weekly hours for five school subjects in three countries in 2022. Overall, "
            "language and maths receive the most time, while the arts receive the least, and Country C is the most "
            "science- and maths-oriented.\n\n"
            "Country C allocates 6.0 hours to maths and 5.0 to science, both the highest figures. Country B spends "
            "the most time on language (7.0) and the arts (3.0). Country A sits between the others in maths and "
            "science and gives 2.5 hours to PE, slightly more than B and C. The main comparison is that C emphasises "
            "STEM, B emphasises language and arts, and A is more balanced."
        ),
    ),
    _writing(
        "w-ac-t1-museum-combo",
        "academic",
        "task1",
        "Museum visits and income",
        "The chart and table below show the number of visits to a city museum and the museum’s income in 2018 and 2022.",
        T1_AC_INSTRUCTION,
        visual={
            "id": "museum-combo",
            "kind": "combo",
            "title": "City museum visits and income, 2018 and 2022",
            "panels": [
                _visual(
                    vid="museum-visits",
                    kind="bar",
                    title="Visits (thousands)",
                    y_label="Thousands of visits",
                    x_key="group",
                    series=[
                        {"key": "y2018", "label": "2018", "color": TEAL},
                        {"key": "y2022", "label": "2022", "color": GOLD},
                    ],
                    rows=[
                        {"group": "Adults", "y2018": 42, "y2022": 38},
                        {"group": "Students", "y2018": 18, "y2022": 27},
                        {"group": "Children", "y2018": 15, "y2022": 21},
                    ],
                ),
                _visual(
                    vid="museum-income",
                    kind="table",
                    title="Income (£ million)",
                    y_label="£ million",
                    x_key="source",
                    series=[
                        {"key": "y2018", "label": "2018", "color": TEAL},
                        {"key": "y2022", "label": "2022", "color": GOLD},
                    ],
                    rows=[
                        {"source": "Tickets", "y2018": 1.8, "y2022": 1.6},
                        {"source": "Shop", "y2018": 0.4, "y2022": 0.7},
                        {"source": "Grants", "y2018": 0.9, "y2022": 1.1},
                    ],
                ),
            ],
        },
        model_answer=(
            "The bar chart and table compare visits to a city museum and its income in 2018 and 2022. Overall, "
            "total visits rose because of students and children, while ticket income fell and the shop and grants "
            "grew.\n\n"
            "Adult visits dropped from 42,000 to 38,000, but student visits rose from 18,000 to 27,000 and child "
            "visits from 15,000 to 21,000. Ticket income slipped from £1.8 million to £1.6 million, whereas the "
            "shop rose from £0.4 million to £0.7 million and grants from £0.9 million to £1.1 million. The museum "
            "therefore welcomed more younger visitors and relied less on the door price."
        ),
    ),
    _writing(
        "w-ac-t1-harbour-ferry",
        "academic",
        "task1",
        "Harbour ferry passengers and income",
        "The table below shows harbour-ferry passenger numbers and ticket income in 2018 and 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="harbour-ferry-table",
            kind="table",
            title="Harbour ferry passengers and ticket income, 2018 and 2024",
            y_label="Passengers (thousands) / income (£ million)",
            x_key="service",
            series=[
                {"key": "p2018", "label": "Passengers 2018", "color": TEAL},
                {"key": "p2024", "label": "Passengers 2024", "color": GOLD},
                {"key": "i2018", "label": "Income 2018", "color": SLATE},
                {"key": "i2024", "label": "Income 2024", "color": "#6b4c7a"},
            ],
            rows=[
                {"service": "East loop", "p2018": 210, "p2024": 186, "i2018": 1.1, "i2024": 1.0},
                {"service": "West loop", "p2018": 164, "p2024": 171, "i2018": 0.8, "i2024": 0.9},
                {"service": "Night boat", "p2018": 38, "p2024": 61, "i2018": 0.2, "i2024": 0.4},
            ],
        ),
        model_answer=(
            "The table compares harbour-ferry passengers and ticket income in 2018 and 2024. Overall, the east loop "
            "lost riders, the night boat grew sharply, and income followed the same split.\n\n"
            "East-loop passengers fell from 210,000 to 186,000 and income from £1.1 million to £1.0 million. The west "
            "loop rose modestly, from 164,000 to 171,000 riders and from £0.8 million to £0.9 million. The night boat "
            "is the main change: passengers rose from 38,000 to 61,000 and income doubled from £0.2 million to "
            "£0.4 million. Day tourist loops therefore shrank while the shift-work corridor became more valuable."
        ),
    ),
    _writing(
        "w-gt-t1-fog-tour",
        "general",
        "task1",
        "Fog-cancelled walking tour",
        "You booked a harbour walking tour that was cancelled because of fog. Write a letter to the visitor desk.",
        bullets=[
            "say which tour you booked",
            "explain the problem this caused",
            "ask to move the tickets to another date",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Visitor Desk, I booked two adult tickets for the Thursday lighthouse walk under booking code H619. "
            "The walk was cancelled when the fog horn sounded, and I fly home on Friday, so a museum voucher does not help. "
            "Please move the tickets once, free of charge, to next Saturday's lighthouse walk. "
            "Yours sincerely, Lena Vogt"
        ),
    ),
    _writing(
        "w-gt-t2-harbour-tours",
        "general",
        "task2",
        "Harbour walking tours",
        "Tourist walking tours are becoming more popular in harbour cities. Do the advantages of this outweigh the disadvantages?",
        T2_INSTRUCTION,
        model_answer=(
            "Walking tours can pay a clerk and show a harbour without a coach, but they also crowd a breakwater and treat fog as a brand. "
            "The advantage is a ticket that can be moved once when the horn sounds, and a map on a yellow board that locals also use. "
            "The disadvantage is a gift-shop survey that cuts the 07:15 commuter loop because the postcard looks grey. "
            "On balance the advantages outweigh the disadvantages only if the city protects the night boat and the people who live there."
        ),
    ),
    _writing(
        "w-ac-t1-tidal-gate",
        "academic",
        "task1",
        "Storm-surge gate process",
        "The diagram below shows how a harbour storm-surge gate is closed and then reopened.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="tidal-gate-process",
            kind="process",
            title="How a harbour storm-surge gate is closed and reopened",
            x_key="step",
            series=[{"key": "minutes", "label": "Minutes from warning", "color": TEAL}],
            rows=[{"step": "start", "minutes": 0}],
            y_label="Minutes from first warning",
        )
        | {
            "steps": [
                {"id": "s1", "label": "Pair of gauges read"},
                {"id": "s2", "label": "Named lookout on outer pile"},
                {"id": "s3", "label": "Close at 4.2 m if river is falling"},
                {"id": "s4", "label": "Hold inner road"},
                {"id": "s5", "label": "Reopen when head falls (~90 min)"},
            ]
        },
        model_answer=(
            "The diagram shows how a harbour storm-surge gate is closed and then reopened. Overall, the process "
            "depends on a pair of gauges and a named lookout, not a single screen, and the useful window is about "
            "ninety minutes.\n\n"
            "Operators first read a pair of gauges. A named lookout then stays on the outer pile. The gate closes "
            "when the outer gauge reads 4.2 metres and the river is falling, and the inner road is held. After about "
            "ninety minutes, when the head falls, the gate reopens. A closure that skips the second gauge or the "
            "lookout is the failure the diagram is drawn to prevent."
        ),
    ),
    _writing(
        "w-gt-t1-gallery-ticket",
        "general",
        "task1",
        "Moved print-talk tickets",
        "You booked an evening print talk that was moved because the fog horn sounded. Write a letter to the gallery box office.",
        bullets=[
            "say which talk you booked",
            "explain the problem this caused",
            "ask to keep the tickets for the Saturday sitting",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Box Office, I booked two adult tickets for the Thursday print talk under booking code G402. "
            "The talk was moved when the fog horn sounded, and I fly on Friday, so a museum voucher does not help. "
            "Please keep the tickets for Saturday at the same time, as your notice allows, free of charge. "
            "Yours sincerely, Ada Okeke"
        ),
    ),
    _writing(
        "w-ac-t2-surge-gates",
        "academic",
        "task2",
        "Public money for flood gates",
        "Some people think cities should spend more on storm-surge gates than on night buses. To what extent do you agree or disagree?",
        T2_INSTRUCTION,
        model_answer=(
            "A gate that closes on a published rule can keep an inner road dry, but a city that funds steel and cuts the night boat still leaves a nurse on the quay. "
            "I disagree that gates should take the whole budget. "
            "The useful spend is a pair of gauges, a lookout, and a protected 22:10 corridor. "
            "A brochure of a dry street is not a transport plan."
        ),
    ),
    _writing(
        "w-ac-t2-crossings",
        "academic",
        "task2",
        "Murals versus rebuilt crossings",
        "Some cities paint murals and ask drivers to share the space. Others rebuild the crossing on the walking desire line and hold approach speeds at 20 miles per hour. What problems does the first approach cause, and what measures would make streets safer?",
        T2_INSTRUCTION,
        model_answer=(
            "A mural that asks drivers to be kind does not move the crossing onto the path people already walk. "
            "The first problem is the offset zebra: people still step out by the bakery, and a van treats a soft cushion as furniture. "
            "The second is who is counted — an 11 a.m. cafe survey misses the 07:15 crossing before the east-loop boat, so the work is delayed until the next festival street. "
            "Safer streets need the crossing on the desire line and a raised table that holds 20 miles per hour, not another sign. "
            "A painted logo is not a speed limit."
        ),
    ),
    _writing(
        "w-gt-t1-kitchen-sitting",
        "general",
        "task1",
        "Tuesday kitchen sitting",
        "You want to book a Tuesday community-kitchen sitting for a neighbour who finishes a late shift. Write a letter to the hall organiser.",
        bullets=[
            "say who the sitting is for and why Tuesday matters",
            "ask whether a nurse or warehouse desk can make a named referral",
            "say how you will help on the night",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Organiser, I am writing to book a Tuesday sitting at 19:00 for my neighbour, Sana Malik, who finishes a warehouse shift at 18:20 and cannot queue at a Saturday festival. "
            "Please confirm whether a nurse or the warehouse desk can stamp a named referral, as your notice prefers that to a website scan. "
            "I can stay as the paid closer’s volunteer cook so the hygiene score is not left to whoever stays. "
            "Yours sincerely, Ada Okeke"
        ),
    ),
    _writing(
        "w-ac-t1-night-bus",
        "academic",
        "task1",
        "Night-bus passengers and income",
        "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="night-bus-table",
            kind="table",
            title="Night-bus passengers and ticket income, 2019 and 2025",
            y_label="Passengers (thousands) / income (£ million)",
            x_key="service",
            series=[
                {"key": "p2019", "label": "Passengers 2019", "color": TEAL},
                {"key": "p2025", "label": "Passengers 2025", "color": GOLD},
                {"key": "i2019", "label": "Income 2019", "color": SLATE},
                {"key": "i2025", "label": "Income 2025", "color": "#6b4c7a"},
            ],
            rows=[
                {"service": "East corridor", "p2019": 42, "p2025": 61, "i2019": 0.3, "i2025": 0.5},
                {"service": "West corridor", "p2019": 38, "p2025": 36, "i2019": 0.2, "i2025": 0.2},
                {"service": "Hospital loop", "p2019": 19, "p2025": 33, "i2019": 0.1, "i2025": 0.3},
            ],
        ),
        model_answer=(
            "The table compares night-bus passengers and ticket income in 2019 and 2025. Overall, the east corridor "
            "and the hospital loop grew, while the west corridor stayed almost flat.\n\n"
            "East-corridor passengers rose from 42,000 to 61,000 and income from £0.3 million to £0.5 million. "
            "The hospital loop nearly doubled, from 19,000 to 33,000 riders and from £0.1 million to £0.3 million. "
            "The west corridor slipped from 38,000 to 36,000 and income stayed at £0.2 million. Shift-work corridors "
            "therefore became more valuable than the quieter west lane."
        ),
    ),
    _writing(
        "w-ac-t2-night-nursery",
        "academic",
        "task2",
        "Public night nurseries",
        "Some people think cities should fund night nurseries for shift workers. Others think families should make their own arrangements. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A Saturday open-day photograph is not a 19:00–07:00 rota. Some people say night care is a private matter, "
            "and a neighbour paid in cash can cover a rare late shift. That works only when the neighbour is free. "
            "Others want the city to fund a published night sitting with a named closer and a clerk’s stamp, because "
            "a website scan at 03:00 is not a service. I agree with the second view for hospitals and warehouses. "
            "A family arrangement is not a rota."
        ),
    ),
    _writing(
        "w-gt-t1-nursery-place",
        "general",
        "task1",
        "Night-nursery booking",
        "You want to book a night-nursery place for a neighbour who works a late hospital rota. Write a letter to the nursery.",
        bullets=[
            "say who the place is for and which nights you need",
            "explain why a Saturday open day is not enough",
            "ask whether a ward clerk can stamp the referral",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Nursery, I am writing to book a Tuesday-to-Friday night sitting for my neighbour, Sana Malik, "
            "who finishes a hospital rota at 19:10 and collects at 07:00. A Saturday open day does not cover those hours. "
            "Please confirm whether a ward clerk can stamp form NN-3, as your notice prefers that to a website scan after 18:00. "
            "I can stay as the volunteer closer so the inspection is not left to whoever stays. "
            "Yours sincerely, Ada Okeke"
        ),
    ),
    _writing(
        "w-ac-t2-cool-roofs",
        "academic",
        "task2",
        "Cool roofs versus street shade",
        "Some people think cities should spend more on cool roofs than on street trees. To what extent do you agree or disagree?",
        T2_INSTRUCTION,
        model_answer=(
            "A white roof can lower a satellite reading, but people walk at pavement height. "
            "I disagree that cool roofs should take the whole heat budget. "
            "Roofs matter on warehouses that renters cannot alter, yet without trees a reflected roof still cooks the bus stop. "
            "The useful pair is a mandatory cool-roof code for new sheds and a city that plants and waters pits for three years. "
            "A roof that looks white from space is not a cooler night for the person waiting at the kerb."
        ),
    ),
    _writing(
        "w-gt-t1-friend-heat",
        "general",
        "task1",
        "Stay with a friend in a heatwave",
        "You are visiting a friend during a heatwave and the room they offered is too hot to sleep in. Write a letter to your friend.",
        bullets=[
            "explain the problem with the room",
            "suggest another place you could sleep",
            "say how you will still help during the visit",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Hi Sam, thanks a lot for offering the box room — I can't wait to see you on Thursday. "
            "The room faces the west wall and stays too hot after 21:00 for me to sleep, even with the fan. "
            "Could I take the sofa by the courtyard window, or should I book the hostel bed two streets down? "
            "I can still water the tree pit in the morning and cook on Friday so you are not stuck with the heat and the guests. "
            "See you soon, Ada"
        ),
    ),
    _writing(
        "w-ac-t1-rain-garden",
        "academic",
        "task1",
        "Street rain-garden process",
        "The diagram below shows how a street rain garden takes runoff from the kerb and then releases leftover water.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="rain-garden-process",
            kind="process",
            title="How a street rain garden takes runoff and releases leftover water",
            x_key="step",
            series=[{"key": "n", "label": "n", "color": TEAL}],
            rows=[{"step": "start", "n": 1}],
        )
        | {
            "steps": [
                {"id": "s1", "label": "Kerb inlet"},
                {"id": "s2", "label": "Mulch layer"},
                {"id": "s3", "label": "Engineered soil"},
                {"id": "s4", "label": "Underdrain"},
                {"id": "s5", "label": "Overflow weir"},
                {"id": "s6", "label": "Shade tree"},
            ]
        },
        model_answer=(
            "The diagram illustrates how a street rain garden takes runoff from the kerb and then releases leftover water. "
            "Overall, water enters through a kerb inlet, filters through a mulch layer and engineered soil, and leaves "
            "by an underdrain or an overflow weir, while a shade tree sits above the drain.\n\n"
            "Runoff first drops through the kerb inlet. It then passes the mulch layer and the engineered soil, which "
            "hold moisture for the plants. Water the soil cannot keep enters the underdrain. During a heavier burst the "
            "overflow weir returns surplus water to the gutter so the shade tree is not drowned. The process is linear: "
            "inlet, filter, drain, and a controlled overflow."
        ),
    ),
    _writing(
        "w-ac-t2-rain-gardens",
        "academic",
        "task2",
        "Rain gardens versus painted drains",
        "Flooded hot streets are becoming more common in cities. What problems does this cause, and what measures could make kerbs cooler and drier?",
        T2_INSTRUCTION,
        model_answer=(
            "A flooded kerb in a heatwave is both a health and a travel problem. Water that sits in the gutter after "
            "a cloudburst keeps night-shift workers off the pavement, and a cooked stop after 16:00 raises hospital "
            "admissions that a painted drain does not prevent. "
            "One measure is a street rain garden with a published kerb inlet, engineered soil, and an underdrain that "
            "a contractor can rod. Another is a three-year watering contract for the shade tree, so the basin is not "
            "only a Saturday photograph of flowers. "
            "I think cities should fund the cross-section, not the mural. A gnome in a planter does not cool a nurse "
            "who still waits in the carriageway."
        ),
    ),
    _writing(
        "w-gt-t1-rain-pit",
        "general",
        "task1",
        "Blocked rain-garden inlet",
        "The rain garden outside your building has a blocked kerb inlet and the shade tree is dry. Write a letter to the council.",
        bullets=[
            "describe the problem at the kerb",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about the rain garden on East Kerb, opposite 14 Dock Lane. "
            "The kerb inlet is blocked with bottles, the mulch layer has washed into a heap, and the shade tree "
            "has not been watered since the Saturday photograph. After last week's cloudburst the basin became a pond "
            "and residents had to wait in the carriageway at 16:00. "
            "Please send a crew to lift the grate, rod the underdrain, and water the pit for the rest of the three-year "
            "contract. Yours faithfully, Ada Okeke"
        ),
    ),
    _writing(
        "w-ac-t1-mist-kiosk",
        "academic",
        "task1",
        "Mist-kiosk waits and hours",
        "The table below shows mean wait times and mist hours at three bus stops in 2019 and 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="mist-kiosk-table",
            kind="table",
            title="Mean wait (minutes) and mist hours at three stops, 2019 and 2025",
            y_label="Minutes / hours",
            x_key="stop",
            series=[
                {"key": "w2019", "label": "Wait 2019", "color": TEAL},
                {"key": "w2025", "label": "Wait 2025", "color": GOLD},
                {"key": "m2019", "label": "Mist hours 2019", "color": SLATE},
                {"key": "m2025", "label": "Mist hours 2025", "color": "#6b4c7a"},
            ],
            rows=[
                {"stop": "Stop 16", "w2019": 18, "w2025": 9, "m2019": 0, "m2025": 4},
                {"stop": "Civic square", "w2019": 14, "w2025": 11, "m2019": 0, "m2025": 2},
                {"stop": "Night depot", "w2019": 22, "w2025": 21, "m2019": 0, "m2025": 0},
            ],
        ),
        model_answer=(
            "The table compares mean waits and mist hours at three stops in 2019 and 2025. Overall, Stop 16 and "
            "Civic square became quicker as mist hours rose, while the night depot stayed almost as slow and still "
            "had no mist.\n\n"
            "Stop 16 waits fell from 18 minutes to 9 as mist hours rose from 0 to 4. Civic square waits eased from "
            "14 to 11 with two mist hours. The night depot barely moved, from 22 to 21 minutes, and still recorded "
            "zero mist hours."
        ),
    ),
    _writing(
        "w-ac-t2-mist-kiosks",
        "academic",
        "task2",
        "Mist kiosks versus painted fans",
        "Hot bus stops are becoming more common in cities. What problems does this cause, and what measures could make queues cooler?",
        T2_INSTRUCTION,
        model_answer=(
            "A cooked stop after 16:00 is both a health and a travel problem. For example, a nurse who finishes at "
            "15:50 still waits in the carriageway when a painted fan is the only shade. "
            "One measure is a mist kiosk with a published spray ring, a header tank, and a nozzle a contractor can rod. "
            "Another is a seven-day inspection on form MK-4, so the ring is not only a Saturday wellness photograph. "
            "I think cities should fund the elevation, not the selfie pole. A fountain leaflet does not cool a "
            "work-pass holder at Stop 16."
        ),
    ),
    _writing(
        "w-gt-t1-mist-shift",
        "general",
        "task1",
        "Dry mist kiosk at Stop 16",
        "The mist kiosk at your stop has a clogged nozzle and no shade. Write a letter to the council.",
        bullets=[
            "describe the problem at the stop",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about mist kiosk MK-4 at Stop 16 on Civic Square. "
            "The spray ring has been dry for two hours after noon, the drip tray is blocked, and the shade sail "
            "has hung slack since last week's storm. Night-shift residents, including a nurse who finishes at 15:50, "
            "now wait in the carriageway. "
            "Please send a crew to rod the nozzle, tension the sail, and keep the seven-day inspection on form MK-4. "
            "Yours faithfully, Ada Okeke"
        ),
    ),
    _writing(
        "w-ac-t1-night-locker",
        "academic",
        "task1",
        "Night-locker issues and codes",
        "The table below shows lost locker codes and issued lockers at three depots in 2019 and 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="night-locker-table",
            kind="table",
            title="Lost codes and issued lockers at three depots, 2019 and 2025",
            y_label="Count",
            x_key="depot",
            series=[
                {"key": "l2019", "label": "Lost 2019", "color": TEAL},
                {"key": "l2025", "label": "Lost 2025", "color": GOLD},
                {"key": "i2019", "label": "Issued 2019", "color": SLATE},
                {"key": "i2025", "label": "Issued 2025", "color": "#6b4c7a"},
            ],
            rows=[
                {"depot": "Night depot", "l2019": 42, "l2025": 18, "i2019": 120, "i2025": 210},
                {"depot": "Civic square", "l2019": 31, "l2025": 28, "i2019": 80, "i2025": 90},
                {"depot": "Hospital bay", "l2019": 19, "l2025": 8, "i2019": 60, "i2025": 140},
            ],
        ),
        model_answer=(
            "The table compares lost locker codes and issued lockers at three depots in 2019 and 2025. Overall, "
            "Night depot and Hospital bay issued far more lockers and lost fewer codes, while Civic square barely "
            "changed.\n\n"
            "Night depot lost codes fell from 42 to 18 as issues rose from 120 to 210. Hospital bay lost codes "
            "dropped from 19 to 8 while issues more than doubled to 140. Civic square lost codes eased only from "
            "31 to 28, and issues rose modestly from 80 to 90."
        ),
    ),
    _writing(
        "w-ac-t2-night-lockers",
        "academic",
        "task2",
        "Night lockers versus bike lanes only",
        "Some people think cities should fund night lockers for shift workers. Others think bike lanes are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A helmet left on a night-depot fence is both a theft and a travel problem. For example, a nurse who "
            "finishes at 15:50 still has nowhere to leave kit if the only offer is a painted bike lane. "
            "Supporters of lanes say a locker is a padlock photograph. Supporters of lockers say form NL-5, Window 7, "
            "and a six-month code keep a helmet off the carriageway. "
            "I think cities should fund both, but the locker must be a published bay, not a Saturday selfie. "
            "In conclusion, a lane without a night locker still leaves the helmet in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-night-locker",
        "general",
        "task1",
        "Jammed night locker 12B",
        "Your night locker is jammed and the desk will not accept an online scan. Write a letter to the depot.",
        bullets=[
            "describe the problem with the locker",
            "explain how it affects your travel",
            "say what you want the depot to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about locker 12B at Night Depot. "
            "The bay has been jammed since Tuesday, and a website scan after 16:00 was refused. I finish a hospital "
            "rota at 15:50 and now have nowhere to leave a helmet. "
            "Please send a crew to free the bay, issue a code at Window 7, and keep the booking on form NL-5. "
            "Yours faithfully, Nora Chen"
        ),
    ),
    _writing(
        "w-ac-t1-community-fridge",
        "academic",
        "task1",
        "Empty shelves and issued drops",
        "The table below shows empty shelves and issued food drops at three porches in 2019 and 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="community-fridge-table",
            kind="table",
            title="Empty shelves and issued drops at three porches, 2019 and 2025",
            y_label="Count",
            x_key="porch",
            series=[
                {"key": "e2019", "label": "Empty 2019", "color": TEAL},
                {"key": "e2025", "label": "Empty 2025", "color": GOLD},
                {"key": "d2019", "label": "Drops 2019", "color": SLATE},
                {"key": "d2025", "label": "Drops 2025", "color": "#6b4c7a"},
            ],
            rows=[
                {"porch": "East porch", "e2019": 38, "e2025": 12, "d2019": 40, "d2025": 160},
                {"porch": "Civic square", "e2019": 22, "e2025": 20, "d2019": 30, "d2025": 40},
                {"porch": "Night depot", "e2019": 15, "e2025": 14, "d2019": 10, "d2025": 12},
            ],
        ),
        model_answer=(
            "The table compares empty shelves and issued food drops at three porches in 2019 and 2025. Overall, "
            "East porch issued far more drops and emptied far fewer shelves, while Civic square and Night depot "
            "barely changed.\n\n"
            "East porch empty shelves fell from 38 to 12 as drops rose from 40 to 160. Civic square empty shelves "
            "eased only from 22 to 20, and drops rose modestly from 30 to 40. Night depot empty shelves stayed "
            "near 15 to 14, and drops rose only from 10 to 12."
        ),
    ),
    _writing(
        "w-ac-t2-community-fridges",
        "academic",
        "task2",
        "Community fridges versus food banks only",
        "Some people think cities should fund community fridges. Others think food banks are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "Surplus bread left on a tourist rack is both a waste and a food problem. For example, a baker who "
            "finishes at 18:00 still has nowhere to leave loaves if the only offer is a distant food-bank queue. "
            "Supporters of banks say a fridge is a harvest photograph. Supporters of fridges say form FS-3, Hatch 2, "
            "and a seven-day latch keep bread off the carriageway. "
            "I think cities should fund both, but the fridge must be a published porch, not a Saturday selfie. "
            "In conclusion, a food bank without a night fridge still leaves the bread in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-community-fridge",
        "general",
        "task1",
        "Jammed fridge CF-8",
        "The community fridge at your porch is jammed and the desk will not accept an online scan. Write a letter to the council.",
        bullets=[
            "describe the problem with the fridge",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about fridge CF-8 at East Porch. "
            "The latch has been jammed since Tuesday, and a website scan after 17:00 was refused. I finish a bakery "
            "rota at 18:00 and now have nowhere to leave surplus bread. "
            "Please send a crew to free the latch, issue a key at Hatch 2, and keep the booking on form FS-3. "
            "Yours faithfully, Luz Ruiz"
        ),
    ),
    _writing(
        "w-ac-t1-repair-cafe",
        "academic",
        "task1",
        "Overdue tools and issued loans",
        "The table below shows overdue tools and issued loans at three lofts in 2019 and 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="repair-cafe-table",
            kind="table",
            title="Overdue tools and issued loans at three lofts, 2019 and 2025",
            y_label="Count",
            x_key="loft",
            series=[
                {"key": "o2019", "label": "Overdue 2019", "color": TEAL},
                {"key": "o2025", "label": "Overdue 2025", "color": GOLD},
                {"key": "l2019", "label": "Loans 2019", "color": SLATE},
                {"key": "l2025", "label": "Loans 2025", "color": "#6b4c7a"},
            ],
            rows=[
                {"loft": "West loft", "o2019": 36, "o2025": 11, "l2019": 45, "l2025": 170},
                {"loft": "Civic square", "o2019": 24, "o2025": 21, "l2019": 28, "l2025": 38},
                {"loft": "Night depot", "o2019": 16, "o2025": 15, "l2019": 12, "l2025": 14},
            ],
        ),
        model_answer=(
            "The table compares overdue tools and issued loans at three lofts in 2019 and 2025. Overall, "
            "West loft issued far more loans and held far fewer overdue tools, while Civic square and Night depot "
            "barely changed.\n\n"
            "West loft overdue tools fell from 36 to 11 as loans rose from 45 to 170. Civic square overdue tools "
            "eased only from 24 to 21, and loans rose modestly from 28 to 38. Night depot overdue tools stayed "
            "near 16 to 15, and loans rose only from 12 to 14."
        ),
    ),
    _writing(
        "w-ac-t2-repair-cafes",
        "academic",
        "task2",
        "Repair cafés versus new-buy vouchers only",
        "Some people think cities should fund repair cafés. Others think new-buy vouchers are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A lamp left on a souvenir kit box is both a waste and a travel problem. For example, a nurse who "
            "finishes at 08:00 still has nowhere to leave a jammed lamp if the only offer is a distant voucher queue. "
            "Supporters of vouchers say a café is a craft photograph. Supporters of cafés say form RC-9, Hatch 3, "
            "and a nine-day vice keep a lamp off the carriageway. "
            "I think cities should fund both, but the café must be a published loft, not a Sunday selfie. "
            "In conclusion, a voucher without a night loft still leaves the lamp in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-repair-cafe",
        "general",
        "task1",
        "Jammed vice 7C",
        "The vice at your repair café is jammed and the desk will not accept an online scan. Write a letter to the council.",
        bullets=[
            "describe the problem with the vice",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about vice 7C at West Loft. "
            "The clamp has been jammed since Tuesday, and a website scan after 18:00 was refused. I finish a night "
            "rota at 08:00 and now have nowhere to leave a jammed lamp. "
            "Please send a crew to free the vice, issue a key at Hatch 3, and keep the booking on form RC-9. "
            "Yours faithfully, Ana Vega"
        ),
    ),
    _writing(
        "w-ac-t1-cargo-hub",
        "academic",
        "task1",
        "Overdue crates and issued loans",
        "The table below shows overdue crates and issued loans at three yards in 2019 and 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="cargo-hub-table",
            kind="table",
            title="Overdue crates and issued loans at three yards, 2019 and 2025",
            y_label="Count",
            x_key="yard",
            series=[
                {"key": "o2019", "label": "Overdue 2019", "color": TEAL},
                {"key": "o2025", "label": "Overdue 2025", "color": GOLD},
                {"key": "l2019", "label": "Loans 2019", "color": SLATE},
                {"key": "l2025", "label": "Loans 2025", "color": "#6b4c7a"},
            ],
            rows=[
                {"yard": "North yard", "o2019": 33, "o2025": 10, "l2019": 50, "l2025": 180},
                {"yard": "Civic square", "o2019": 25, "o2025": 22, "l2019": 26, "l2025": 36},
                {"yard": "Night depot", "o2019": 17, "o2025": 16, "l2019": 11, "l2025": 13},
            ],
        ),
        model_answer=(
            "The table compares overdue crates and issued loans at three yards in 2019 and 2025. Overall, "
            "North yard issued far more loans and held far fewer overdue crates, while Civic square and Night depot "
            "barely changed.\n\n"
            "North yard overdue crates fell from 33 to 10 as loans rose from 50 to 180. Civic square overdue crates "
            "eased only from 25 to 22, and loans rose modestly from 26 to 36. Night depot overdue crates stayed "
            "near 17 to 16, and loans rose only from 11 to 13."
        ),
    ),
    _writing(
        "w-ac-t2-cargo-hubs",
        "academic",
        "task2",
        "Cargo-bike hubs versus van vouchers only",
        "Some people think cities should fund cargo-bike hubs. Others think van vouchers are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A crate left on a souvenir rack is both a waste and a travel problem. For example, a nurse who "
            "finishes at 07:00 still has nowhere to leave a crate if the only offer is a distant van-voucher queue. "
            "Supporters of vouchers say a hub is a delivery photograph. Supporters of hubs say form HB-2, Hatch 5, "
            "and an eleven-day hitch keep a crate off the carriageway. "
            "I think cities should fund both, but the hub must be a published yard, not a Sunday selfie. "
            "In conclusion, a voucher without a night yard still leaves the crate in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-cargo-hub",
        "general",
        "task1",
        "Jammed hitch 3A",
        "The hitch at your cargo-bike hub is jammed and the desk will not accept an online scan. Write a letter to the council.",
        bullets=[
            "describe the problem with the hitch",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about hitch 3A at North Yard. "
            "The clamp has been jammed since Tuesday, and a website scan after 19:00 was refused. I finish a night "
            "rota at 07:00 and now have nowhere to leave a crate. "
            "Please send a crew to free the hitch, issue a key at Hatch 5, and keep the booking on form HB-2. "
            "Yours faithfully, Iman Diallo"
        ),
    ),
    _writing(
        "w-ac-t1-wash-house",
        "academic",
        "task1",
        "Community wash-house process",
        "The diagram below shows how a community wash-house takes a load from the coin hopper and then hangs leftover washing.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="wash-house-process",
            kind="process",
            title="How a community wash-house takes a load from the hopper to the line",
            x_key="step",
            series=[{"key": "n", "label": "n", "color": TEAL}],
            rows=[{"step": "start", "n": 1}],
        )
        | {
            "steps": [
                {"id": "s1", "label": "Coin hopper"},
                {"id": "s2", "label": "Sort clothes"},
                {"id": "s3", "label": "Load drum"},
                {"id": "s4", "label": "Soap powder"},
                {"id": "s5", "label": "Extractor"},
                {"id": "s6", "label": "Line"},
            ]
        },
        model_answer=(
            "The diagram illustrates how a community wash-house takes a load from the coin hopper and then hangs leftover washing. "
            "Overall, residents pay at the hopper, sort and load a drum, and leave by an extractor or a line.\n\n"
            "A load first drops through the coin hopper. It then passes the sort stage and the drum, which hold the wash. "
            "Water the drum cannot keep enters the extractor. Finally a rain cloth covers the line so leftover washing is not cooked. "
            "The process is linear: hopper, sort, drum, and a controlled hang."
        ),
    ),
    _writing(
        "w-ac-t2-wash-houses",
        "academic",
        "task2",
        "Community wash-houses versus home machines only",
        "Some people think cities should fund community wash-houses. Others think home machines are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A wet load left on a souvenir rack is both a waste and a travel problem. For example, a nurse who "
            "finishes at 05:00 still has nowhere to leave washing if the only offer is a distant home-machine queue. "
            "Supporters of machines say a house is a craft photograph. Supporters of houses say form WL-4, Window 5, "
            "and an eight-day dryer keep a load off the carriageway. "
            "I think cities should fund both, but the house must be a published stack, not a Sunday selfie. "
            "In conclusion, a machine without a night stack still leaves the load in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-wash-house",
        "general",
        "task1",
        "Jammed dryer 4B",
        "The dryer at your community wash-house is jammed and the desk will not accept an online scan. Write a letter to the council.",
        bullets=[
            "describe the problem with the dryer",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about dryer 4B at South Stack. "
            "The drum has been jammed since Tuesday, and a website scan after 20:00 was refused. I finish a night "
            "rota at 05:00 and now have nowhere to leave a wet load. "
            "Please send a crew to free the dryer, issue a card at Window 5, and keep the booking on form WL-4. "
            "Yours faithfully, Simran Kaur"
        ),
    ),
    _writing(
        "w-ac-t1-night-kiln",
        "academic",
        "task1",
        "Night-kiln yard before and after",
        "The maps below show a night-kiln yard before and after a Friday firing desk was added.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="night-kiln-map",
            kind="map",
            title="A night-kiln yard before and after a Friday firing desk",
            x_key="label",
            series=[{"key": "n", "label": "n", "color": TEAL}],
            rows=[{"label": "Before", "n": 1}],
        )
        | {
            "before": [
                {"id": "b1", "label": "Clay shed", "x": 22, "y": 58},
                {"id": "b2", "label": "Gift shop", "x": 48, "y": 36},
                {"id": "b3", "label": "Gate 9", "x": 78, "y": 60},
            ],
            "after": [
                {"id": "a1", "label": "Firing desk", "x": 48, "y": 36},
                {"id": "a2", "label": "Kiln NK-3", "x": 28, "y": 28},
                {"id": "a3", "label": "Hatch 8", "x": 68, "y": 30},
                {"id": "a4", "label": "Gate 9", "x": 80, "y": 58},
                {"id": "a5", "label": "Glaze rail", "x": 22, "y": 62},
            ],
        },
        model_answer=(
            "The two maps compare a night-kiln yard before and after a Friday firing desk was added. Overall, "
            "the yard changed from a gift shop and clay shed into a compact studio with kiln NK-3, Hatch 8, and a glaze rail, "
            "while Gate 9 stayed in the same position.\n\n"
            "Before the desk, the west side was a clay shed, the centre was a gift shop, and Gate 9 stood on the east. "
            "After construction, a firing desk occupies the centre. Kiln NK-3 stands to the west and Hatch 8 to the east. "
            "The glaze rail sits on the west path, and Gate 9 is unchanged. The maps therefore show a shift from souvenir "
            "cover to a published firing, with the gate access point retained."
        ),
    ),
    _writing(
        "w-ac-t2-night-kilns",
        "academic",
        "task2",
        "Night kilns versus home ovens only",
        "Some people think cities should fund night kilns. Others think home ovens are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A wet pot left on a gift-shop shelf is both a waste and a travel problem. For example, a potter who "
            "finishes at 09:00 still has nowhere to leave work if the only offer is a distant home-oven queue. "
            "Supporters of ovens say a kiln is a craft photograph. Supporters of kilns say form KF-6, Hatch 8, "
            "and a nine-day glaze keep a pot off the carriageway. "
            "I think cities should fund both, but the kiln must be a published studio, not a Sunday selfie. "
            "In conclusion, an oven without a night studio still leaves the pot in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-night-kiln",
        "general",
        "task1",
        "Jammed glaze 2C",
        "The glaze at your night kiln is jammed and the desk will not accept an online scan. Write a letter to the council.",
        bullets=[
            "describe the problem with the glaze",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about glaze 2C at West Kiln. "
            "The shelf has been jammed since Tuesday, and a website scan after 21:00 was refused. I finish a night "
            "rota at 09:00 and now have nowhere to leave a wet pot. "
            "Please send a crew to free the glaze, issue a card at Hatch 8, and keep the booking on form KF-6. "
            "Yours faithfully, Leila Reza"
        ),
    ),
    _writing(
        "w-ac-t1-night-dome",
        "academic",
        "task1",
        "Night-observatory viewing share",
        "The chart below shows the share of night-observatory viewings by visitor group in 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="night-dome-pie",
            kind="pie",
            title="Share of night-observatory viewings by visitor group, 2025",
            x_key="group",
            series=[{"key": "Percent", "label": "Percent", "color": TEAL}],
            rows=[
                {"group": "Night-shift", "Percent": 42},
                {"group": "Students", "Percent": 27},
                {"group": "Tourists", "Percent": 18},
                {"group": "Schools", "Percent": 13},
            ],
        ),
        model_answer=(
            "The pie chart shows the share of night-observatory viewings by visitor group in 2025. Overall, "
            "night-shift visitors were the largest group, while school bookings were the smallest.\n\n"
            "Night-shift viewings accounted for 42%, well ahead of students at 27% and tourists at 18%. "
            "Schools made up 13%. Taken together, night-shift and student bookings (69%) far exceeded tourist "
            "and school slices, which shows that the dome was used as a published night stack, even though a "
            "single group — night-shift — remained the largest slice."
        ),
    ),
    _writing(
        "w-ac-t2-night-domes",
        "academic",
        "task2",
        "Night observatories versus home binoculars only",
        "Some people think cities should fund night observatories. Others think home binoculars are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A wet case left on a postcard rack is both a waste and a travel problem. For example, a visitor who "
            "finishes at 10:00 still has nowhere to leave optics if the only offer is a distant home-binocular queue. "
            "Supporters of binoculars say a dome is a craft photograph. Supporters of domes say form OD-1, Hatch 6, "
            "and a fourteen-day lens keep a case off the carriageway. "
            "I think cities should fund both, but the dome must be a published studio, not a Sunday selfie. "
            "In conclusion, binoculars without a night dome still leave the case in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-night-dome",
        "general",
        "task1",
        "Jammed lens 5C",
        "The lens at your night observatory is jammed and the desk will not accept an online scan. Write a letter to the council.",
        bullets=[
            "describe the problem with the lens",
            "explain how it affects residents",
            "say what you want the council to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about lens 5C at East Dome. "
            "The eyepiece has been jammed since Tuesday, and a website scan after 22:00 was refused. I finish a night "
            "rota at 10:00 and now have nowhere to leave a wet case. "
            "Please send a crew to free the lens, issue a card at Hatch 6, and keep the booking on form OD-1. "
            "Yours faithfully, Chi Okonkwo"
        ),
    ),
    _writing(
        "w-ac-t1-glacier-stake",
        "academic",
        "task1",
        "Summer melt by glacier basin",
        "The table below shows summer melt, in centimetres, for four glacier basins in 2025.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="glacier-melt-table",
            kind="table",
            title="Summer melt by glacier basin, 2025 (centimetres)",
            y_label="Centimetres of melt",
            x_key="basin",
            series=[
                {"key": "June", "label": "June", "color": TEAL},
                {"key": "July", "label": "July", "color": GOLD},
                {"key": "August", "label": "August", "color": SLATE},
            ],
            rows=[
                {"basin": "North", "June": 18, "July": 31, "August": 24},
                {"basin": "East", "June": 12, "July": 22, "August": 19},
                {"basin": "South", "June": 9, "July": 16, "August": 14},
                {"basin": "West", "June": 7, "July": 11, "August": 10},
            ],
        ),
        model_answer=(
            "The table shows summer melt in centimetres for four glacier basins in 2025. Overall, "
            "the North basin lost the most ice, while the West basin lost the least, and July was the peak month "
            "in every basin.\n\n"
            "North melt reached 31 cm in July, well ahead of East at 22 cm, South at 16 cm, and West at 11 cm. "
            "June was the quietest month in each basin. Taken together, North and East (126 cm across the summer) "
            "far exceeded South and West, which shows that the east-facing tongue carried more melt even though "
            "every basin peaked in July."
        ),
    ),
    _writing(
        "w-ac-t2-glacier-stakes",
        "academic",
        "task2",
        "Glacier-field camps versus satellite photos only",
        "Some people think governments should fund glacier-field camps. Others think satellite photos are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A wet pack left on a souvenir flag is both a waste and a science problem. For example, a researcher who "
            "finishes at 05:00 still has nowhere to leave a rod if the only offer is a distant satellite queue. "
            "Supporters of satellites say a camp is an adventure photograph. Supporters of camps say form IC-2, Hut 3, "
            "and a twenty-one-day disk keep a pack off the tongue. "
            "I think governments should fund both, but the camp must be a published rod, not a Sunday selfie. "
            "In conclusion, a satellite without a field camp still leaves the pack on the ice."
        ),
    ),
    _writing(
        "w-gt-t1-glacier-stake",
        "general",
        "task1",
        "Jammed stake 14C",
        "The ablation disk at your glacier-field camp is jammed and the desk will not accept an online scan. Write a letter to the institute.",
        bullets=[
            "describe the problem with the stake",
            "explain how it affects the field team",
            "say what you want the institute to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about stake 14C at East Tongue. "
            "The ablation disk has been jammed since Tuesday, and a website scan after 21:00 was refused. I finish a dawn "
            "rota at 05:00 and now have nowhere to leave a wet pack. "
            "Please send a crew to free the disk, issue a card at Hut 3, and keep the booking on form IC-2. "
            "Yours faithfully, Sigrid Voss"
        ),
    ),
    _writing(
        "w-ac-t1-hand-loom",
        "academic",
        "task1",
        "Hand-loom output and shift hours",
        "The charts below show cloth output and shift hours at four mill sheds in 2024 and 2025.",
        T1_AC_INSTRUCTION,
        visual={
            "id": "hand-loom-combo",
            "kind": "combo",
            "title": "Cloth output and shift hours at four mill sheds, 2024 and 2025",
            "panels": [
                _visual(
                    vid="loom-output",
                    kind="bar",
                    title="Cloth output (kilometres)",
                    y_label="Kilometres of cloth",
                    x_key="shed",
                    series=[
                        {"key": "y2024", "label": "2024", "color": TEAL},
                        {"key": "y2025", "label": "2025", "color": GOLD},
                    ],
                    rows=[
                        {"shed": "Shed 4", "y2024": 28, "y2025": 36},
                        {"shed": "East", "y2024": 19, "y2025": 22},
                        {"shed": "West", "y2024": 15, "y2025": 14},
                        {"shed": "North", "y2024": 11, "y2025": 13},
                    ],
                ),
                _visual(
                    vid="loom-shifts",
                    kind="table",
                    title="Dawn shift hours per week",
                    y_label="Hours",
                    x_key="shed",
                    series=[
                        {"key": "y2024", "label": "2024", "color": TEAL},
                        {"key": "y2025", "label": "2025", "color": GOLD},
                    ],
                    rows=[
                        {"shed": "Shed 4", "y2024": 18, "y2025": 24},
                        {"shed": "East", "y2024": 14, "y2025": 16},
                        {"shed": "West", "y2024": 12, "y2025": 11},
                        {"shed": "North", "y2024": 9, "y2025": 10},
                    ],
                ),
            ],
        },
        model_answer=(
            "The bar chart and table compare cloth output and dawn shift hours at four mill sheds in 2024 and 2025. "
            "Overall, Shed 4 produced the most cloth and gained the most dawn hours, while the West shed slipped on both measures.\n\n"
            "Shed 4 output rose from 28 km to 36 km, and its dawn hours from 18 to 24. East rose more slowly, from 19 km to 22 km. "
            "West output fell from 15 km to 14 km and hours from 12 to 11. North stayed smallest. Taken together, Shed 4 and East "
            "far exceeded West and North, which shows that the mill grew where a published dawn warp was funded."
        ),
    ),
    _writing(
        "w-ac-t2-hand-looms",
        "academic",
        "task2",
        "Hand-loom mills versus factory cloth only",
        "Some people think governments should fund hand-loom mills. Others think factory cloth is enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A wet warp left on a souvenir scarf is both a waste and a work problem. For example, a weaver who "
            "finishes at 06:00 still has nowhere to leave a beam if the only offer is a distant factory queue. "
            "Supporters of factories say a mill is a craft photograph. Supporters of mills say form LM-8, Desk L, "
            "and a twelve-day shuttle keep a warp off the shed floor. "
            "I think governments should fund both, but the mill must be a published beam, not a Sunday selfie. "
            "In conclusion, a factory without a hand-loom still leaves the warp in the sun."
        ),
    ),
    _writing(
        "w-gt-t1-hand-loom",
        "general",
        "task1",
        "Jammed loom 3B",
        "The shuttle at your hand-loom mill is jammed and the desk will not accept an online scan. Write a letter to the mill office.",
        bullets=[
            "describe the problem with the loom",
            "explain how it affects the weavers",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about loom 3B at Shed 4. "
            "The shuttle has been jammed since Tuesday, and a website scan after 12:00 was refused. I finish a dawn "
            "rota at 06:00 and now have nowhere to leave a wet warp. "
            "Please send a crew to free the hook, issue a card at Desk L, and keep the booking on form LM-8. "
            "Yours faithfully, Farah Qureshi"
        ),
    ),
    _writing(
        "w-ac-t1-seagrass",
        "academic",
        "task1",
        "Seagrass cover in four bays",
        "The graph below shows seagrass cover, in hectares, at four bays between 2000 and 2020.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="seagrass-line",
            kind="line",
            title="Seagrass cover (hectares) at four bays, 2000–2020",
            y_label="Hectares",
            x_key="year",
            series=[
                {"key": "Bay6", "label": "Bay 6", "color": TEAL},
                {"key": "East", "label": "East", "color": GOLD},
                {"key": "West", "label": "West", "color": SLATE},
                {"key": "North", "label": "North", "color": "#8a4a3a"},
            ],
            rows=[
                {"year": "2000", "Bay6": 40, "East": 28, "West": 12, "North": 8},
                {"year": "2005", "Bay6": 38, "East": 27, "West": 14, "North": 8},
                {"year": "2010", "Bay6": 31, "East": 26, "West": 16, "North": 7},
                {"year": "2015", "Bay6": 22, "East": 25, "West": 19, "North": 7},
                {"year": "2020", "Bay6": 18, "East": 24, "West": 21, "North": 6},
            ],
        ),
        model_answer=(
            "The line graph compares seagrass cover in hectares at four bays between 2000 and 2020. "
            "Overall, Bay 6 lost the most cover, while West recovered and North stayed smallest.\n\n"
            "Bay 6 fell from 40 hectares to 18 hectares, the steepest decline. East eased slowly from 28 to 24 hectares. "
            "West rose from 12 hectares to 21 hectares, overtaking North and closing on East. North slipped from 8 to 6 hectares. "
            "By 2020 West had almost caught East, whereas Bay 6, once the largest meadow, was the second smallest."
        ),
    ),
    _writing(
        "w-ac-t2-seagrass",
        "academic",
        "task2",
        "Seagrass meadows versus seawalls only",
        "Some people think governments should restore seagrass meadows. Others think seawalls are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A ripped sediment bag left on a pontoon is both a waste and a coastal problem. For example, a diver who "
            "finishes at 06:40 still has nowhere to log a plot if the only offer is a distant seawall queue. "
            "Supporters of seawalls say a meadow is a green photograph. Supporters of meadows say kit SK-4, a 400 g bag, "
            "and a twenty-one-day survey keep carbon in the sediment. "
            "I think governments should fund both, but the meadow must be a published peg, not a Saturday selfie. "
            "In conclusion, a seawall without a meadow still leaves the carbon in the water."
        ),
    ),
    _writing(
        "w-gt-t1-seagrass",
        "general",
        "task1",
        "Ripped seagrass bag",
        "The sediment bag at your seagrass meadow is ripped and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the bag",
            "explain how it affects the dive team",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a ripped 400 g bag at Bay 6. "
            "The bag has been torn since Tuesday, and a website scan after 18:00 was refused. I finish a dawn "
            "dive at 06:40 and now have nowhere to leave a wet log. "
            "Please send a crew to replace the bag, issue kit SK-4 at the tide pole, and keep the Thursday dive. "
            "Yours faithfully, Dr Hale"
        ),
    ),
    _writing(
        "w-ac-t1-fog-signal",
        "academic",
        "task1",
        "Fog-watch hours at four stations",
        "The table below shows fog-watch hours at four stations in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="fog-watch-table",
            kind="table",
            title="Fog-watch hours at four stations, 2024",
            y_label="Hours",
            x_key="month",
            series=[
                {"key": "East", "label": "East Horn", "color": TEAL},
                {"key": "West", "label": "West Horn", "color": GOLD},
                {"key": "North", "label": "North Light", "color": SLATE},
                {"key": "South", "label": "South Light", "color": "#8a4a3a"},
            ],
            rows=[
                {"month": "Jan", "East": 86, "West": 41, "North": 22, "South": 18},
                {"month": "Apr", "East": 54, "West": 33, "North": 19, "South": 16},
                {"month": "Jul", "East": 12, "West": 9, "North": 8, "South": 7},
                {"month": "Oct", "East": 61, "West": 38, "North": 21, "South": 14},
            ],
        ),
        model_answer=(
            "The table compares fog-watch hours at four stations in 2024. "
            "Overall, East Horn recorded the most hours, while South Light stayed smallest, and summer was quiet at every site.\n\n"
            "East Horn peaked at 86 hours in January and still led in October with 61 hours, falling to 12 hours in July. "
            "West Horn followed the same seasonal shape at a lower level, from 41 hours to 9 hours. "
            "North Light and South Light remained the two quietest stations in every month. "
            "By October East Horn had almost five times South Light’s hours, whereas July compressed all four stations into a narrow band between 7 and 12 hours."
        ),
    ),
    _writing(
        "w-ac-t2-fog-signal",
        "academic",
        "task2",
        "Fog-signal stations versus GPS charts only",
        "Some people think governments should fund fog-signal stations. Others think GPS charts are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed compressor left on a trumpet deck is both a waste and a navigation problem. For example, a keeper who "
            "finishes at 04:05 still has nowhere to log a watch if the only offer is a distant GPS queue. "
            "Supporters of GPS charts say a horn is a white photograph. Supporters of stations say form FH-7, a reed plate, "
            "and a sixteen-day survey keep a note in the channel. "
            "I think governments should fund both, but the station must be a published watch, not a Sunday selfie. "
            "In conclusion, a chart without a horn still leaves the channel unheard in fog."
        ),
    ),
    _writing(
        "w-gt-t1-fog-signal",
        "general",
        "task1",
        "Jammed fog compressor",
        "The compressor at your fog-signal station is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the horn",
            "explain how it affects the night watch",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed compressor at East Horn. "
            "The valve has been seized since Tuesday, and a website scan after 22:00 was refused. I finish a dawn "
            "watch at 04:05 and now have nowhere to leave a wet log. "
            "Please send a crew to free the valve, issue form FH-7 at Hatch 4, and keep the Thursday watch. "
            "Yours faithfully, Quaye"
        ),
    ),
    _writing(
        "w-ac-t1-ice-house",
        "academic",
        "task1",
        "Ice-house process",
        "The diagram below shows how a night ice-house takes a block from the pond to the hold.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="ice-house-process",
            kind="process",
            title="How a night ice-house takes a block from the pond to the hold",
            x_key="step",
            series=[{"key": "n", "label": "n", "color": TEAL}],
            rows=[{"step": "start", "n": 1}],
        )
        | {
            "steps": [
                {"id": "s1", "label": "Cut a 40 cm block"},
                {"id": "s2", "label": "Pack 8 cm sawdust"},
                {"id": "s3", "label": "Load the sled"},
                {"id": "s4", "label": "Stack Hold 2"},
                {"id": "s5", "label": "Close the hatch"},
                {"id": "s6", "label": "Log at Window 7"},
            ]
        },
        model_answer=(
            "The diagram illustrates the stages in moving ice from a pond into a night ice-house. Overall, "
            "a 40 cm block is cut, packed in sawdust, hauled by sled, and logged at Window 7 after the hatch is closed.\n\n"
            "In the first stage, fishers cut a 40 cm block on Pond 3 and pack it with 8 cm of sawdust so it does not melt. "
            "The block is then loaded onto a sled and stacked in Hold 2. Finally the hatch is closed and the cut is logged "
            "at Window 7 on form IH-9. The process is linear: raw ice is packed, moved, stored, and recorded."
        ),
    ),
    _writing(
        "w-ac-t2-ice-house",
        "academic",
        "task2",
        "Ice-houses versus electric freezers only",
        "Some people think governments should fund ice-houses. Others think electric freezers are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed hatch left on Hold 2 is both a waste and a food problem. For example, a fisher who "
            "finishes at 05:10 still has nowhere to log a cut if the only offer is a distant freezer queue. "
            "Supporters of freezers say a house is a white photograph. Supporters of houses say form IH-9, an 8 cm pack, "
            "and an eighteen-day survey keep a catch in the hold. "
            "I think governments should fund both, but the house must be a published cut, not a Sunday selfie. "
            "In conclusion, a freezer without a house still leaves the catch unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-ice-house",
        "general",
        "task1",
        "Jammed ice-house hatch",
        "The hatch at your ice-house is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the hold",
            "explain how it affects the night cut",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed hatch at North Ice. "
            "The hatch has been seized since Tuesday, and a website scan after 21:00 was refused. I finish a dawn "
            "cut at 05:10 and now have nowhere to leave a wet log. "
            "Please send a crew to free the hatch, issue form IH-9 at Window 7, and keep the Tuesday cut. "
            "Yours faithfully, Ndongo"
        ),
    ),
    _writing(
        "w-ac-t1-rope-walk",
        "academic",
        "task1",
        "East Walk maps 2010 and 2024",
        "The maps below show East Walk in 2010 and in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="east-walk-map",
            kind="map",
            title="East Walk in 2010 and 2024",
            x_key="place",
            series=[{"key": "n", "label": "n", "color": TEAL}],
            rows=[{"place": "start", "n": 1}],
        )
        | {
            "before": [
                {"id": "b1", "label": "Hemp shed", "x": 22, "y": 62},
                {"id": "b2", "label": "Jack floor", "x": 48, "y": 40},
                {"id": "b3", "label": "Cafe coil", "x": 78, "y": 58},
            ],
            "after": [
                {"id": "a1", "label": "Hemp shed", "x": 18, "y": 62},
                {"id": "a2", "label": "Jack floor", "x": 72, "y": 48},
                {"id": "a3", "label": "Tar kettle", "x": 50, "y": 36},
                {"id": "a4", "label": "Bay 5", "x": 68, "y": 16},
                {"id": "a5", "label": "Fibre loft", "x": 18, "y": 30},
            ],
        },
        model_answer=(
            "The maps compare East Walk in 2010 and in 2024. Overall, the cafe coil was removed and a tar kettle, "
            "Bay 5, and a fibre loft were added, while the hemp shed stayed on the west side.\n\n"
            "In 2010 the jack floor sat in the centre and a cafe coil occupied the east edge. By 2024 the jack floor "
            "had moved east, a tar kettle occupied the old centre, and Bay 5 sat where the coil had been. "
            "The hemp shed remained, and a fibre loft was added on the west fence. The site therefore shifted from a "
            "souvenir rail toward a working walk."
        ),
    ),
    _writing(
        "w-ac-t2-rope-walk",
        "academic",
        "task2",
        "Rope-walks versus steel cables only",
        "Some people think governments should fund rope-walks. Others think steel cables are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed flyer left on East Walk is both a waste and a harbour problem. For example, a walker who "
            "finishes at 06:20 still has nowhere to log a lay if the only offer is a distant cable queue. "
            "Supporters of steel cables say a walk is a white photograph. Supporters of walks say form RW-4, a tar kettle, "
            "and a fourteen-day survey keep a hawser on the floor. "
            "I think governments should fund both, but the walk must be a published lay, not a Sunday selfie. "
            "In conclusion, a cable without a walk still leaves the hawser unlaid after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-rope-walk",
        "general",
        "task1",
        "Jammed rope-walk flyer",
        "The flyer at your rope-walk is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the jack",
            "explain how it affects the night lay",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed flyer at East Walk. "
            "The flyer has been seized since Wednesday, and a website scan after 21:00 was refused. I finish a dawn "
            "lay at 06:20 and now have nowhere to leave a wet log. "
            "Please send a crew to free the flyer, issue form RW-4 at Bay 5, and keep the Wednesday lay. "
            "Yours faithfully, Kalu"
        ),
    ),
    _writing(
        "w-ac-t1-oyster-bed",
        "academic",
        "task1",
        "Oyster harvest by bed",
        "The chart below shows oyster harvest by bed in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="oyster-harvest-pie",
            kind="pie",
            title="Oyster harvest by bed, 2024",
            x_key="bed",
            series=[{"key": "Percent", "label": "Percent", "color": TEAL}],
            rows=[
                {"bed": "South Bed", "Percent": 41},
                {"bed": "West Bed", "Percent": 27},
                {"bed": "North Bed", "Percent": 18},
                {"bed": "East Bed", "Percent": 9},
                {"bed": "Cafe rail", "Percent": 5},
            ],
        ),
        model_answer=(
            "The pie chart compares oyster harvest by bed in 2024. Overall, South Bed produced the largest share, "
            "while the cafe rail stayed smallest, and the two western and northern beds sat in the middle.\n\n"
            "South Bed accounted for 41 percent of the harvest. West Bed followed at 27 percent and North Bed at 18 percent. "
            "East Bed produced 9 percent, and the cafe rail only 5 percent. South Bed therefore produced more than East Bed "
            "and the cafe rail combined, which is the main contrast on the chart."
        ),
    ),
    _writing(
        "w-ac-t2-oyster-bed",
        "academic",
        "task2",
        "Oyster-beds versus imported frozen packs only",
        "Some people think governments should fund oyster-beds. Others think imported frozen packs are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed trestle left on South Bed is both a waste and a food problem. For example, a fisher who "
            "finishes at 07:15 still has nowhere to log a seed if the only offer is a distant freezer queue. "
            "Supporters of frozen packs say a bed is a white photograph. Supporters of beds say form OB-5, a mesh bag, "
            "and a twenty-one-day survey keep a catch in the crate. "
            "I think governments should fund both, but the bed must be a published seed, not a Sunday selfie. "
            "In conclusion, a pack without a bed still leaves the catch unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-oyster-bed",
        "general",
        "task1",
        "Jammed oyster-bed trestle",
        "The trestle at your oyster-bed is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the bed",
            "explain how it affects the night seed",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed trestle at South Bed. "
            "The trestle has been seized since Friday, and a website scan after 21:00 was refused. I finish a dawn "
            "seed at 07:15 and now have nowhere to leave a wet log. "
            "Please send a crew to free the trestle, issue form OB-5 at Crate 6, and keep the Friday seed. "
            "Yours faithfully, Okonkwo"
        ),
    ),
    _writing(
        "w-ac-t1-salt-pan",
        "academic",
        "task1",
        "Salt harvest at four pans",
        "The chart below shows salt harvest in tonnes at four pans in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="salt-harvest-bar",
            kind="bar",
            title="Salt harvest at four pans, 2024 (tonnes)",
            y_label="Tonnes",
            x_key="quarter",
            series=[
                {"key": "West", "label": "West Pan", "color": TEAL},
                {"key": "East", "label": "East Pan", "color": GOLD},
                {"key": "North", "label": "North Pan", "color": SLATE},
                {"key": "South", "label": "South Pan", "color": "#8a4a3a"},
            ],
            rows=[
                {"quarter": "Q1", "West": 64, "East": 31, "North": 18, "South": 9},
                {"quarter": "Q2", "West": 52, "East": 28, "North": 16, "South": 8},
                {"quarter": "Q3", "West": 21, "East": 14, "North": 11, "South": 6},
                {"quarter": "Q4", "West": 47, "East": 26, "North": 17, "South": 8},
            ],
        ),
        model_answer=(
            "The bar chart compares salt harvest in tonnes at four pans in 2024. Overall, West Pan produced the most "
            "in every quarter, while South Pan stayed smallest, and Q3 was the quietest season at every site.\n\n"
            "West Pan peaked at 64 tonnes in Q1 and still led in Q4 with 47 tonnes, falling to 21 tonnes in Q3. "
            "East Pan followed the same seasonal shape at a lower level, from 31 tonnes to 14 tonnes. "
            "North Pan and South Pan remained the two quietest pans in every quarter. "
            "By Q4 West Pan had almost six times South Pan’s tonnes, whereas Q3 compressed all four pans into a narrow band between 6 and 21 tonnes."
        ),
    ),
    _writing(
        "w-ac-t2-salt-pan",
        "academic",
        "task2",
        "Salt-pans versus imported table packs only",
        "Some people think governments should fund salt-pans. Others think imported table packs are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed crystalliser left on West Pan is both a waste and a food problem. For example, a walker who "
            "finishes at 08:40 still has nowhere to log a cut if the only offer is a distant mill queue. "
            "Supporters of table packs say a pan is a white photograph. Supporters of pans say form SP-8, a brine rake, "
            "and an eleven-day survey keep salt in Pan 2. "
            "I think governments should fund both, but the pan must be a published cut, not a Sunday selfie. "
            "In conclusion, a pack without a pan still leaves the salt unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-salt-pan",
        "general",
        "task1",
        "Jammed salt-pan crystalliser",
        "The crystalliser at your salt-pan is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the pan",
            "explain how it affects the night cut",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed crystalliser at West Pan. "
            "The crystalliser has been seized since Monday, and a website scan after 20:00 was refused. I finish a dawn "
            "cut at 08:40 and now have nowhere to leave a wet log. "
            "Please send a crew to free the crystalliser, issue form SP-8 at Hatch 8, and keep the Monday cut. "
            "Yours faithfully, Quispe"
        ),
    ),
    _writing(
        "w-ac-t1-tide-mill",
        "academic",
        "task1",
        "Grain harvest and sluice hours",
        "The chart and table below show grain harvest in tonnes at four mills in 2024 and sluice hours at East Mill in 2018 and 2024.",
        T1_AC_INSTRUCTION,
        visual={
            "id": "tide-mill-combo",
            "kind": "combo",
            "title": "Grain harvest and sluice hours, East Mill",
            "panels": [
                _visual(
                    vid="tide-mill-grain",
                    kind="bar",
                    title="Grain harvest at four mills, 2024 (tonnes)",
                    y_label="Tonnes",
                    x_key="quarter",
                    series=[
                        {"key": "East", "label": "East Mill", "color": TEAL},
                        {"key": "West", "label": "West Mill", "color": GOLD},
                        {"key": "North", "label": "North Mill", "color": SLATE},
                        {"key": "South", "label": "South Mill", "color": "#8a4a3a"},
                    ],
                    rows=[
                        {"quarter": "Q1", "East": 71, "West": 33, "North": 19, "South": 11},
                        {"quarter": "Q2", "East": 58, "West": 29, "North": 17, "South": 10},
                        {"quarter": "Q3", "East": 24, "West": 15, "North": 12, "South": 7},
                        {"quarter": "Q4", "East": 53, "West": 28, "North": 18, "South": 9},
                    ],
                ),
                _visual(
                    vid="tide-mill-sluice",
                    kind="table",
                    title="Sluice hours at East Mill",
                    y_label="Hours",
                    x_key="site",
                    series=[
                        {"key": "y2018", "label": "2018", "color": TEAL},
                        {"key": "y2024", "label": "2024", "color": GOLD},
                    ],
                    rows=[
                        {"site": "Hatch 3", "y2018": 42, "y2024": 61},
                        {"site": "Sluice 4", "y2018": 28, "y2024": 47},
                        {"site": "Cafe rail", "y2018": 19, "y2024": 11},
                        {"site": "Watch hut", "y2018": 14, "y2024": 22},
                    ],
                ),
            ],
        },
        model_answer=(
            "The bar chart and table compare grain harvest in tonnes at four mills in 2024 and sluice hours at East Mill "
            "in 2018 and 2024. Overall, East Mill produced the most grain in every quarter, while South Mill stayed smallest, "
            "and sluice hours rose at Hatch 3 and Sluice 4 as cafe-rail hours fell.\n\n"
            "East Mill peaked at 71 tonnes in Q1 and still led in Q4 with 53 tonnes, falling to 24 tonnes in Q3. "
            "West Mill followed the same seasonal shape at a lower level, from 33 tonnes to 15 tonnes. "
            "Hatch 3 hours rose from 42 to 61, and Sluice 4 from 28 to 47, whereas the cafe rail dropped from 19 hours to 11. "
            "By Q4 East Mill had almost six times South Mill’s tonnes, and the extra grind hours sat at Hatch 3 rather than the cafe rail."
        ),
    ),
    _writing(
        "w-ac-t2-tide-mill",
        "academic",
        "task2",
        "Tide-mills versus electric grinders only",
        "Some people think governments should fund tide-mills. Others think electric grinders are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed wheel left on East Mill is both a waste and a food problem. For example, a miller who "
            "finishes at 09:25 still has nowhere to log a grind if the only offer is a distant electric mill queue. "
            "Supporters of grinders say a mill is a white photograph. Supporters of mills say form TM-3, a sluice pin, "
            "and a thirteen-day survey keep flour in Sluice 4. "
            "I think governments should fund both, but the mill must be a published grind, not a Sunday selfie. "
            "In conclusion, a grinder without a mill still leaves the flour unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-tide-mill",
        "general",
        "task1",
        "Jammed tide-mill wheel",
        "The wheel at your tide-mill is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the mill",
            "explain how it affects the night grind",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed wheel at East Mill. "
            "The wheel has been seized since Saturday, and a website scan after 20:00 was refused. I finish a dawn "
            "grind at 09:25 and now have nowhere to leave a wet log. "
            "Please send a crew to free the wheel, issue form TM-3 at Hatch 3, and keep the Saturday grind. "
            "Yours faithfully, Adebayo"
        ),
    ),
    _writing(
        "w-ac-t1-oast-house",
        "academic",
        "task1",
        "Hop harvest at three oasts",
        "The graph below shows hop harvest in tonnes at three oasts from 2018 to 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="oast-harvest-line",
            kind="line",
            title="Hop harvest at three oasts, 2018–2024 (tonnes)",
            y_label="Tonnes",
            x_key="year",
            series=[
                {"key": "North", "label": "North Oast", "color": TEAL},
                {"key": "West", "label": "West Oast", "color": GOLD},
                {"key": "Cafe", "label": "Cafe rail", "color": SLATE},
            ],
            rows=[
                {"year": "2018", "North": 48, "West": 22, "Cafe": 11},
                {"year": "2019", "North": 51, "West": 24, "Cafe": 14},
                {"year": "2020", "North": 44, "West": 21, "Cafe": 16},
                {"year": "2021", "North": 39, "West": 18, "Cafe": 19},
                {"year": "2022", "North": 62, "West": 27, "Cafe": 12},
                {"year": "2023", "North": 58, "West": 25, "Cafe": 10},
                {"year": "2024", "North": 71, "West": 29, "Cafe": 8},
            ],
        ),
        model_answer=(
            "The line graph compares hop harvest in tonnes at three oasts from 2018 to 2024. Overall, North Oast "
            "produced the most in every year, while the cafe rail stayed smallest after 2021, and 2021 was the quietest "
            "working year at both North and West.\n\n"
            "North Oast rose from 48 tonnes in 2018 to 71 tonnes in 2024, with a dip to 39 tonnes in 2021. "
            "West Oast followed the same shape at a lower level, from 22 tonnes to 29 tonnes. "
            "The cafe rail peaked at 19 tonnes in 2021 and then fell to 8 tonnes. "
            "By 2024 North Oast had almost nine times the cafe rail’s tonnes, whereas 2021 was the only year when the cafe rail briefly overtook West Oast."
        ),
    ),
    _writing(
        "w-ac-t2-oast-house",
        "academic",
        "task2",
        "Oast-houses versus electric driers only",
        "Some people think governments should fund oast-houses. Others think electric driers are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed kiln left on North Oast is both a waste and a food problem. For example, a picker who "
            "finishes at 06:50 still has nowhere to log a pick if the only offer is a distant electric drier queue. "
            "Supporters of driers say an oast is a gold photograph. Supporters of oasts say form OH-4, a hop rake, "
            "and a fourteen-day survey keep hops in Cowl 2. "
            "I think governments should fund both, but the oast must be a published pick, not a Sunday selfie. "
            "In conclusion, a drier without an oast still leaves the hops unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-oast-house",
        "general",
        "task1",
        "Jammed oast-house kiln",
        "The kiln at your oast-house is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the oast",
            "explain how it affects the night pick",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed kiln at North Oast. "
            "The kiln has been seized since Thursday, and a website scan after 20:00 was refused. I finish a dawn "
            "pick at 06:50 and now have nowhere to leave a wet log. "
            "Please send a crew to free the kiln, issue form OH-4 at Hatch 6, and keep the Thursday pick. "
            "Yours faithfully, Farouk"
        ),
    ),
    _writing(
        "w-ac-t1-cider-press",
        "academic",
        "task1",
        "Cider harvest and rack hours",
        "The chart and table below show cider harvest in tonnes at four presses in 2024 and rack hours at West Press in 2018 and 2024.",
        T1_AC_INSTRUCTION,
        visual={
            "id": "cider-press-combo",
            "kind": "combo",
            "title": "Cider harvest and rack hours, West Press",
            "panels": [
                {
                    "id": "cider-press-harvest",
                    "kind": "bar",
                    "title": "Cider harvest at four presses, 2024 (tonnes)",
                    "y_label": "Tonnes",
                    "x_key": "quarter",
                    "series": [
                        {"key": "West", "label": "West Press", "color": TEAL},
                        {"key": "East", "label": "East Press", "color": GOLD},
                        {"key": "North", "label": "North Press", "color": SLATE},
                        {"key": "South", "label": "South Press", "color": "#8a4a3a"},
                    ],
                    "rows": [
                        {"quarter": "Q1", "West": 64, "East": 31, "North": 18, "South": 9},
                        {"quarter": "Q2", "West": 52, "East": 28, "North": 16, "South": 8},
                        {"quarter": "Q3", "West": 21, "East": 14, "North": 11, "South": 6},
                        {"quarter": "Q4", "West": 47, "East": 26, "North": 17, "South": 8},
                    ],
                },
                {
                    "id": "cider-press-racks",
                    "kind": "table",
                    "title": "Rack hours at West Press",
                    "x_key": "site",
                    "series": [
                        {"key": "y2018", "label": "2018", "color": TEAL},
                        {"key": "y2024", "label": "2024", "color": GOLD},
                    ],
                    "rows": [
                        {"site": "Rack 5", "y2018": 38, "y2024": 56},
                        {"site": "Hatch 8", "y2018": 22, "y2024": 41},
                        {"site": "Cafe rail", "y2018": 17, "y2024": 9},
                        {"site": "Watch hut", "y2018": 12, "y2024": 19},
                    ],
                },
            ],
        },
        model_answer=(
            "The bar chart and table compare cider harvest in tonnes at four presses in 2024 and rack hours at West Press "
            "in 2018 and 2024. Overall, West Press produced the most cider in every quarter, while South Press stayed smallest, "
            "and rack hours rose at Rack 5 and Hatch 8 as cafe-rail hours fell.\n\n"
            "West Press peaked at 64 tonnes in Q1 and still led in Q4 with 47 tonnes, falling to 21 tonnes in Q3. "
            "East Press followed the same seasonal shape at a lower level, from 31 tonnes to 26 tonnes. "
            "Rack 5 hours rose from 38 to 56, and Hatch 8 from 22 to 41, whereas the cafe rail dropped from 17 hours to 9. "
            "By Q4 West Press had almost six times South Press’s tonnes, and the extra mill hours sat at Rack 5 rather than the cafe rail."
        ),
    ),
    _writing(
        "w-ac-t2-cider-press",
        "academic",
        "task2",
        "Cider-presses versus electric juicers only",
        "Some people think governments should fund cider-presses. Others think electric juicers are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed beam left on West Press is both a waste and a food problem. For example, a presser who "
            "finishes at 04:40 still has nowhere to log a mill if the only offer is a distant electric juicer queue. "
            "Supporters of juicers say a press is a copper photograph. Supporters of presses say form CP-7, a mill stone, "
            "and an eleven-day survey keep juice in Rack 5. "
            "I think governments should fund both, but the press must be a published mill, not a Sunday selfie. "
            "In conclusion, a juicer without a press still leaves the juice unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-cider-press",
        "general",
        "task1",
        "Jammed cider-press beam",
        "The beam at your cider-press is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the press",
            "explain how it affects the night mill",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed beam at West Press. "
            "The beam has been seized since Tuesday, and a website scan after 20:00 was refused. I finish a dawn "
            "mill at 04:40 and now have nowhere to leave a wet log. "
            "Please send a crew to free the beam, issue form CP-7 at Hatch 8, and keep the Tuesday mill. "
            "Yours faithfully, Keiko"
        ),
    ),
    _writing(
        "w-ac-t1-osier-holt",
        "academic",
        "task1",
        "Osier harvest and soak hours",
        "The chart and table below show osier harvest by holt in 2024 and soak hours at South Holt in 2018 and 2024.",
        T1_AC_INSTRUCTION,
        visual={
            "id": "osier-holt-combo",
            "kind": "combo",
            "title": "Osier harvest and soak hours, South Holt",
            "panels": [
                {
                    "id": "osier-holt-harvest",
                    "kind": "pie",
                    "title": "Osier harvest by holt, 2024",
                    "x_key": "holt",
                    "series": [{"key": "Percent", "label": "Percent", "color": TEAL}],
                    "rows": [
                        {"holt": "South Holt", "Percent": 48},
                        {"holt": "East Holt", "Percent": 24},
                        {"holt": "North Holt", "Percent": 16},
                        {"holt": "West Holt", "Percent": 12},
                    ],
                },
                {
                    "id": "osier-holt-soaks",
                    "kind": "table",
                    "title": "Soak hours at South Holt",
                    "x_key": "site",
                    "series": [
                        {"key": "y2018", "label": "2018", "color": TEAL},
                        {"key": "y2024", "label": "2024", "color": GOLD},
                    ],
                    "rows": [
                        {"site": "Bed 4", "y2018": 33, "y2024": 51},
                        {"site": "Hatch 5", "y2018": 18, "y2024": 36},
                        {"site": "Cafe rail", "y2018": 22, "y2024": 8},
                        {"site": "Watch hut", "y2018": 11, "y2024": 20},
                    ],
                },
            ],
        },
        model_answer=(
            "The pie chart and table compare osier harvest by holt in 2024 and soak hours at South Holt "
            "in 2018 and 2024. Overall, South Holt held 48 percent of the harvest, while West Holt stayed smallest, "
            "and soak hours rose at Bed 4 and Hatch 5 as cafe-rail hours fell.\n\n"
            "South Holt accounted for 48 percent of rods, twice East Holt at 24 percent, with North Holt at 16 percent "
            "and West Holt at 12 percent. Bed 4 hours rose from 33 to 51, and Hatch 5 from 18 to 36, whereas the cafe rail "
            "dropped from 22 hours to 8. By 2024 South Holt still held four times West Holt’s share, and the extra soak hours "
            "sat at Bed 4 rather than the cafe rail."
        ),
    ),
    _writing(
        "w-ac-t2-osier-holt",
        "academic",
        "task2",
        "Osier-holts versus electric splitters only",
        "Some people think governments should fund osier-holts. Others think electric splitters are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed bed left on South Holt is both a waste and a craft problem. For example, a cutter who "
            "finishes at 07:15 still has nowhere to log a cut if the only offer is a distant electric splitter queue. "
            "Supporters of splitters say a holt is an indigo photograph. Supporters of holts say form OS-6, a withy cleave, "
            "and a twelve-day survey keep rods in Bed 4. "
            "I think governments should fund both, but the holt must be a published cut, not a Sunday selfie. "
            "In conclusion, a splitter without a holt still leaves the withies unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-osier-holt",
        "general",
        "task1",
        "Jammed osier-holt bed",
        "The bed at your osier-holt is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the holt",
            "explain how it affects the night cut",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed bed at South Holt. "
            "The bed has been seized since Friday, and a website scan after 20:00 was refused. I finish a dawn "
            "cut at 07:15 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bed, issue form OS-6 at Hatch 5, and keep the Friday cut. "
            "Yours faithfully, Wanjiru"
        ),
    ),
    _writing(
        "w-ac-t1-lime-kiln",
        "academic",
        "task1",
        "How a lime-kiln takes stone to Chamber 3",
        "The diagram below shows how a lime-kiln takes stone from the hopper to Chamber 3.",
        T1_AC_INSTRUCTION,
        visual={
            "id": "lime-kiln-process",
            "kind": "process",
            "title": "How a lime-kiln takes stone from the hopper to Chamber 3",
            "steps": [
                {"id": "s1", "label": "Charge the hopper"},
                {"id": "s2", "label": "Hold the lining"},
                {"id": "s3", "label": "Light the fire-eye"},
                {"id": "s4", "label": "Draw Chamber 3"},
                {"id": "s5", "label": "Close Hatch 2"},
                {"id": "s6", "label": "Log at the watch hut"},
            ],
        },
        model_answer=(
            "The diagram shows how a lime-kiln takes stone from the hopper to Chamber 3. Overall, the process "
            "moves from charging the hopper to logging the burn at the watch hut, with the draw hole last "
            "among the working stages.\n\n"
            "Stone is first charged into the hopper and held by the lining. The fire-eye is then lit so the "
            "charge can draw. After that, lime is drawn at Chamber 3 and Hatch 2 is closed. The last recorded "
            "step is a log at the watch hut. The sequence is mechanical rather than decorative: each stage "
            "depends on the one before it, and a missing lining stops the kiln from drawing."
        ),
    ),
    _writing(
        "w-ac-t2-lime-kiln",
        "academic",
        "task2",
        "Lime-kilns versus electric crushers only",
        "Some people think governments should fund lime-kilns. Others think electric crushers are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed chamber left on East Quay is both a waste and a harbour problem. For example, a burner who "
            "finishes at 05:05 still has nowhere to log a burn if the only offer is a distant electric crusher queue. "
            "Supporters of crushers say a kiln is an ochre photograph. Supporters of kilns say form LK-2, a draw bar, "
            "and a fifteen-day survey keep lime in Chamber 3. "
            "I think governments should fund both, but the kiln must be a published burn, not a Sunday selfie. "
            "In conclusion, a crusher without a kiln still leaves the lime unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-lime-kiln",
        "general",
        "task1",
        "Jammed lime-kiln chamber",
        "The chamber at your lime-kiln is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the kiln",
            "explain how it affects the night burn",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed chamber at East Quay. "
            "The chamber has been seized since Wednesday, and a website scan after 20:00 was refused. I finish a dawn "
            "burn at 05:05 and now have nowhere to leave a wet log. "
            "Please send a crew to free the chamber, issue form LK-2 at Hatch 2, and keep the Wednesday burn. "
            "Yours faithfully, Saskia"
        ),
    ),
    _writing(
        "w-ac-t1-reed-fen",
        "academic",
        "task1",
        "Reed harvest at three fens",
        "The graph below shows reed harvest in tonnes at three fens from 2018 to 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="reed-fen-harvest-line",
            kind="line",
            title="Reed harvest at three fens, 2018–2024 (tonnes)",
            y_label="Tonnes",
            x_key="year",
            series=[
                {"key": "North", "label": "North Fen", "color": TEAL},
                {"key": "West", "label": "West Fen", "color": GOLD},
                {"key": "Cafe", "label": "Cafe rail", "color": SLATE},
            ],
            rows=[
                {"year": "2018", "North": 41, "West": 19, "Cafe": 12},
                {"year": "2019", "North": 44, "West": 21, "Cafe": 15},
                {"year": "2020", "North": 38, "West": 18, "Cafe": 17},
                {"year": "2021", "North": 33, "West": 16, "Cafe": 20},
                {"year": "2022", "North": 56, "West": 24, "Cafe": 11},
                {"year": "2023", "North": 52, "West": 22, "Cafe": 9},
                {"year": "2024", "North": 64, "West": 26, "Cafe": 7},
            ],
        ),
        model_answer=(
            "The line graph compares reed harvest in tonnes at three fens from 2018 to 2024. Overall, North Fen "
            "produced the most in every year, while the cafe rail stayed smallest after 2021, and 2021 was the quietest "
            "working year at both North and West.\n\n"
            "North Fen rose from 41 tonnes in 2018 to 64 tonnes in 2024, with a dip to 33 tonnes in 2021. "
            "West Fen followed the same shape at a lower level, from 19 tonnes to 26 tonnes. "
            "The cafe rail peaked at 20 tonnes in 2021 and then fell to 7 tonnes. "
            "By 2024 North Fen had more than nine times the cafe rail’s tonnes, whereas 2021 was the only year when the cafe rail briefly overtook West Fen."
        ),
    ),
    _writing(
        "w-ac-t2-reed-fen",
        "academic",
        "task2",
        "Reed-fens versus electric trimmers only",
        "Some people think governments should fund reed-fens. Others think electric trimmers are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed sheaf left on North Fen is both a waste and a harbour problem. For example, a cutter who "
            "finishes at 3:20 still has nowhere to log a cut if the only offer is a distant electric trimmer queue. "
            "Supporters of trimmers say a fen is a russet photograph. Supporters of fens say form RF-9, a reed knife, "
            "and a sixteen-day survey keep reed in Cut 6. "
            "I think governments should fund both, but the fen must be a published cut, not a Sunday selfie. "
            "In conclusion, a trimmer without a fen still leaves the reeds unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-reed-fen",
        "general",
        "task1",
        "Jammed reed-fen sheaf",
        "The sheaf at your reed-fen is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the fen",
            "explain how it affects the night cut",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed sheaf at North Fen. "
            "The sheaf has been seized since Tuesday, and a website scan after 20:00 was refused. I finish a dusk "
            "cut at 3:20 and now have nowhere to leave a wet log. "
            "Please send a crew to free the sheaf, issue form RF-9 at Hatch 7, and keep the Tuesday cut. "
            "Yours faithfully, Bodil"
        ),
    ),
    _writing(
        "w-ac-t1-brick-clamp",
        "academic",
        "task1",
        "Brick harvest at four clamps",
        "The chart below shows brick harvest in tonnes at four clamps in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="brick-clamp-harvest-bar",
            kind="bar",
            title="Brick harvest at four clamps, 2024 (tonnes)",
            y_label="Tonnes",
            x_key="quarter",
            series=[
                {"key": "South", "label": "South Clamp", "color": TEAL},
                {"key": "West", "label": "West Clamp", "color": GOLD},
                {"key": "East", "label": "East Clamp", "color": SLATE},
                {"key": "North", "label": "North Clamp", "color": "#8a4a3a"},
            ],
            rows=[
                {"quarter": "Q1", "South": 68, "West": 29, "East": 17, "North": 10},
                {"quarter": "Q2", "South": 55, "West": 26, "East": 15, "North": 9},
                {"quarter": "Q3", "South": 23, "West": 13, "East": 11, "North": 6},
                {"quarter": "Q4", "South": 49, "West": 25, "East": 16, "North": 8},
            ],
        ),
        model_answer=(
            "The bar chart compares brick harvest in tonnes at four clamps in 2024. Overall, South Clamp produced the most "
            "in every quarter, while North Clamp stayed smallest, and Q3 was the quietest season at every site.\n\n"
            "South Clamp peaked at 68 tonnes in Q1 and still led in Q4 with 49 tonnes, falling to 23 tonnes in Q3. "
            "West Clamp followed the same seasonal shape at a lower level, from 29 tonnes to 13 tonnes. "
            "East Clamp and North Clamp remained the two quietest clamps in every quarter. "
            "By Q4 South Clamp had more than six times North Clamp’s tonnes, whereas Q3 compressed all four clamps into a narrow band between 6 and 23 tonnes."
        ),
    ),
    _writing(
        "w-ac-t2-brick-clamp",
        "academic",
        "task2",
        "Brick-clamps versus electric kilns only",
        "Some people think governments should fund brick-clamps. Others think electric kilns are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed bay left on South Clamp is both a waste and a harbour problem. For example, a setter who "
            "finishes at 8:10 still has nowhere to log a fire if the only offer is a distant electric kiln queue. "
            "Supporters of kilns say a clamp is an umber photograph. Supporters of clamps say form BC-4, a setting bar, "
            "and a seventeen-day survey keep brick in Bay 3. "
            "I think governments should fund both, but the clamp must be a published fire, not a Sunday selfie. "
            "In conclusion, a kiln without a clamp still leaves the bricks unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-brick-clamp",
        "general",
        "task1",
        "Jammed brick-clamp bay",
        "The bay at your brick-clamp is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the clamp",
            "explain how it affects the night fire",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed bay at South Clamp. "
            "The bay has been seized since Thursday, and a website scan after 20:00 was refused. I finish a dawn "
            "fire at 8:10 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bay, issue form BC-4 at Hatch 4, and keep the Thursday fire. "
            "Yours faithfully, Yara"
        ),
    ),
    _writing(
        "w-ac-t1-peat-bog",
        "academic",
        "task1",
        "Peat harvest at West Bog",
        "The table below shows peat harvest in tonnes at West Bog in 2018 and 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="peat-bog-harvest-table",
            kind="table",
            title="Peat harvest at West Bog (tonnes)",
            y_label="Tonnes",
            x_key="site",
            series=[
                {"key": "y2018", "label": "2018", "color": TEAL},
                {"key": "y2024", "label": "2024", "color": GOLD},
            ],
            rows=[
                {"site": "Bank 2", "y2018": 28, "y2024": 47},
                {"site": "Hatch 9", "y2018": 16, "y2024": 34},
                {"site": "Cafe rail", "y2018": 21, "y2024": 7},
                {"site": "Watch hut", "y2018": 10, "y2024": 18},
            ],
        ),
        model_answer=(
            "The table compares peat harvest in tonnes at West Bog in 2018 and 2024. Overall, Bank 2 produced the most "
            "in both years, while the cafe rail was the only site that fell, and 2024 was the stronger working year.\n\n"
            "Bank 2 rose from 28 tonnes in 2018 to 47 tonnes in 2024. Hatch 9 more than doubled, from 16 tonnes to 34 tonnes. "
            "The watch hut also rose, from 10 tonnes to 18 tonnes. "
            "By contrast the cafe rail dropped from 21 tonnes to 7 tonnes. "
            "In 2024 Bank 2 held more than six times the cafe rail’s tonnes, whereas in 2018 the cafe rail had still outproduced Hatch 9."
        ),
    ),
    _writing(
        "w-ac-t2-peat-bog",
        "academic",
        "task2",
        "Peat-bogs versus electric heaters only",
        "Some people think governments should fund peat-bogs. Others think electric heaters are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed bank left on West Bog is both a waste and a harbour problem. For example, a cutter who "
            "finishes at 10:45 still has nowhere to log a cut if the only offer is a distant electric heater queue. "
            "Supporters of heaters say a bog is a tawny photograph. Supporters of bogs say form PB-5, a peat iron, "
            "and a nineteen-day survey keep peat in Bank 2. "
            "I think governments should fund both, but the bog must be a published cut, not a Sunday selfie. "
            "In conclusion, a heater without a bog still leaves the peat unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-peat-bog",
        "general",
        "task1",
        "Jammed peat-bog bank",
        "The bank at your peat-bog is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the bog",
            "explain how it affects the night cut",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed bank at West Bog. "
            "The bank has been seized since Monday, and a website scan after 20:00 was refused. I finish a dusk "
            "cut at 10:45 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bank, issue form PB-5 at Hatch 9, and keep the Monday cut. "
            "Yours faithfully, Eilidh"
        ),
    ),
    _writing(
        "w-ac-t1-charcoal-hearth",
        "academic",
        "task1",
        "How a charcoal-hearth takes wood to Ring 5",
        "The diagram below shows how a charcoal-hearth takes wood from the yard to Ring 5.",
        T1_AC_INSTRUCTION,
        visual={
            "id": "charcoal-hearth-process",
            "kind": "process",
            "title": "How a charcoal-hearth takes wood from the yard to Ring 5",
            "steps": [
                {"id": "s1", "label": "Stack the wood"},
                {"id": "s2", "label": "Cover with turf"},
                {"id": "s3", "label": "Light Ring 5"},
                {"id": "s4", "label": "Draw Hatch 1"},
                {"id": "s5", "label": "Close the hearth gate"},
                {"id": "s6", "label": "Log at the watch hut"},
            ],
        },
        model_answer=(
            "The diagram shows how a charcoal-hearth takes wood from the yard to Ring 5. Overall, the process "
            "moves from stacking the wood to logging the fire at the watch hut, with the hearth gate last "
            "among the working stages.\n\n"
            "Wood is first stacked in the yard and covered with turf. Ring 5 is then lit so the charge can draw. "
            "After that, charcoal is drawn at Hatch 1 and the hearth gate is closed. The last recorded "
            "step is a log at the watch hut. The sequence is mechanical rather than decorative: each stage "
            "depends on the one before it, and a missing turf cover stops the hearth from drawing."
        ),
    ),
    _writing(
        "w-ac-t2-charcoal-hearth",
        "academic",
        "task2",
        "Charcoal-hearths versus gas heaters only",
        "Some people think governments should fund charcoal-hearths. Others think gas heaters are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed ring left on East Hearth is both a waste and a harbour problem. For example, a collier who "
            "finishes at 11:30 still has nowhere to log a fire if the only offer is a distant gas heater queue. "
            "Supporters of heaters say a hearth is a slate photograph. Supporters of hearths say form CH-8, a charcoal rake, "
            "and a twenty-one-day survey keep charcoal in Ring 5. "
            "I think governments should fund both, but the hearth must be a published fire, not a Sunday selfie. "
            "In conclusion, a heater without a hearth still leaves the charcoal unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-charcoal-hearth",
        "general",
        "task1",
        "Jammed charcoal-hearth ring",
        "The ring at your charcoal-hearth is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the hearth",
            "explain how it affects the night fire",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed ring at East Hearth. "
            "The ring has been seized since Saturday, and a website scan after 20:00 was refused. I finish a dawn "
            "fire at 11:30 and now have nowhere to leave a wet log. "
            "Please send a crew to free the ring, issue form CH-8 at Hatch 1, and keep the Saturday fire. "
            "Yours faithfully, Tove"
        ),
    ),
    _writing(
        "w-ac-t1-pilchard-palace",
        "academic",
        "task1",
        "Pilchard store at South Palace",
        "The chart below shows how pilchard mass was stored at South Palace in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="pilchard-palace-store-pie",
            kind="pie",
            title="Pilchard store at South Palace, 2024",
            x_key="site",
            series=[{"key": "Percent", "label": "Percent", "color": TEAL}],
            rows=[
                {"site": "Cell 7", "Percent": 52},
                {"site": "Bulkhead 8", "Percent": 28},
                {"site": "Cafe rail", "Percent": 12},
                {"site": "Lookout porch", "Percent": 8},
            ],
        ),
        model_answer=(
            "The pie chart shows how pilchard mass was stored at South Palace in 2024. Overall, Cell 7 held more than "
            "half of the store, while the cafe rail kept only a small share.\n\n"
            "Cell 7 accounted for 52%, larger than Bulkhead 8 at 28% and far larger than the cafe rail at 12%. "
            "The lookout porch held 8%. Cell 7 therefore stored more pilchard than Bulkhead 8 and the cafe rail combined, "
            "which shows a working cell rather than a gift-shop tin as the main store."
        ),
    ),
    _writing(
        "w-ac-t2-pilchard-palace",
        "academic",
        "task2",
        "Pilchard-palaces versus freezer units only",
        "Some people think governments should fund pilchard-palaces. Others think freezer units are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed bulkhead left on South Palace is both a waste and a harbour problem. For example, a curer who "
            "finishes at 8:55 still has nowhere to log a press if the only offer is a distant freezer queue. "
            "Supporters of freezers say a palace is a crimson photograph. Supporters of palaces say form PP-9, a pilchard press, "
            "and an eighteen-day survey keep pilchard in Cell 7. "
            "I think governments should fund both, but the palace must be a published press, not a Sunday selfie. "
            "In conclusion, a freezer without a palace still leaves the pilchard unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-pilchard-palace",
        "general",
        "task1",
        "Jammed pilchard-palace bulkhead",
        "The bulkhead at your pilchard-palace is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the palace",
            "explain how it affects the night press",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed bulkhead at South Palace. "
            "The bulkhead has been seized since Tuesday, and a website scan after 20:00 was refused. I finish a dawn "
            "press at 8:55 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bulkhead, issue form PP-9 at Bulkhead 8, and keep the Tuesday press. "
            "Yours faithfully, Nerys"
        ),
    ),
    _writing(
        "w-ac-t1-slate-quarry",
        "academic",
        "task1",
        "Slate harvest at four galleries",
        "The chart below shows slate harvest in tonnes at four galleries in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="slate-quarry-harvest-bar",
            kind="bar",
            title="Slate harvest at four galleries, 2024 (tonnes)",
            y_label="Tonnes",
            x_key="quarter",
            series=[
                {"key": "North", "label": "North Gallery", "color": TEAL},
                {"key": "West", "label": "West Gallery", "color": GOLD},
                {"key": "East", "label": "East Gallery", "color": SLATE},
                {"key": "Cafe", "label": "Cafe rail", "color": "#8a4a3a"},
            ],
            rows=[
                {"quarter": "Q1", "North": 71, "West": 31, "East": 19, "Cafe": 11},
                {"quarter": "Q2", "North": 58, "West": 27, "East": 16, "Cafe": 9},
                {"quarter": "Q3", "North": 24, "West": 14, "East": 12, "Cafe": 7},
                {"quarter": "Q4", "North": 51, "West": 26, "East": 17, "Cafe": 8},
            ],
        ),
        model_answer=(
            "The bar chart compares slate harvest in tonnes at four galleries in 2024. Overall, North Gallery produced the most "
            "in every quarter, while the cafe rail stayed smallest, and Q3 was the quietest season at every site.\n\n"
            "North Gallery peaked at 71 tonnes in Q1 and still led in Q4 with 51 tonnes, falling to 24 tonnes in Q3. "
            "West Gallery followed the same seasonal shape at a lower level, from 31 tonnes to 14 tonnes. "
            "East Gallery and the cafe rail remained the two quietest stores in every quarter. "
            "By Q4 North Gallery had more than six times the cafe rail’s tonnes, whereas Q3 compressed all four stores into a narrow band between 7 and 24 tonnes."
        ),
    ),
    _writing(
        "w-ac-t2-slate-quarry",
        "academic",
        "task2",
        "Slate-quarries versus ceramic tiles only",
        "Some people think governments should fund slate-quarries. Others think ceramic tiles are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed adit left on North Gallery is both a waste and a harbour problem. For example, a splitter who "
            "finishes at 2:40 still has nowhere to log a split if the only offer is a distant ceramic-tile queue. "
            "Supporters of tiles say a quarry is a pewter photograph. Supporters of quarries say form SQ-3, a slate chisel, "
            "and a twenty-three-day survey keep slate in Face 6. "
            "I think governments should fund both, but the quarry must be a published split, not a Sunday selfie. "
            "In conclusion, a tile without a quarry still leaves the slate unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-slate-quarry",
        "general",
        "task1",
        "Jammed slate-quarry adit",
        "The adit at your slate-quarry is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the quarry",
            "explain how it affects the night split",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed adit at North Gallery. "
            "The adit has been seized since Friday, and a website scan after 20:00 was refused. I finish a dawn "
            "split at 2:40 and now have nowhere to leave a wet log. "
            "Please send a crew to free the adit, issue form SQ-3 at Adit 4, and keep the Friday split. "
            "Yours faithfully, Iorwerth"
        ),
    ),
    _writing(
        "w-ac-t1-tin-stream",
        "academic",
        "task1",
        "Tin recovered at three leats",
        "The table below shows tin recovered in kilograms at three leats in 2024.",
        T1_AC_INSTRUCTION,
        visual=_visual(
            vid="tin-stream-recovery-table",
            kind="table",
            title="Tin recovered at three leats, 2024 (kilograms)",
            y_label="Kilograms",
            x_key="leat",
            series=[
                {"key": "Spring", "label": "Spring", "color": TEAL},
                {"key": "Summer", "label": "Summer", "color": GOLD},
                {"key": "Autumn", "label": "Autumn", "color": SLATE},
                {"key": "Winter", "label": "Winter", "color": "#8a4a3a"},
            ],
            rows=[
                {"leat": "Sett 9", "Spring": 74, "Summer": 61, "Autumn": 28, "Winter": 55},
                {"leat": "Sluice 2", "Spring": 33, "Summer": 29, "Autumn": 18, "Winter": 31},
                {"leat": "Cafe rail", "Spring": 9, "Summer": 7, "Autumn": 4, "Winter": 6},
            ],
        ),
        model_answer=(
            "The table compares tin recovered in kilograms at three leats in 2024. Overall, Sett 9 recovered the most "
            "in every season, the cafe rail stayed smallest, and autumn was the quietest season at every leat.\n\n"
            "Sett 9 peaked at 74 kilograms in spring and still led in winter with 55 kilograms, falling to 28 kilograms in autumn. "
            "Sluice 2 followed the same seasonal shape at a lower level, from 33 kilograms to 18 kilograms. "
            "The cafe rail remained the quietest store in every season. "
            "By winter Sett 9 had more than nine times the cafe rail’s kilograms, whereas autumn compressed all three leats into a narrow band between 4 and 28 kilograms."
        ),
    ),
    _writing(
        "w-ac-t2-tin-stream",
        "academic",
        "task2",
        "Tin-streams versus plastic pans only",
        "Some people think governments should fund tin-streams. Others think plastic pans are enough. Discuss both views and give your opinion.",
        T2_INSTRUCTION,
        model_answer=(
            "A jammed sluice left on East Leat is both a waste and a harbour problem. For example, a streamer who "
            "finishes at 6:15 still has nowhere to log a wash if the only offer is a distant plastic-pan queue. "
            "Supporters of pans say a stream is an amber photograph. Supporters of streams say form TS-4, a tin shovel, "
            "and a nineteen-day survey keep tin in Sett 9. "
            "I think governments should fund both, but the stream must be a published wash, not a Sunday selfie. "
            "In conclusion, a pan without a stream still leaves the tin unkept after a freeze."
        ),
    ),
    _writing(
        "w-gt-t1-tin-stream",
        "general",
        "task1",
        "Jammed tin-stream sluice",
        "The sluice at your tin-stream is jammed and the desk will not accept an online scan. Write a letter to the harbour office.",
        bullets=[
            "describe the problem with the stream",
            "explain how it affects the night wash",
            "say what you want the office to do",
        ],
        bullet_lead="In your letter:",
        model_answer=(
            "Dear Sir or Madam, I am writing about a jammed sluice at East Leat. "
            "The sluice has been seized since Wednesday, and a website scan after 20:00 was refused. I finish a dawn "
            "stream at 6:15 and now have nowhere to leave a wet log. "
            "Please send a crew to free the sluice, issue form TS-4 at Sluice 2, and keep the Wednesday stream. "
            "Yours faithfully, Gwenael"
        ),
    ),
]


def _pack(
    part1_topic: str,
    part1_qs: list[str],
    part2_topic: str,
    part2_bullets: list[str],
    part2_explain: str,
    part3_qs: list[str],
    part3_lead: str,
    extra_part1: list[tuple[str, list[str]]] | None = None,
) -> dict[str, Any]:
    pack = {
        "part1": {"topic": part1_topic, "examiner": SPEAK_P1_EXAMINER, "questions": part1_qs},
        "part2": {
            "topic": part2_topic,
            "examiner": SPEAK_P2_EXAMINER,
            "bullets": part2_bullets,
            "explain": part2_explain,
        },
        "part3": {
            "examiner": part3_lead,
            "questions": part3_qs,
        },
    }
    extras = extra_part1 or [
        ("Let's talk about your daily routine.", [
            "What time do you usually get up?",
            "Is your weekday different from your weekend?",
            "Do you prefer mornings or evenings?",
        ]),
        ("Let's talk about friends.", [
            "How often do you see your friends?",
            "What do you usually do together?",
            "Have your friendships changed since childhood?",
        ]),
    ]
    pack["part1_topics"] = [
        {"topic": part1_topic, "examiner": SPEAK_P1_EXAMINER, "questions": part1_qs},
        *[{"topic": topic, "examiner": SPEAK_P1_EXAMINER, "questions": questions} for topic, questions in extras],
    ]
    return pack


CURATED_SPEAKING: list[dict[str, Any]] = [
    _speaking(
        "s-hometown-skill",
        "Hometown / learning a skill",
        _pack(
            "Let's talk about your hometown.",
            [
                "Where is your hometown?",
                "What do you like most about living there?",
                "Has your hometown changed much in recent years?",
                "Would you like to continue living there in the future?",
            ],
            "Describe a skill you would like to learn.",
            ["what the skill is", "why you want to learn it", "how you would learn it"],
            "how this skill would help you",
            [
                "Do you think schools should spend more time teaching practical skills? Why or why not?",
                "What skills do you think will be most useful in the future?",
                "Is it better to learn a new skill from a teacher or by yourself?",
                "Some people say we should keep learning throughout our lives. Do you agree?",
            ],
            "We've been talking about learning a skill, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-freetime-place",
        "Free time / a place to visit",
        _pack(
            "Let's talk about what you do in your free time.",
            [
                "What do you usually do in your free time?",
                "Did you have the same hobbies when you were a child?",
                "Do you prefer to spend free time alone or with other people?",
                "Is there a new hobby you would like to try?",
            ],
            "Describe a place you would like to visit.",
            ["where it is", "how you would get there", "what you would do there"],
            "why you would like to visit this place",
            [
                "Why do you think people enjoy travelling to other countries?",
                "What are the advantages and disadvantages of tourism for a local area?",
                "Do you think it is better to travel independently or on an organised tour?",
                "How might travel change in the next twenty years?",
            ],
            "We've been talking about a place you would like to visit, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-work-helper",
        "Work or study / a helpful person",
        _pack(
            "Let's talk about your work or studies.",
            [
                "Do you work or are you a student?",
                "What do you enjoy most about that?",
                "What is the most difficult part of your work or studies?",
                "What would you like to do in the future?",
            ],
            "Describe a person who has helped you in an important way.",
            ["who this person is", "how they helped you", "when this happened"],
            "why this help was important to you",
            [
                "Do you think people are less willing to help others than in the past?",
                "Should helping others be taught in schools?",
                "What are the advantages of volunteering in the community?",
                "Some people prefer to solve problems alone. Is that a good approach?",
            ],
            "We've been talking about a person who helped you, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-news-book",
        "Daily news / an interesting book",
        _pack(
            "Let's talk about news and the media.",
            [
                "How do you usually get the news?",
                "Do you prefer reading the news or watching it?",
                "Is there too much news in daily life?",
                "Did you follow the news when you were younger?",
            ],
            "Describe a book that you found interesting.",
            ["what the book was", "when you read it", "what it was about"],
            "why you found it interesting",
            [
                "Do you think people read less than they used to? Why?",
                "Should children be encouraged to read more paper books than screens?",
                "What makes a book become a classic?",
                "How might reading habits change in the next twenty years?",
            ],
            "We've been talking about a book you found interesting, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-food-meal",
        "Food / a memorable meal",
        _pack(
            "Let's talk about food and cooking.",
            [
                "What kinds of food do you like to eat?",
                "Do you prefer eating at home or in a restaurant?",
                "Did you help with cooking when you were a child?",
                "Is there a dish you would like to learn to cook?",
            ],
            "Describe a memorable meal you have had.",
            ["where you had it", "who you were with", "what you ate"],
            "why this meal was memorable",
            [
                "Why do you think people enjoy eating together?",
                "Has the way people eat changed in your country?",
                "Should schools teach children how to cook?",
                "What are the advantages and disadvantages of eating in restaurants?",
            ],
            "We've been talking about a meal you remember, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-home-neighbour",
        "Where you live / a neighbour",
        _pack(
            "Let's talk about your home.",
            [
                "Do you live in a house or an apartment?",
                "What is your favourite room, and why?",
                "Would you like to change anything about your home?",
                "Do you prefer living in a quiet or a busy area?",
            ],
            "Describe a neighbour you know.",
            ["who they are", "how you know them", "what they are like"],
            "how you feel about having this person as a neighbour",
            [
                "Do you think it is important to know your neighbours?",
                "How have neighbourhoods changed compared with the past?",
                "What makes a community a good place to live?",
                "Should cities design more shared spaces for residents?",
            ],
            "We've been talking about neighbours, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-sport-event",
        "Sport / a public event",
        _pack(
            "Let's talk about sport and exercise.",
            [
                "Do you play any sports?",
                "How often do you exercise?",
                "Did you do sport at school?",
                "Is there a sport you would like to try?",
            ],
            "Describe a public event you attended.",
            ["what the event was", "where it was", "who you went with"],
            "why you remember this event",
            [
                "Why do people enjoy large public events?",
                "Should governments spend money on sports facilities?",
                "Do you think watching sport is as valuable as playing it?",
                "How might big events affect a local area?",
            ],
            "We've been talking about a public event, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-weather-season",
        "Weather / a season you like",
        _pack(
            "Let's talk about the weather.",
            [
                "What is the weather like where you live?",
                "Do you prefer hot weather or cold weather?",
                "Does the weather affect your mood?",
                "What do you like to do on a rainy day?",
            ],
            "Describe a season you enjoy.",
            ["which season it is", "what the weather is like", "what you usually do then"],
            "why you enjoy this season",
            [
                "How does weather affect the way people live in your country?",
                "Do you think people worry more about climate than in the past?",
                "Should individuals or governments do more to protect the environment?",
                "How might daily life change if summers become much hotter?",
            ],
            "We've been talking about seasons and weather, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-travel-language",
        "Travel / a language you want to learn",
        _pack(
            "Let's talk about travel.",
            [
                "Do you like travelling?",
                "What kind of places do you like to visit?",
                "Did you travel much when you were a child?",
                "Is there a country you would like to visit?",
            ],
            "Describe a language you would like to learn.",
            ["what the language is", "why you want to learn it", "how you would learn it"],
            "how this language would be useful to you",
            [
                "Why do people learn languages other than English?",
                "Should schools teach more than one foreign language?",
                "How has travel changed the way people use languages?",
                "Will translation apps make language learning less important?",
            ],
            "We've been talking about languages, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-work-college",
        "Work or college / a course you took",
        _pack(
            "Let's talk about work or college.",
            [
                "Do you work, or are you studying at the moment?",
                "What do you like most about that?",
                "Would you like to change what you do in the future?",
                "Is it easy to find training where you live?",
            ],
            "Describe a course or training programme you have taken.",
            ["what it was", "where you took it", "what you had to do"],
            "why this course was useful to you",
            [
                "Do you think apprenticeships are more useful than university degrees?",
                "Should employers pay for adult training?",
                "What makes a training course successful?",
                "How might work-based learning change in the next twenty years?",
            ],
            "We've been talking about a course you took, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-harbour-shift",
        "Transport / a journey at night",
        _pack(
            "Let's talk about how you travel.",
            [
                "How do you usually get to work or college?",
                "Do you ever travel late at night?",
                "Is public transport reliable where you live?",
                "Would you rather walk, cycle, or take a bus?",
            ],
            "Describe a journey you made at night.",
            ["where you were going", "how you travelled", "who you were with"],
            "why you remember this journey",
            [
                "Should cities run night buses even when they lose money?",
                "What problems do shift workers face when the last train has gone?",
                "Do tourist services help or harm people who live in a harbour city?",
                "How might night travel change in the next twenty years?",
            ],
            "We've been talking about a night journey, and I'd like to discuss with you one or two more general questions related to this.",
        ),
    ),
    _speaking(
        "s-museum-talk",
        "Museums / a talk you attended",
        _pack(
            "Let's talk about museums and galleries.",
            [
                "Do you enjoy visiting museums?",
                "Did you go to museums when you were a child?",
                "What kind of exhibition would you like to see?",
                "Are museums free where you live?",
            ],
            "Describe a talk or exhibition you attended.",
            ["what it was about", "where it was", "who you went with"],
            "why you remember this talk or exhibition",
            [
                "Should cities spend public money on galleries as well as flood gates?",
                "What makes a museum visit useful rather than just a photograph?",
                "Do evening talks help people who work during the day?",
                "How might museums change if more tickets move online?",
            ],
            "We've been talking about a talk you attended, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about evenings out.", [
                    "What do you usually do on a weekday evening?",
                    "Do you prefer a talk, a meal, or a walk?",
                    "Is it easy to book tickets where you live?",
                ]),
                ("Let's talk about public buildings.", [
                    "Is there a gallery or hall near your home?",
                    "Do you think old buildings should be reused?",
                    "What makes a public building welcoming?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-neighbour-help",
        "Neighbours / a time you helped someone",
        _pack(
            "Let's talk about your neighbours.",
            [
                "Do you know the people who live near you?",
                "How often do you speak to your neighbours?",
                "Is it easy to ask a neighbour for help where you live?",
                "Would you like to know your neighbours better?",
            ],
            "Describe a time you helped a neighbour or someone in your community.",
            ["who the person was", "what help they needed", "what you did"],
            "why this help mattered",
            [
                "Should neighbours be expected to help each other, or is that a job for the council?",
                "What makes a community kitchen useful rather than a Saturday photograph?",
                "Do evening services help people who finish a shift after the last bus?",
                "How might neighbours stay in touch if more tickets and forms move online?",
            ],
            "We've been talking about helping a neighbour, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about your street.", [
                    "Is your street quiet or busy?",
                    "Where do people walk to the shops or the bus?",
                    "Has your street changed in recent years?",
                ]),
                ("Let's talk about asking for help.", [
                    "Do you find it easy to ask for help?",
                    "When did you last help someone you do not know well?",
                    "Is it easier to help in person or by message?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-night-bus-wait",
        "Transport / a time you waited after dark",
        _pack(
            "Let's talk about travelling after dark.",
            [
                "Do you often travel after it gets dark?",
                "Is the last bus or train reliable where you live?",
                "Do you prefer to walk or wait at a stop at night?",
                "Has night travel changed in your town in recent years?",
            ],
            "Describe a time you waited for a bus or train after dark.",
            ["where you were going", "how long you waited", "what the stop was like"],
            "how you felt about that wait",
            [
                "Should cities light the last 80 metres to a door, or only the tourist street?",
                "What makes a night bus useful rather than a festival photograph?",
                "Do night nurseries help people who finish a shift after the last bus?",
                "How might night travel change if more tickets move online?",
            ],
            "We've been talking about waiting after dark, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about street lighting.", [
                    "Are the streets near your home well lit?",
                    "Do you notice when a lamp is out?",
                    "Who should fix a dark bus stop?",
                ]),
                ("Let's talk about shift work.", [
                    "Do you know anyone who works at night?",
                    "Is it easy to get food after 22:00 where you live?",
                    "Should cities plan services for night workers?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-heat-shade",
        "Weather / a place with shade",
        _pack(
            "Let's talk about hot weather.",
            [
                "Is it often hot where you live?",
                "What do you do when the afternoon is too hot?",
                "Are there trees or shade on your street?",
                "Has summer weather changed in recent years?",
            ],
            "Describe a place you go when you need shade or cool air.",
            ["where it is", "when you go there", "what you do there"],
            "why this place feels cooler than the street",
            [
                "Should cities plant trees on hot streets, or only paint cool roofs?",
                "Who should water a new tree in the first three years?",
                "Do heatwaves change how people travel to work?",
                "How might daily life change if nights stay warm?",
            ],
            "We've been talking about finding shade, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about parks.", [
                    "Is there a park near your home?",
                    "What do people do there on a hot day?",
                    "Should parks stay open after dark?",
                ]),
                ("Let's talk about staying indoors.", [
                    "Do you prefer to stay in when it is hot?",
                    "How do you keep a room cooler?",
                    "Is it easy to sleep during a heatwave where you live?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-rain-garden",
        "Environment / a planted street",
        _pack(
            "Let's talk about plants in your street.",
            [
                "Are there trees or planted beds near your home?",
                "Who looks after them?",
                "Do you notice when a pit is dry?",
                "Has your street changed after heavy rain in recent years?",
            ],
            "Describe a planted place in your town that is meant to handle rain or heat.",
            ["where it is", "what it looks like", "how people use it"],
            "whether you think it actually works",
            [
                "Should cities build rain gardens, or only paint drains and roofs?",
                "Who should water a new shade tree in the first three years?",
                "Do flooded kerbs change how people wait for a bus?",
                "How might streets change if storms become more common?",
            ],
            "We've been talking about planted streets, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about rain.", [
                    "Does it rain a lot where you live?",
                    "What do you do when a street floods?",
                    "Should cities warn people before a cloudburst?",
                ]),
                ("Let's talk about local councils.", [
                    "Is it easy to report a blocked drain where you live?",
                    "Do you think councils listen to residents?",
                    "Who should clean a planted bed — residents or the city?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-mist-kiosk",
        "Travel / a hot place you wait",
        _pack(
            "Let's talk about waiting for transport.",
            [
                "How do you usually travel to work or class?",
                "Is there shade at your nearest stop?",
                "What do you do when a stop is too hot?",
                "Has summer waiting changed in recent years?",
            ],
            "Describe a place you wait that is often too hot.",
            ["where it is", "when you wait there", "what you do while you wait"],
            "whether anything has been done to make it cooler",
            [
                "Should cities fund mist kiosks at stops, or only plant trees?",
                "Who should inspect a spray ring every week?",
                "Do heatwaves change how people wait for a bus?",
                "How might daily travel change if nights stay warm?",
            ],
            "We've been talking about waiting in the heat, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about buses.", [
                    "Do you use buses where you live?",
                    "Are they reliable in hot weather?",
                    "Should cities publish waiting times at every stop?",
                ]),
                ("Let's talk about shade.", [
                    "Is it easy to find shade on your street?",
                    "Do you carry water when you go out?",
                    "Who should pay for a shade sail at a stop?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-night-locker",
        "Travel / something you leave overnight",
        _pack(
            "Let's talk about leaving things at work.",
            [
                "Do you leave a bag or helmet anywhere during the day?",
                "Is it easy to store things at a station?",
                "What would you do if a locker was jammed?",
                "Has storage at stops changed in recent years?",
            ],
            "Describe something you need to leave in a safe place overnight.",
            ["what it is", "where you leave it", "how you keep it safe"],
            "whether the place is good enough after dark",
            [
                "Should cities fund night lockers for shift workers, or only bike lanes?",
                "Who should issue a locker code — a hospital desk or a depot?",
                "Do theft fears change how people cycle at night?",
                "How might travel change if lockers stay closed after 16:00?",
            ],
            "We've been talking about leaving things overnight, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about cycling.", [
                    "Do you cycle where you live?",
                    "Is it easy to park a bike after dark?",
                    "Should cities publish locker maps?",
                ]),
                ("Let's talk about work kit.", [
                    "What do people take to a night shift?",
                    "Is it safe to leave a helmet on a fence?",
                    "Who should pay for a workplace locker?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-community-fridge",
        "Food / something you share with neighbours",
        _pack(
            "Let's talk about sharing food.",
            [
                "Do you share leftover food where you live?",
                "Is it easy to find a community fridge?",
                "What would you do if a fridge latch was jammed?",
                "Has food sharing changed in recent years?",
            ],
            "Describe something you have shared with a neighbour.",
            ["what it was", "who you shared it with", "how you kept it safe"],
            "whether sharing food is easy after work",
            [
                "Should cities fund community fridges, or only food banks?",
                "Who should issue a fridge key — a bakery desk or a council hatch?",
                "Do waste fears change how people share leftover food?",
                "How might neighbourhoods change if fridges stay closed after 17:00?",
            ],
            "We've been talking about sharing food, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about bakeries.", [
                    "Do you buy bread where you live?",
                    "Is leftover bread thrown away after closing?",
                    "Should cities publish fridge maps?",
                ]),
                ("Let's talk about leftovers.", [
                    "What do people do with leftover meals?",
                    "Is it safe to leave food on a porch?",
                    "Who should pay for a community fridge?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-repair-cafe",
        "Objects / something you repaired",
        _pack(
            "Let's talk about repairing things.",
            [
                "Do you repair broken things where you live?",
                "Is it easy to find a repair café?",
                "What would you do if a vice was jammed?",
                "Has repairing things changed in recent years?",
            ],
            "Describe something you have repaired or wanted to repair.",
            ["what it was", "how you tried to fix it", "who helped you"],
            "whether repairing things is easy after work",
            [
                "Should cities fund repair cafés, or only new-buy vouchers?",
                "Who should issue a tool key — a loft desk or a council hatch?",
                "Do waste fears change how people repair everyday objects?",
                "How might neighbourhoods change if lofts stay closed after 08:50?",
            ],
            "We've been talking about repairing things, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about tools.", [
                    "Do you keep tools at home?",
                    "Is it easy to borrow a tool from a neighbour?",
                    "Should cities publish repair-café maps?",
                ]),
                ("Let's talk about waste.", [
                    "What do people do with a broken lamp?",
                    "Is it safe to leave tools on a porch?",
                    "Who should pay for a public vice?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-cargo-hub",
        "Transport / something you moved on a bike",
        _pack(
            "Let's talk about carrying things.",
            [
                "Do you carry shopping or tools on a bike?",
                "Is it easy to find a cargo-bike hub?",
                "What would you do if a hitch was jammed?",
                "Has local delivery changed in recent years?",
            ],
            "Describe something you have moved without a car.",
            ["what it was", "how you moved it", "who helped you"],
            "whether moving things without a van is easy after work",
            [
                "Should cities fund cargo-bike hubs, or only van vouchers?",
                "Who should issue a hitch key — a yard desk or a council hatch?",
                "Do traffic fears change how people move crates after dark?",
                "How might neighbourhoods change if yards stay closed after 07:15?",
            ],
            "We've been talking about moving things without a car, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about bikes.", [
                    "Do you cycle where you live?",
                    "Is it easy to borrow a cargo bike?",
                    "Should cities publish hub maps?",
                ]),
                ("Let's talk about deliveries.", [
                    "How do shops deliver near you?",
                    "Is a van always necessary for a crate?",
                    "Who should pay for a public hitch?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-wash-house",
        "Home / something you washed",
        _pack(
            "Let's talk about washing clothes.",
            [
                "Do you wash clothes where you live?",
                "Is it easy to find a community wash-house?",
                "What would you do if a dryer was jammed?",
                "Has laundry changed in recent years?",
            ],
            "Describe something you have washed or wanted to wash away from home.",
            ["what it was", "where you washed it", "who helped you"],
            "whether washing things away from home is easy after work",
            [
                "Should cities fund community wash-houses, or only home machines?",
                "Who should issue a dryer card — a stack desk or a council window?",
                "Do cost fears change how people wash after dark?",
                "How might neighbourhoods change if stacks stay closed after 05:45?",
            ],
            "We've been talking about washing clothes, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about laundry.", [
                    "Do you use a machine at home?",
                    "Is it easy to dry clothes in a small flat?",
                    "Should cities publish wash-house maps?",
                ]),
                ("Let's talk about shared spaces.", [
                    "What shared rooms exist on your street?",
                    "Is it safe to leave a bag in a wash-house?",
                    "Who should pay for a public dryer?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-night-kiln",
        "Art / something you fired or made",
        _pack(
            "Let's talk about making things with clay.",
            [
                "Do you make things with clay where you live?",
                "Is it easy to find a night kiln?",
                "What would you do if a glaze was jammed?",
                "Has pottery changed in recent years?",
            ],
            "Describe something you have made or wanted to fire away from home.",
            ["what it was", "where you fired it", "who helped you"],
            "whether firing things away from home is easy after work",
            [
                "Should cities fund night kilns, or only home ovens?",
                "Who should issue a glaze card — a studio desk or a council hatch?",
                "Do cost fears change how people fire pots after dark?",
                "How might neighbourhoods change if studios stay closed after 09:20?",
            ],
            "We've been talking about making things with clay, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about crafts.", [
                    "Do you make things with your hands?",
                    "Is it easy to dry clay in a small flat?",
                    "Should cities publish kiln maps?",
                ]),
                ("Let's talk about shared studios.", [
                    "What shared rooms exist near you?",
                    "Is it safe to leave a pot in a kiln?",
                    "Who should pay for a public kiln?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-night-dome",
        "Science / something you watched in the sky",
        _pack(
            "Let's talk about looking at the night sky.",
            [
                "Do you look at stars where you live?",
                "Is it easy to find a night observatory?",
                "What would you do if a lens was jammed?",
                "Has stargazing changed in recent years?",
            ],
            "Describe something you have watched in the sky away from home.",
            ["what it was", "where you watched it", "who helped you"],
            "whether watching the sky away from home is easy after work",
            [
                "Should cities fund night observatories, or only home binoculars?",
                "Who should issue a lens card — a dome desk or a council hatch?",
                "Do light fears change how people watch the sky after dark?",
                "How might neighbourhoods change if domes stay closed after 10:05?",
            ],
            "We've been talking about looking at the night sky, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about science.", [
                    "Did you like science at school?",
                    "Is it easy to visit a public telescope?",
                    "Should cities publish dome maps?",
                ]),
                ("Let's talk about shared studios.", [
                    "What shared rooms exist near you?",
                    "Is it safe to leave a case in a dome?",
                    "Who should pay for a public telescope?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-glacier-stake",
        "Science / something you measured outdoors",
        _pack(
            "Let's talk about measuring things outdoors.",
            [
                "Do you measure anything outdoors where you live?",
                "Is it easy to visit a field camp?",
                "What would you do if a measuring rod was jammed?",
                "Has outdoor science changed in recent years?",
            ],
            "Describe something you have measured or wanted to measure away from home.",
            ["what it was", "where you measured it", "who helped you"],
            "whether measuring things away from home is easy after work",
            [
                "Should governments fund glacier-field camps, or only satellite photos?",
                "Who should issue a mass-balance card — a camp desk or a city office?",
                "Do cost fears change how people do field science at dawn?",
                "How might labs change if camps stay unread after 06:15?",
            ],
            "We've been talking about measuring things outdoors, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about science.", [
                    "Did you like science at school?",
                    "Is it easy to visit a public field site?",
                    "Should cities publish camp maps?",
                ]),
                ("Let's talk about shared labs.", [
                    "What shared rooms exist near you?",
                    "Is it safe to leave a pack in a field hut?",
                    "Who should pay for a public field camp?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-hand-loom",
        "Work / something you made with cloth",
        _pack(
            "Let's talk about making cloth.",
            [
                "Do you make or mend cloth where you live?",
                "Is it easy to visit a mill?",
                "What would you do if a loom was jammed?",
                "Has making cloth changed in recent years?",
            ],
            "Describe something you have made or wanted to weave away from home.",
            ["what it was", "where you made it", "who helped you"],
            "whether making cloth away from home is easy after work",
            [
                "Should governments fund hand-loom mills, or only factories?",
                "Who should issue a loom card — a mill desk or a city office?",
                "Do cost fears change how people weave at dawn?",
                "How might streets change if mills stay unread after 07:05?",
            ],
            "We've been talking about making cloth, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about crafts.", [
                    "Do you make things with your hands?",
                    "Is it easy to sew in a small flat?",
                    "Should cities publish mill maps?",
                ]),
                ("Let's talk about shared workshops.", [
                    "What shared rooms exist near you?",
                    "Is it safe to leave a warp in a mill?",
                    "Who should pay for a public loom?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-seagrass",
        "The environment / a place of water",
        _pack(
            "Let's talk about the sea.",
            [
                "Do you live near the sea or a river?",
                "Is it easy to visit a meadow or beach?",
                "What would you do if you saw a damaged plant in the water?",
                "Has the coast near you changed in recent years?",
            ],
            "Describe a place of water you have visited or wanted to protect.",
            ["where it was", "what you saw there", "who you went with"],
            "whether that place is easy to keep healthy after busy weekends",
            [
                "Should governments restore seagrass meadows, or only build seawalls?",
                "Who should log a dive — a field scientist or a city office?",
                "Do cost fears change how people protect coasts?",
                "How might harbours change if meadows stay unsurveyed after 6:40?",
            ],
            "We've been talking about the sea, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about plants.", [
                    "Do you grow plants at home?",
                    "Is it easy to keep a plant alive in a small flat?",
                    "Should cities publish meadow maps?",
                ]),
                ("Let's talk about shared coasts.", [
                    "What shared water exists near you?",
                    "Is it safe to leave kit on a raft?",
                    "Who should pay for a public meadow?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-fog-signal",
        "The environment / a place of weather",
        _pack(
            "Let's talk about weather.",
            [
                "Do you live somewhere that gets fog or rain?",
                "Is it easy to travel when the weather is poor?",
                "What would you do if a warning light failed near you?",
                "Has the weather near you changed in recent years?",
            ],
            "Describe a place you have visited where the weather made travel difficult.",
            ["where it was", "what the weather was like", "who you were with"],
            "whether that place is easy to keep safe after busy weekends",
            [
                "Should governments fund fog-signal stations, or only GPS charts?",
                "Who should log a night watch — a keeper or a city office?",
                "Do cost fears change how people protect shipping?",
                "How might harbours change if horns stay uninspected after 4:05?",
            ],
            "We've been talking about weather, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about warnings.", [
                    "Do you notice warning signs when you travel?",
                    "Is it easy to hear a warning in a noisy street?",
                    "Should cities publish fog maps?",
                ]),
                ("Let's talk about shared coasts.", [
                    "What shared water exists near you?",
                    "Is it safe to leave kit on a deck?",
                    "Who should pay for a public horn?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-ice-house",
        "The environment / a place of food",
        _pack(
            "Let's talk about food stores.",
            [
                "Do you keep food cold at home?",
                "Is it easy to store food when the weather is hot?",
                "What would you do if a freezer failed near you?",
                "Has food storage near you changed in recent years?",
            ],
            "Describe a place you have visited where food was stored for later use.",
            ["where it was", "what was stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund ice-houses, or only electric freezers?",
                "Who should log a night cut — a fisher or a city office?",
                "Do cost fears change how people keep food after a freeze?",
                "How might harbours change if houses stay uninspected after 5:10?",
            ],
            "We've been talking about food stores, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about cold weather.", [
                    "Do you like cold weather?",
                    "Is it easy to work outside in winter?",
                    "Should cities publish freeze maps?",
                ]),
                ("Let's talk about shared stores.", [
                    "What shared stores exist near you?",
                    "Is it safe to leave a catch in a public hold?",
                    "Who should pay for a public ice-house?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-rope-walk",
        "The environment / a place of work",
        _pack(
            "Let's talk about traditional work.",
            [
                "Do you know any traditional jobs near you?",
                "Is it easy to keep old skills alive?",
                "What would you do if a local workshop closed?",
                "Has work near you changed in recent years?",
            ],
            "Describe a place you have visited where people made something by hand.",
            ["where it was", "what was made there", "who worked there"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund rope-walks, or only steel cables?",
                "Who should log a night lay — a walker or a city office?",
                "Do cost fears change how people keep harbour skills?",
                "How might harbours change if walks stay uninspected after 6:20?",
            ],
            "We've been talking about traditional work, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about harbours.", [
                    "Do you live near a harbour?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish harbour maps?",
                ]),
                ("Let's talk about handmade goods.", [
                    "What handmade goods exist near you?",
                    "Is it safe to leave tools in a public yard?",
                    "Who should pay for a public rope-walk?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-oyster-bed",
        "The environment / a place of food",
        _pack(
            "Let's talk about seafood.",
            [
                "Do you eat seafood at home?",
                "Is it easy to buy fresh fish near you?",
                "What would you do if a local fish stall closed?",
                "Has food from the sea near you changed in recent years?",
            ],
            "Describe a place you have visited where seafood was gathered or stored.",
            ["where it was", "what was gathered there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund oyster-beds, or only imported frozen packs?",
                "Who should log a night seed — a fisher or a city office?",
                "Do cost fears change how people keep seafood after a freeze?",
                "How might harbours change if beds stay uninspected after 7:15?",
            ],
            "We've been talking about seafood, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coasts.", [
                    "Do you live near the coast?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish coast maps?",
                ]),
                ("Let's talk about shared beds.", [
                    "What shared food stores exist near you?",
                    "Is it safe to leave a catch in a public crate?",
                    "Who should pay for a public oyster-bed?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-salt-pan",
        "The environment / a place of work",
        _pack(
            "Let's talk about salt and food.",
            [
                "Do you use salt when you cook?",
                "Is it easy to buy local food near you?",
                "What would you do if a local food mill closed?",
                "Has food work near you changed in recent years?",
            ],
            "Describe a place you have visited where people made or stored a basic food.",
            ["where it was", "what was made or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund salt-pans, or only imported table packs?",
                "Who should log a night cut — a walker or a city office?",
                "Do cost fears change how people keep basic food after a freeze?",
                "How might harbours change if pans stay uninspected after 8:40?",
            ],
            "We've been talking about salt and food, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working coast?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish work maps?",
                ]),
                ("Let's talk about shared mills.", [
                    "What shared mills exist near you?",
                    "Is it safe to leave tools in a public pan?",
                    "Who should pay for a public salt-pan?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-tide-mill",
        "The environment / a place of work",
        _pack(
            "Let's talk about mills and food.",
            [
                "Do you use flour when you cook?",
                "Is it easy to buy local grain near you?",
                "What would you do if a local mill closed?",
                "Has food work near you changed in recent years?",
            ],
            "Describe a place you have visited where people ground or stored grain.",
            ["where it was", "what was ground or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund tide-mills, or only electric grinders?",
                "Who should log a night grind — a miller or a city office?",
                "Do cost fears change how people keep grain after a freeze?",
                "How might harbours change if mills stay uninspected after 9:25?",
            ],
            "We've been talking about mills and food, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working mill?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish mill maps?",
                ]),
                ("Let's talk about shared grinders.", [
                    "What shared grinders exist near you?",
                    "Is it safe to leave tools in a public mill?",
                    "Who should pay for a public tide-mill?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-oast-house",
        "The environment / a place of work",
        _pack(
            "Let's talk about hops and food.",
            [
                "Do you drink tea or beer at home?",
                "Is it easy to buy local hops or herbs near you?",
                "What would you do if a local food kiln closed?",
                "Has food work near you changed in recent years?",
            ],
            "Describe a place you have visited where people dried or stored a crop.",
            ["where it was", "what was dried or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund oast-houses, or only electric driers?",
                "Who should log a night pick — a picker or a city office?",
                "Do cost fears change how people keep hops after a freeze?",
                "How might harbours change if oasts stay uninspected after 6:50?",
            ],
            "We've been talking about hops and food, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working kiln?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish oast maps?",
                ]),
                ("Let's talk about shared driers.", [
                    "What shared driers exist near you?",
                    "Is it safe to leave tools in a public oast?",
                    "Who should pay for a public oast-house?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-cider-press",
        "The environment / a place of work",
        _pack(
            "Let's talk about apples and food.",
            [
                "Do you drink juice or cider at home?",
                "Is it easy to buy local apples or juice near you?",
                "What would you do if a local food press closed?",
                "Has food work near you changed in recent years?",
            ],
            "Describe a place you have visited where people pressed or stored fruit.",
            ["where it was", "what was pressed or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund cider-presses, or only electric juicers?",
                "Who should log a night mill — a presser or a city office?",
                "Do cost fears change how people keep juice after a freeze?",
                "How might harbours change if presses stay uninspected after 4:40?",
            ],
            "We've been talking about apples and food, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working press?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish press maps?",
                ]),
                ("Let's talk about shared juicers.", [
                    "What shared juicers exist near you?",
                    "Is it safe to leave tools in a public press?",
                    "Who should pay for a public cider-press?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-osier-holt",
        "The environment / a place of work",
        _pack(
            "Let's talk about willow and craft.",
            [
                "Do you use baskets or willow at home?",
                "Is it easy to buy local rods or withies near you?",
                "What would you do if a local osier-holt closed?",
                "Has craft work near you changed in recent years?",
            ],
            "Describe a place you have visited where people cut or stored willow.",
            ["where it was", "what was cut or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund osier-holts, or only electric splitters?",
                "Who should log a night cut — a cutter or a city office?",
                "Do cost fears change how people keep withies after a freeze?",
                "How might harbours change if holts stay uninspected after 7:15?",
            ],
            "We've been talking about willow and craft, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working holt?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish holt maps?",
                ]),
                ("Let's talk about shared splitters.", [
                    "What shared splitters exist near you?",
                    "Is it safe to leave tools in a public holt?",
                    "Who should pay for a public osier-holt?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-lime-kiln",
        "The environment / a place of work",
        _pack(
            "Let's talk about stone and harbours.",
            [
                "Do you notice lime or stone buildings near you?",
                "Is it easy to visit a working quay or kiln near you?",
                "What would you do if a local lime-kiln closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people burned or stored lime.",
            ["where it was", "what was burned or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund lime-kilns, or only electric crushers?",
                "Who should log a night burn — a burner or a city office?",
                "Do cost fears change how people keep lime after a freeze?",
                "How might harbours change if kilns stay uninspected after 5:05?",
            ],
            "We've been talking about stone and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working kiln?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish kiln maps?",
                ]),
                ("Let's talk about shared crushers.", [
                    "What shared crushers exist near you?",
                    "Is it safe to leave tools in a public kiln?",
                    "Who should pay for a public lime-kiln?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-reed-fen",
        "The environment / a place of work",
        _pack(
            "Let's talk about reeds and harbours.",
            [
                "Do you notice reed or thatch buildings near you?",
                "Is it easy to visit a working quay or fen near you?",
                "What would you do if a local reed-fen closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people cut or stored reed.",
            ["where it was", "what was cut or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund reed-fens, or only electric trimmers?",
                "Who should log a night cut — a cutter or a city office?",
                "Do cost fears change how people keep reed after a freeze?",
                "How might harbours change if fens stay uninspected after 3:20?",
            ],
            "We've been talking about reeds and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working fen?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish fen maps?",
                ]),
                ("Let's talk about shared trimmers.", [
                    "What shared trimmers exist near you?",
                    "Is it safe to leave tools in a public fen?",
                    "Who should pay for a public reed-fen?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-brick-clamp",
        "The environment / a place of work",
        _pack(
            "Let's talk about brick and harbours.",
            [
                "Do you notice brick or clamp buildings near you?",
                "Is it easy to visit a working quay or clamp near you?",
                "What would you do if a local brick-clamp closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people fired or stored brick.",
            ["where it was", "what was fired or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund brick-clamps, or only electric kilns?",
                "Who should log a night fire — a setter or a city office?",
                "Do cost fears change how people keep brick after a freeze?",
                "How might harbours change if clamps stay uninspected after 8:10?",
            ],
            "We've been talking about brick and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working clamp?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish clamp maps?",
                ]),
                ("Let's talk about shared kilns.", [
                    "What shared kilns exist near you?",
                    "Is it safe to leave tools in a public clamp?",
                    "Who should pay for a public brick-clamp?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-peat-bog",
        "The environment / a place of work",
        _pack(
            "Let's talk about peat and harbours.",
            [
                "Do you notice peat or bog land near you?",
                "Is it easy to visit a working quay or bog near you?",
                "What would you do if a local peat-bog closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people cut or stored peat.",
            ["where it was", "what was cut or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund peat-bogs, or only electric heaters?",
                "Who should log a night cut — a cutter or a city office?",
                "Do cost fears change how people keep peat after a freeze?",
                "How might harbours change if bogs stay uninspected after 10:45?",
            ],
            "We've been talking about peat and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working bog?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish bog maps?",
                ]),
                ("Let's talk about shared heaters.", [
                    "What shared heaters exist near you?",
                    "Is it safe to leave tools in a public bog?",
                    "Who should pay for a public peat-bog?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-charcoal-hearth",
        "The environment / a place of work",
        _pack(
            "Let's talk about charcoal and harbours.",
            [
                "Do you notice charcoal or hearth work near you?",
                "Is it easy to visit a working quay or hearth near you?",
                "What would you do if a local charcoal-hearth closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people fired or stored charcoal.",
            ["where it was", "what was fired or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund charcoal-hearths, or only gas heaters?",
                "Who should log a night fire — a collier or a city office?",
                "Do cost fears change how people keep charcoal after a freeze?",
                "How might harbours change if hearths stay uninspected after 11:30?",
            ],
            "We've been talking about charcoal and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working hearth?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish hearth maps?",
                ]),
                ("Let's talk about shared heaters.", [
                    "What shared heaters exist near you?",
                    "Is it safe to leave tools in a public hearth?",
                    "Who should pay for a public charcoal-hearth?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-pilchard-palace",
        "The environment / a place of work",
        _pack(
            "Let's talk about pilchards and harbours.",
            [
                "Do you notice pilchard or palace work near you?",
                "Is it easy to visit a working quay or palace near you?",
                "What would you do if a local pilchard-palace closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people pressed or stored pilchard.",
            ["where it was", "what was pressed or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund pilchard-palaces, or only freezer units?",
                "Who should log a night press — a curer or a city office?",
                "Do cost fears change how people keep pilchard after a freeze?",
                "How might harbours change if palaces stay uninspected after 8:55?",
            ],
            "We've been talking about pilchards and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working palace?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish palace maps?",
                ]),
                ("Let's talk about shared stores.", [
                    "What shared stores exist near you?",
                    "Is it safe to leave tools in a public palace?",
                    "Who should pay for a public pilchard-palace?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-slate-quarry",
        "The environment / a place of work",
        _pack(
            "Let's talk about slate and harbours.",
            [
                "Do you notice slate or quarry work near you?",
                "Is it easy to visit a working quay or quarry near you?",
                "What would you do if a local slate-quarry closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people split or stored slate.",
            ["where it was", "what was split or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund slate-quarries, or only ceramic tiles?",
                "Who should log a night split — a splitter or a city office?",
                "Do cost fears change how people keep slate after a freeze?",
                "How might harbours change if quarries stay uninspected after 2:40?",
            ],
            "We've been talking about slate and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working quarry?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish quarry maps?",
                ]),
                ("Let's talk about shared stores.", [
                    "What shared stores exist near you?",
                    "Is it safe to leave tools in a public quarry?",
                    "Who should pay for a public slate-quarry?",
                ]),
            ],
        ),
    ),
    _speaking(
        "s-tin-stream",
        "The environment / a place of work",
        _pack(
            "Let's talk about tin and harbours.",
            [
                "Do you notice tin or stream work near you?",
                "Is it easy to visit a working quay or leat near you?",
                "What would you do if a local tin-stream closed?",
                "Has harbour work near you changed in recent years?",
            ],
            "Describe a place you have visited where people streamed or stored tin.",
            ["where it was", "what was streamed or stored there", "who used it"],
            "whether that place is easy to keep useful after busy weekends",
            [
                "Should governments fund tin-streams, or only plastic pans?",
                "Who should log a night wash — a streamer or a city office?",
                "Do cost fears change how people keep tin after a freeze?",
                "How might harbours change if streams stay uninspected after 6:15?",
            ],
            "We've been talking about tin and harbours, and I'd like to discuss with you one or two more general questions related to this.",
            extra_part1=[
                ("Let's talk about coastal work.", [
                    "Do you live near a working leat?",
                    "Is it easy to visit a working quay?",
                    "Should cities publish stream maps?",
                ]),
                ("Let's talk about shared stores.", [
                    "What shared stores exist near you?",
                    "Is it safe to leave tools in a public leat?",
                    "Who should pay for a public tin-stream?",
                ]),
            ],
        ),
    ),
]


def all_curated() -> list[dict[str, Any]]:
    return [*CURATED_WRITING, *CURATED_SPEAKING]
