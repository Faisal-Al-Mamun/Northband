"""Gold essays for quote integrity and live band calibration."""

from __future__ import annotations

from typing import Any

# Human practice labels are approximate examiner-style bands, not official scores.
GOLD_WRITING: list[dict[str, Any]] = [
    {
        "id": "t2-mid-6",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people believe unpaid community service should be compulsory in high school. To what extent do you agree or disagree?",
        "essay": (
            "Many students already have a heavy workload, so making community service compulsory may cause stress. "
            "However, I agree that some structured volunteering would help teenagers understand society. "
            "For example, helping in a local library teaches responsibility and communication. "
            "If schools keep the hours reasonable, the benefits can outweigh the pressure. "
            "In conclusion, a limited community programme should be part of high school, but it must not replace academic study."
        ),
        "human_overall": 6.0,
        "human_criteria": {
            "task_response": 6.0,
            "coherence": 6.0,
            "lexical": 6.0,
            "grammar": 6.0,
        },
        "must_quotes": ["making community service compulsory", "helping in a local library"],
    },
    {
        "id": "t2-low-5",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think universities should provide graduates with the knowledge and skills needed in the workplace. Others think the true function of a university is to give access to knowledge for its own sake. Discuss both views and give your opinion.",
        "essay": (
            "University is important for job. Some people say student need skill for work like computer and speaking. "
            "Other people say knowledge is for knowing things. I think both is needed because if you have only knowledge you cannot get job. "
            "Also if you only work skill you don't understand life. So university should teach job and knowledge."
        ),
        "human_overall": 5.0,
        "human_criteria": {
            "task_response": 5.0,
            "coherence": 5.0,
            "lexical": 5.0,
            "grammar": 4.5,
        },
        "must_quotes": ["University is important for job", "both is needed"],
    },
    {
        "id": "t2-high-7",
        "module": "academic",
        "task": "task2",
        "prompt": "In many countries, people are living longer. What problems does this cause and what measures could address them?",
        "essay": (
            "Rising life expectancy is a social achievement, yet it places pressure on pensions, hospitals, and family carers. "
            "When a larger share of the population is retired, governments must fund benefits from a smaller working base. "
            "Health systems also face more chronic illness, which is costly to treat. "
            "One response is to raise the retirement age gradually while expanding preventive care. "
            "Families can be supported with respite services so unpaid carers are not exhausted. "
            "In conclusion, longevity creates fiscal and medical strain, but staged pension reform and community care can reduce the burden."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["Rising life expectancy is a social achievement", "staged pension reform"],
    },
    {
        "id": "gt-t1-letter",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You stayed in a hotel and had problems with the room and service. Write a letter to the manager. "
            "In your letter: describe the problems, explain how they affected your stay, and say what you would like the manager to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about my stay at your hotel from 3 to 5 May. "
            "The air conditioning in room 214 did not work, and breakfast was served cold on both mornings. "
            "As a result I slept poorly and started each day tired before meetings. "
            "I would like a partial refund and an explanation of how you will prevent this. Yours faithfully, A. Rahman"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.0,
            "grammar": 6.5,
        },
        "must_quotes": ["air conditioning in room 214", "partial refund"],
    },
    {
        "id": "ac-t1-short",
        "module": "academic",
        "task": "task1",
        "prompt": "The chart shows household ownership in England and Wales between 1918 and 2011. Summarise the information by selecting and reporting the main features.",
        "essay": (
            "The chart shows ownership and renting. Ownership went up and renting went down. "
            "In 1918 more people rented. In 2011 more people owned. That is the information in the chart."
        ),
        "human_overall": 5.0,
        "human_criteria": {
            "task_response": 5.0,
            "coherence": 5.0,
            "lexical": 5.0,
            "grammar": 5.0,
        },
        "must_quotes": ["Ownership went up and renting went down"],
    },
    {
        "id": "t2-thin-5-5",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people believe that unpaid community service should be a compulsory part of high school programmes. To what extent do you agree or disagree?",
        "essay": (
            "I agree because community service is good for students. They can help people and learn new things. "
            "It is important for the future. Also it is good for society. Therefore I think schools should do this. "
            "However some students are busy so maybe it is difficult. In conclusion I agree with the idea."
        ),
        "human_overall": 5.5,
        "human_criteria": {
            "task_response": 5.5,
            "coherence": 5.5,
            "lexical": 5.0,
            "grammar": 5.5,
        },
        "must_quotes": ["community service is good for students"],
    },
    {
        "id": "t2-strong-8",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people believe unpaid community service should be compulsory in high school. To what extent do you agree or disagree?",
        "essay": (
            "Compulsory volunteering sounds civic-minded, but mandating it risks turning service into a box-ticking exercise. "
            "When teenagers are assessed on hours rather than impact, they may resent the work and the recipients feel the difference. "
            "A more effective model is a well-designed optional programme with genuine choice: tutoring, conservation, or care-home visits. "
            "Schools can still set a modest expectation, such as one project in the senior years, without criminalising those who cannot participate because of paid work or family duties. "
            "In short, I disagree with a blanket requirement, yet I support structured opportunities that treat service as education rather than unpaid labour."
        ),
        "human_overall": 8.0,
        "human_criteria": {
            "task_response": 8.0,
            "coherence": 8.0,
            "lexical": 8.0,
            "grammar": 8.0,
        },
        "must_quotes": ["box-ticking exercise", "structured opportunities"],
    },
    {
        "id": "t2-grammar-heavy",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think the best way to reduce crime is to give longer prison sentences. Others believe there are better ways. Discuss both and give your opinion.",
        "essay": (
            "Longer prison is one way but it is not always work. If people stay more time in jail they maybe not do crime again. "
            "Other people say education and job is better because poor people do crime for money. "
            "I think government should use both. Prison for dangerous person and training for others. "
            "There is many reasons of crime so one solution is not enough. In conclusion mix of prison and education is best."
        ),
        "human_overall": 5.5,
        "human_criteria": {
            "task_response": 6.0,
            "coherence": 5.5,
            "lexical": 5.5,
            "grammar": 5.0,
        },
        "must_quotes": ["There is many reasons of crime", "mix of prison and education"],
    },
    {
        "id": "ac-t1-process-6",
        "module": "academic",
        "task": "task1",
        "prompt": "The diagram shows how cement is produced and then used to make concrete. Summarise the information by selecting and reporting the main features.",
        "essay": (
            "The diagram illustrates the stages in making cement and then concrete. Overall, limestone and clay are "
            "crushed, heated and ground into cement, which is later mixed with water, sand and gravel. "
            "First the raw materials pass through a crusher and a mixer. They then enter a rotating heater and a grinder "
            "before being packed in bags. Finally cement is combined with water, sand and gravel to produce concrete."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 6.5,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["crushed, heated and ground into cement", "packed in bags"],
    },
    {
        "id": "ac-t1-map-7",
        "module": "academic",
        "task": "task1",
        "prompt": "The maps show an island before and after the construction of a tourist resort. Summarise the information by selecting and reporting the main features.",
        "essay": (
            "The two maps compare an island before and after a resort was built. Overall, an almost empty site with a beach, "
            "trees and a pier became a compact tourist development, while the pier stayed in the same place. "
            "Before development the west shore was a beach and the centre was wooded. After construction a reception, hotel "
            "and restaurant occupy the centre, and the beach is marked for swimming."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["almost empty site with a beach", "pier stayed in the same place"],
    },
    {
        "id": "gt-t1-informal",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You are going to another country to study. Write a letter to a friend. In your letter: "
            "explain why you are going, say what you will study, and ask your friend for advice."
        ),
        "essay": (
            "Hi Sam, I wanted to tell you I am moving to Ireland in September to do a one-year master's in urban planning. "
            "I chose it because I want to work on housing density, not just design. "
            "Could you tell me what the winters are like in Dublin and whether I should rent near campus? "
            "It would be great to see you if you visit. Best, Mei"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.0,
        },
        "must_quotes": ["one-year master's in urban planning", "rent near campus"],
    },
    {
        "id": "ac-t1-combo-7",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart and table below show the number of visits to a city museum and the museum’s income in 2018 and 2022. "
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The bar chart and table compare visits to a city museum and its income in 2018 and 2022. Overall, "
            "student and child visits rose while adult visits and ticket income fell. "
            "Adult visits dropped from 42,000 to 38,000, but students rose from 18,000 to 27,000. "
            "Ticket income slipped from £1.8 million to £1.6 million, whereas the shop and grants both grew."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["student and child visits rose", "ticket income fell"],
    },
    {
        "id": "gt-t1-apprenticeship",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You want to join an adult apprenticeship programme at a local college. Write a letter to the course coordinator. "
            "In your letter: explain why you are interested, describe your relevant experience, and ask about the application deadline and any placement rules."
        ),
        "essay": (
            "Dear Coordinator, I am writing to ask about the two-year technician apprenticeship at Harbour City College. "
            "I left school with Level 2 English and maths, and I now want a job with classes attached rather than a classroom-only diploma. "
            "For the last four years I have worked on a warehouse night shift, so I am used to safety boots and a rota. "
            "Please tell me the last date for form HAC-9 and what happens if a placement falls through. "
            "Yours sincerely, Omar Farouk"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["job with classes attached", "last date for form HAC-9"],
    },
    {
        "id": "gt-t2-vocational-7",
        "module": "general",
        "task": "task2",
        "prompt": "Some people say that vocational apprenticeships are more useful than university degrees. To what extent do you agree or disagree?",
        "essay": (
            "Apprenticeships are more useful than degrees for many technical jobs, but they are not a replacement for every kind of study. "
            "A trainee who spends three days on a placement and two days in college learns the tools and the wage at the same time. "
            "Degrees still matter where the work is research or medicine. "
            "In conclusion, I agree that apprenticeships are often more useful, provided they stay a real job with classes attached."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["more useful than degrees for many technical jobs", "real job with classes attached"],
    },
    {
        "id": "gt-t1-hall",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You want to hire the Oak Room at City Hall for an evening class. Write a letter to the bookings officer. "
            "In your letter: say what the class is, ask about times, fees and the piano, and explain any catering you need."
        ),
        "essay": (
            "Dear Bookings Officer, I would like to hire the Oak Room on Thursday evenings in May for an adult literacy class of about twelve people. "
            "Please tell me whether 18:00–20:00 is available, what the evening hire fee is, and whether I can use the piano. "
            "Tea and coffee for twelve would be enough; we do not need a kettle. "
            "Yours sincerely, Mei Chen"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["adult literacy class of about twelve", "whether I can use the piano"],
    },
    {
        "id": "gt-t2-high-street",
        "module": "general",
        "task": "task2",
        "prompt": "Independent high-street shops are closing in many towns. What problems does this cause, and what measures could be taken to support remaining shops?",
        "essay": (
            "When the last grocer closes, people who walk lose Tuesday shopping, not only a pretty front. "
            "A supermarket five kilometres away is not a substitute without a car, and delivery fees eat a small budget. "
            "Useful measures are lower rates for shops that sell food and stay open on a Tuesday, not only murals. "
            "In conclusion, councils should count the Tuesday basket."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["lose Tuesday shopping", "count the Tuesday basket"],
    },
    {
        "id": "ac-t1-harbour-ferry",
        "module": "academic",
        "task": "task1",
        "prompt": "The table below shows harbour-ferry passenger numbers and ticket income in 2018 and 2024.",
        "essay": (
            "The table compares harbour-ferry passengers and ticket income in 2018 and 2024. Overall, the east loop "
            "lost riders, the night boat grew sharply, and income followed the same split. "
            "East-loop passengers fell from 210,000 to 186,000. The night boat rose from 38,000 to 61,000 and income doubled. "
            "Day tourist loops therefore shrank while the shift-work corridor became more valuable."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["night boat grew sharply", "shift-work corridor became more valuable"],
    },
    {
        "id": "gt-t1-fog-tour",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You booked a harbour walking tour that was cancelled because of fog. Write a letter to the visitor desk. "
            "In your letter: say which tour you booked, explain the problem this caused, and ask to move the tickets to another date."
        ),
        "essay": (
            "Dear Visitor Desk, I booked two adult tickets for the Thursday lighthouse walk under booking code H619. "
            "The walk was cancelled when the fog horn sounded, and I fly home on Friday, so a museum voucher does not help. "
            "Please move the tickets once, free of charge, to next Saturday's lighthouse walk. "
            "Yours sincerely, Lena Vogt"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["booking code H619", "move the tickets once"],
    },
    {
        "id": "ac-t1-tidal-gate",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The diagram below shows how a harbour storm-surge gate is closed and then reopened.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The diagram shows how a harbour storm-surge gate is closed and then reopened. Overall, the process "
            "depends on a pair of gauges and a named lookout, not a single screen, and the useful window is about "
            "ninety minutes. Operators first read a pair of gauges. The gate closes when the outer gauge reads "
            "4.2 metres and the river is falling. After about ninety minutes the gate reopens."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["pair of gauges and a named lookout", "useful window is about ninety minutes"],
    },
    {
        "id": "gt-t1-gallery-ticket",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You booked an evening print talk that was moved because the fog horn sounded. Write a letter to the gallery box office. "
            "In your letter: say which talk you booked, explain the problem this caused, and ask to keep the tickets for the Saturday sitting."
        ),
        "essay": (
            "Dear Box Office, I booked two adult tickets for the Thursday print talk under booking code G402. "
            "The talk was moved when the fog horn sounded, and I fly on Friday, so a museum voucher does not help. "
            "Please keep the tickets for Saturday at the same time, as your notice allows, free of charge. "
            "Yours sincerely, Ada Okeke"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["booking code G402", "keep the tickets for Saturday"],
    },
    {
        "id": "ac-t2-crossings",
        "module": "academic",
        "task": "task2",
        "prompt": (
            "Some cities paint murals and ask drivers to share the space. Others rebuild the crossing on the walking desire line "
            "and hold approach speeds at 20 miles per hour. What problems does the first approach cause, and what measures would make streets safer?"
        ),
        "essay": (
            "A mural that asks drivers to be kind does not move the crossing onto the path people already walk. "
            "The first problem is the offset zebra: people still step out by the bakery, and a van treats a soft cushion as furniture. "
            "The second is who is counted — an 11 a.m. cafe survey misses the 07:15 crossing before the east-loop boat, so the work is delayed until the next festival street. "
            "Safer streets need the crossing on the desire line and a raised table that holds 20 miles per hour, not another sign. "
            "A painted logo is not a speed limit."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["offset zebra", "raised table that holds 20 miles per hour"],
    },
    {
        "id": "gt-t1-kitchen-sitting",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You want to book a Tuesday community-kitchen sitting for a neighbour who finishes a late shift. Write a letter to the hall organiser. "
            "In your letter: say who the sitting is for and why Tuesday matters, ask whether a nurse or warehouse desk can make a named referral, and say how you will help on the night."
        ),
        "essay": (
            "Dear Organiser, I am writing to book a Tuesday sitting at 19:00 for my neighbour, Sana Malik, who finishes a warehouse shift at 18:20 and cannot queue at a Saturday festival. "
            "Please confirm whether a nurse or the warehouse desk can stamp a named referral, as your notice prefers that to a website scan. "
            "I can stay as the paid closer’s volunteer cook so the hygiene score is not left to whoever stays. "
            "Yours sincerely, Ada Okeke"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["Tuesday sitting at 19:00", "named referral"],
    },
    {
        "id": "ac-t1-night-bus",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares night-bus passengers and ticket income in 2019 and 2025. Overall, the east corridor "
            "and the hospital loop grew, while the west corridor stayed almost flat. East-corridor passengers rose "
            "from 42,000 to 61,000 and income from £0.3 million to £0.5 million. The hospital loop nearly doubled."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["east corridor and the hospital loop grew", "west corridor stayed almost flat"],
    },
    {
        "id": "gt-t1-nursery-place",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You want to book a night-nursery place for a neighbour who works a late hospital rota. Write a letter to the nursery. "
            "In your letter: say who the place is for and which nights you need, explain why a Saturday open day is not enough, and ask whether a ward clerk can stamp the referral."
        ),
        "essay": (
            "Dear Nursery, I am writing to book a Tuesday-to-Friday night sitting for my neighbour, Sana Malik, "
            "who finishes a hospital rota at 19:10 and collects at 07:00. A Saturday open day does not cover those hours. "
            "Please confirm whether a ward clerk can stamp form NN-3, as your notice prefers that to a website scan after 18:00. "
            "Yours sincerely, Ada Okeke"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["Tuesday-to-Friday night sitting", "form NN-3"],
    },
    {
        "id": "ac-t2-cool-roofs",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should spend more on cool roofs than on street trees. To what extent do you agree or disagree?",
        "essay": (
            "A white roof can lower a satellite reading, but people walk at pavement height. "
            "I disagree that cool roofs should take the whole heat budget. "
            "Roofs matter on warehouses that renters cannot alter, yet without trees a reflected roof still cooks the bus stop. "
            "The useful pair is a mandatory cool-roof code for new sheds and a city that plants and waters pits for three years."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["I disagree that cool roofs", "pavement height"],
    },
    {
        "id": "gt-t1-friend-heat",
        "module": "general",
        "task": "task1",
        "prompt": (
            "You are visiting a friend during a heatwave and the room they offered is too hot to sleep in. Write a letter to your friend. "
            "In your letter: explain the problem with the room, suggest another place you could sleep, and say how you will still help during the visit."
        ),
        "essay": (
            "Hi Sam, thanks a lot for offering the box room — I can't wait to see you on Thursday. "
            "The room faces the west wall and stays too hot after 21:00 for me to sleep, even with the fan. "
            "Could I take the sofa by the courtyard window, or should I book the hostel bed two streets down? "
            "See you soon, Ada"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 6.5,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["too hot after 21:00", "courtyard window"],
    },
    {
        "id": "ac-t1-rain-garden",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The diagram below shows how a street rain garden takes runoff from the kerb and then releases leftover water.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The diagram illustrates how a street rain garden takes runoff from the kerb and then releases leftover water. "
            "Overall, water enters through a kerb inlet, filters through a mulch layer and engineered soil, and leaves "
            "by an underdrain or an overflow weir, while a shade tree sits above the drain.\n\n"
            "Runoff first drops through the kerb inlet. It then passes the mulch layer and the engineered soil. "
            "Water the soil cannot keep enters the underdrain. During a heavier burst the overflow weir returns surplus "
            "water to the gutter so the shade tree is not drowned."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["kerb inlet", "overflow weir"],
    },
    {
        "id": "ac-t1-mist-kiosk",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows mean wait times and mist hours at three bus stops in 2019 and 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares mean waits and mist hours at three stops in 2019 and 2025. Overall, Stop 16 and "
            "Civic square became quicker as mist hours rose, while the night depot stayed almost as slow and still "
            "had no mist. Stop 16 waits fell from 18 minutes to 9 as mist hours rose from 0 to 4. Civic square waits "
            "eased from 14 to 11 with two mist hours. The night depot barely moved, from 22 to 21 minutes."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["Stop 16 and Civic square became quicker", "night depot stayed almost as slow"],
    },
    {
        "id": "ac-t2-mist-kiosks",
        "module": "academic",
        "task": "task2",
        "prompt": "Hot bus stops are becoming more common in cities. What problems does this cause, and what measures could make queues cooler?",
        "essay": (
            "A cooked stop after 16:00 is both a health and a travel problem. For example, a nurse who finishes at "
            "15:50 still waits in the carriageway when a painted fan is the only shade. "
            "One measure is a mist kiosk with a published spray ring, a header tank, and a nozzle a contractor can rod. "
            "Another is a seven-day inspection on form MK-4, so the ring is not only a Saturday wellness photograph. "
            "I think cities should fund the elevation, not the selfie pole. A fountain leaflet does not cool a "
            "work-pass holder at Stop 16."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 6.5,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["nurse who finishes at 15:50", "form MK-4"],
    },
    {
        "id": "gt-t1-mist-shift",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The mist kiosk at your stop has a clogged nozzle and no shade. Write a letter to the council. "
            "In your letter: describe the problem at the stop, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about mist kiosk MK-4 at Stop 16 on Civic Square. "
            "The spray ring has been dry for two hours after noon, the drip tray is blocked, and the shade sail "
            "has hung slack since last week's storm. Night-shift residents, including a nurse who finishes at 15:50, "
            "now wait in the carriageway. "
            "Please send a crew to rod the nozzle, tension the sail, and keep the seven-day inspection on form MK-4. "
            "Yours faithfully, Ada Okeke"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["mist kiosk MK-4", "seven-day inspection"],
    },
    {
        "id": "ac-t2-rain-gardens",
        "module": "academic",
        "task": "task2",
        "prompt": "Flooded hot streets are becoming more common in cities. What problems does this cause, and what measures could make kerbs cooler and drier?",
        "essay": (
            "A flooded kerb in a heatwave is both a health and a travel problem. Water that sits in the gutter after "
            "a cloudburst keeps night-shift workers off the pavement, and a cooked stop after 16:00 raises hospital "
            "admissions that a painted drain does not prevent. "
            "One measure is a street rain garden with a published kerb inlet, engineered soil, and an underdrain that "
            "a contractor can rod. Another is a three-year watering contract for the shade tree, so the basin is not "
            "only a Saturday photograph of flowers. "
            "I think cities should fund the cross-section, not the mural. A gnome in a planter does not cool a nurse "
            "who still waits in the carriageway."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["street rain garden", "I think cities should fund"],
    },
    {
        "id": "gt-t1-rain-pit",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The rain garden outside your building has a blocked kerb inlet and the shade tree is dry. Write a letter to the council. "
            "In your letter: describe the problem at the kerb, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about the rain garden on East Kerb, opposite 14 Dock Lane. "
            "The kerb inlet is blocked with bottles, the mulch layer has washed into a heap, and the shade tree "
            "has not been watered since the Saturday photograph. After last week's cloudburst the basin became a pond "
            "and residents had to wait in the carriageway at 16:00. "
            "Please send a crew to lift the grate, rod the underdrain, and water the pit for the rest of the three-year "
            "contract. Yours faithfully, Ada Okeke"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["kerb inlet is blocked", "Yours faithfully"],
    },
    {
        "id": "ac-t1-night-locker",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows lost locker codes and issued lockers at three depots in 2019 and 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares lost locker codes and issued lockers at three depots in 2019 and 2025. Overall, "
            "Night depot and Hospital bay issued far more lockers and lost fewer codes, while Civic square barely "
            "changed. Night depot lost codes fell from 42 to 18 as issues rose from 120 to 210. Hospital bay lost "
            "codes dropped from 19 to 8 while issues more than doubled to 140."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["lost fewer codes", "Civic square barely changed"],
    },
    {
        "id": "ac-t2-night-lockers",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should fund night lockers for shift workers. Others think bike lanes are enough. Discuss both views and give your opinion.",
        "essay": (
            "A helmet left on a night-depot fence is both a theft and a travel problem. For example, a nurse who "
            "finishes at 15:50 still has nowhere to leave kit if the only offer is a painted bike lane. "
            "Supporters of lanes say a locker is a padlock photograph. Supporters of lockers say form NL-5, Window 7, "
            "and a six-month code keep a helmet off the carriageway. "
            "I think cities should fund both, but the locker must be a published bay, not a Saturday selfie. "
            "In conclusion, a lane without a night locker still leaves the helmet in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form NL-5, Window 7", "I think cities should fund both"],
    },
    {
        "id": "gt-t1-night-locker",
        "module": "general",
        "task": "task1",
        "prompt": (
            "Your night locker is jammed and the desk will not accept an online scan. Write a letter to the depot. "
            "In your letter: describe the problem with the locker, explain how it affects your travel, and say what you want the depot to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about locker 12B at Night Depot. "
            "The bay has been jammed since Tuesday, and a website scan after 16:00 was refused. I finish a hospital "
            "rota at 15:50 and now have nowhere to leave a helmet. "
            "Please send a crew to free the bay, issue a code at Window 7, and keep the booking on form NL-5. "
            "Yours faithfully, Nora Chen"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["locker 12B", "form NL-5"],
    },
    {
        "id": "ac-t1-community-fridge",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows empty shelves and issued food drops at three porches in 2019 and 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares empty shelves and issued food drops at three porches in 2019 and 2025. Overall, "
            "East porch issued far more drops and emptied far fewer shelves, while Civic square and Night depot "
            "barely changed. East porch empty shelves fell from 38 to 12 as drops rose from 40 to 160. Civic square "
            "empty shelves eased only from 22 to 20."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["emptied far fewer shelves", "Civic square and Night depot"],
    },
    {
        "id": "ac-t2-community-fridges",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should fund community fridges. Others think food banks are enough. Discuss both views and give your opinion.",
        "essay": (
            "Surplus bread left on a tourist rack is both a waste and a food problem. For example, a baker who "
            "finishes at 18:00 still has nowhere to leave loaves if the only offer is a distant food-bank queue. "
            "Supporters of banks say a fridge is a harvest photograph. Supporters of fridges say form FS-3, Hatch 2, "
            "and a seven-day latch keep bread off the carriageway. "
            "I think cities should fund both, but the fridge must be a published porch, not a Saturday selfie. "
            "In conclusion, a food bank without a night fridge still leaves the bread in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form FS-3, Hatch 2", "I think cities should fund both"],
    },
    {
        "id": "gt-t1-community-fridge",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The community fridge at your porch is jammed and the desk will not accept an online scan. Write a letter to the council. "
            "In your letter: describe the problem with the fridge, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about fridge CF-8 at East Porch. "
            "The latch has been jammed since Tuesday, and a website scan after 17:00 was refused. I finish a bakery "
            "rota at 18:00 and now have nowhere to leave surplus bread. "
            "Please send a crew to free the latch, issue a key at Hatch 2, and keep the booking on form FS-3. "
            "Yours faithfully, Luz Ruiz"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["fridge CF-8", "Yours faithfully"],
    },
    {
        "id": "ac-t1-repair-cafe",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows overdue tools and issued loans at three lofts in 2019 and 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares overdue tools and issued loans at three lofts in 2019 and 2025. Overall, "
            "West loft issued far more loans and held far fewer overdue tools, while Civic square and Night depot "
            "barely changed. West loft overdue tools fell from 36 to 11 as loans rose from 45 to 170. Civic square "
            "overdue tools eased only from 24 to 21."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["far fewer overdue tools", "Civic square and Night depot"],
    },
    {
        "id": "ac-t2-repair-cafes",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should fund repair cafés. Others think new-buy vouchers are enough. Discuss both views and give your opinion.",
        "essay": (
            "A lamp left on a souvenir kit box is both a waste and a travel problem. For example, a nurse who "
            "finishes at 08:00 still has nowhere to leave a jammed lamp if the only offer is a distant voucher queue. "
            "Supporters of vouchers say a café is a craft photograph. Supporters of cafés say form RC-9, Hatch 3, "
            "and a nine-day vice keep a lamp off the carriageway. "
            "I think cities should fund both, but the café must be a published loft, not a Sunday selfie. "
            "In conclusion, a voucher without a night loft still leaves the lamp in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form RC-9, Hatch 3", "I think cities should fund both"],
    },
    {
        "id": "gt-t1-repair-cafe",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The vice at your repair café is jammed and the desk will not accept an online scan. Write a letter to the council. "
            "In your letter: describe the problem with the vice, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about vice 7C at West Loft. "
            "The clamp has been jammed since Tuesday, and a website scan after 18:00 was refused. I finish a night "
            "rota at 08:00 and now have nowhere to leave a jammed lamp. "
            "Please send a crew to free the vice, issue a key at Hatch 3, and keep the booking on form RC-9. "
            "Yours faithfully, Ana Vega"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["vice 7C", "Yours faithfully"],
    },
    {
        "id": "ac-t1-cargo-hub",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows overdue crates and issued loans at three yards in 2019 and 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares overdue crates and issued loans at three yards in 2019 and 2025. Overall, "
            "North yard issued far more loans and held far fewer overdue crates, while Civic square and Night depot "
            "barely changed. North yard overdue crates fell from 33 to 10 as loans rose from 50 to 180. Civic square "
            "overdue crates eased only from 25 to 22."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["far fewer overdue crates", "Civic square and Night depot"],
    },
    {
        "id": "ac-t2-cargo-hubs",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should fund cargo-bike hubs. Others think van vouchers are enough. Discuss both views and give your opinion.",
        "essay": (
            "A crate left on a souvenir rack is both a waste and a travel problem. For example, a nurse who "
            "finishes at 07:00 still has nowhere to leave a crate if the only offer is a distant van-voucher queue. "
            "Supporters of vouchers say a hub is a delivery photograph. Supporters of hubs say form HB-2, Hatch 5, "
            "and an eleven-day hitch keep a crate off the carriageway. "
            "I think cities should fund both, but the hub must be a published yard, not a Sunday selfie. "
            "In conclusion, a voucher without a night yard still leaves the crate in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form HB-2, Hatch 5", "I think cities should fund both"],
    },
    {
        "id": "gt-t1-cargo-hub",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The hitch at your cargo-bike hub is jammed and the desk will not accept an online scan. Write a letter to the council. "
            "In your letter: describe the problem with the hitch, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about hitch 3A at North Yard. "
            "The clamp has been jammed since Tuesday, and a website scan after 19:00 was refused. I finish a night "
            "rota at 07:00 and now have nowhere to leave a crate. "
            "Please send a crew to free the hitch, issue a key at Hatch 5, and keep the booking on form HB-2. "
            "Yours faithfully, Iman Diallo"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["hitch 3A", "Yours faithfully"],
    },
    {
        "id": "ac-t1-wash-house",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The diagram below shows how a community wash-house takes a load from the coin hopper and then hangs leftover washing.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The diagram illustrates how a community wash-house takes a load from the coin hopper and then hangs leftover washing. "
            "Overall, residents pay at the hopper, sort and load a drum, and leave by an extractor or a line.\n\n"
            "A load first drops through the coin hopper. It then passes the sort stage and the drum, which hold the wash. "
            "Water the drum cannot keep enters the extractor. Finally a rain cloth covers the line so leftover washing is not cooked. "
            "The process is linear: hopper, sort, drum, and a controlled hang."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["coin hopper", "controlled hang"],
    },
    {
        "id": "ac-t2-wash-houses",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should fund community wash-houses. Others think home machines are enough. Discuss both views and give your opinion.",
        "essay": (
            "A wet load left on a souvenir rack is both a waste and a travel problem. For example, a nurse who "
            "finishes at 05:00 still has nowhere to leave washing if the only offer is a distant home-machine queue. "
            "Supporters of machines say a house is a craft photograph. Supporters of houses say form WL-4, Window 5, "
            "and an eight-day dryer keep a load off the carriageway. "
            "I think cities should fund both, but the house must be a published stack, not a Sunday selfie. "
            "In conclusion, a machine without a night stack still leaves the load in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form WL-4, Window 5", "I think cities should fund both"],
    },
    {
        "id": "gt-t1-wash-house",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The dryer at your community wash-house is jammed and the desk will not accept an online scan. Write a letter to the council. "
            "In your letter: describe the problem with the dryer, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about dryer 4B at South Stack. "
            "The drum has been jammed since Tuesday, and a website scan after 20:00 was refused. I finish a night "
            "rota at 05:00 and now have nowhere to leave a wet load. "
            "Please send a crew to free the dryer, issue a card at Window 5, and keep the booking on form WL-4. "
            "Yours faithfully, Simran Kaur"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["dryer 4B", "Yours faithfully"],
    },
    {
        "id": "ac-t1-night-kiln",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The maps below show a night-kiln yard before and after a Friday firing desk was added.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The two maps compare a night-kiln yard before and after a Friday firing desk was added. Overall, "
            "the yard changed from a gift shop and clay shed into a compact studio with kiln NK-3, Hatch 8, and a glaze rail, "
            "while Gate 9 stayed in the same position.\n\n"
            "Before the desk, the west side was a clay shed, the centre was a gift shop, and Gate 9 stood on the east. "
            "After construction, a firing desk occupies the centre. Kiln NK-3 stands to the west and Hatch 8 to the east. "
            "The glaze rail sits on the west path, and Gate 9 is unchanged."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["kiln NK-3", "Gate 9 stayed"],
    },
    {
        "id": "ac-t2-night-kilns",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should fund night kilns. Others think home ovens are enough. Discuss both views and give your opinion.",
        "essay": (
            "A wet pot left on a gift-shop shelf is both a waste and a travel problem. For example, a potter who "
            "finishes at 09:00 still has nowhere to leave work if the only offer is a distant home-oven queue. "
            "Supporters of ovens say a kiln is a craft photograph. Supporters of kilns say form KF-6, Hatch 8, "
            "and a nine-day glaze keep a pot off the carriageway. "
            "I think cities should fund both, but the kiln must be a published studio, not a Sunday selfie. "
            "In conclusion, an oven without a night studio still leaves the pot in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form KF-6, Hatch 8", "I think cities should fund both"],
    },
    {
        "id": "gt-t1-night-kiln",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The glaze at your night kiln is jammed and the desk will not accept an online scan. Write a letter to the council. "
            "In your letter: describe the problem with the glaze, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about glaze 2C at West Kiln. "
            "The shelf has been jammed since Tuesday, and a website scan after 21:00 was refused. I finish a night "
            "rota at 09:00 and now have nowhere to leave a wet pot. "
            "Please send a crew to free the glaze, issue a card at Hatch 8, and keep the booking on form KF-6. "
            "Yours faithfully, Leila Reza"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["glaze 2C", "Yours faithfully"],
    },
    {
        "id": "ac-t1-night-dome",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart below shows the share of night-observatory viewings by visitor group in 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The pie chart shows the share of night-observatory viewings by visitor group in 2025. Overall, "
            "night-shift visitors were the largest group, while school bookings were the smallest.\n\n"
            "Night-shift viewings accounted for 42%, well ahead of students at 27% and tourists at 18%. "
            "Schools made up 13%. Taken together, night-shift and student bookings far exceeded tourist "
            "and school slices."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["night-shift visitors were the largest", "school bookings were the smallest"],
    },
    {
        "id": "ac-t2-night-domes",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think cities should fund night observatories. Others think home binoculars are enough. Discuss both views and give your opinion.",
        "essay": (
            "A wet case left on a postcard rack is both a waste and a travel problem. For example, a visitor who "
            "finishes at 10:00 still has nowhere to leave optics if the only offer is a distant home-binocular queue. "
            "Supporters of binoculars say a dome is a craft photograph. Supporters of domes say form OD-1, Hatch 6, "
            "and a fourteen-day lens keep a case off the carriageway. "
            "I think cities should fund both, but the dome must be a published studio, not a Sunday selfie. "
            "In conclusion, binoculars without a night dome still leave the case in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form OD-1, Hatch 6", "I think cities should fund both"],
    },
    {
        "id": "gt-t1-night-dome",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The lens at your night observatory is jammed and the desk will not accept an online scan. Write a letter to the council. "
            "In your letter: describe the problem with the lens, explain how it affects residents, and say what you want the council to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about lens 5C at East Dome. "
            "The eyepiece has been jammed since Tuesday, and a website scan after 22:00 was refused. I finish a night "
            "rota at 10:00 and now have nowhere to leave a wet case. "
            "Please send a crew to free the lens, issue a card at Hatch 6, and keep the booking on form OD-1. "
            "Yours faithfully, Chi Okonkwo"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["lens 5C", "Yours faithfully"],
    },
    {
        "id": "ac-t1-glacier-stake",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows summer melt, in centimetres, for four glacier basins in 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table shows summer melt in centimetres for four glacier basins in 2025. Overall, "
            "the North basin lost the most ice, while the West basin lost the least, and July was the peak month "
            "in every basin.\n\n"
            "North melt reached 31 cm in July, well ahead of East at 22 cm, South at 16 cm, and West at 11 cm. "
            "June was the quietest month in each basin. Taken together, North and East far exceeded South and West."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["the North basin lost the most ice", "the West basin lost the least"],
    },
    {
        "id": "ac-t2-glacier-stakes",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund glacier-field camps. Others think satellite photos are enough. Discuss both views and give your opinion.",
        "essay": (
            "A wet pack left on a souvenir flag is both a waste and a science problem. For example, a researcher who "
            "finishes at 05:00 still has nowhere to leave a rod if the only offer is a distant satellite queue. "
            "Supporters of satellites say a camp is an adventure photograph. Supporters of camps say form IC-2, Hut 3, "
            "and a twenty-one-day disk keep a pack off the tongue. "
            "I think governments should fund both, but the camp must be a published rod, not a Sunday selfie. "
            "In conclusion, a satellite without a field camp still leaves the pack on the ice."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form IC-2, Hut 3", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-glacier-stake",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The ablation disk at your glacier-field camp is jammed and the desk will not accept an online scan. Write a letter to the institute. "
            "In your letter: describe the problem with the stake, explain how it affects the field team, and say what you want the institute to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about stake 14C at East Tongue. "
            "The ablation disk has been jammed since Tuesday, and a website scan after 21:00 was refused. I finish a dawn "
            "rota at 05:00 and now have nowhere to leave a wet pack. "
            "Please send a crew to free the disk, issue a card at Hut 3, and keep the booking on form IC-2. "
            "Yours faithfully, Sigrid Voss"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["stake 14C", "Yours faithfully"],
    },
    {
        "id": "ac-t1-hand-loom",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The charts below show cloth output and shift hours at four mill sheds in 2024 and 2025.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The bar chart and table compare cloth output and dawn shift hours at four mill sheds in 2024 and 2025. "
            "Overall, Shed 4 produced the most cloth and gained the most dawn hours, while the West shed slipped on both measures.\n\n"
            "Shed 4 output rose from 28 km to 36 km, and its dawn hours from 18 to 24. East rose more slowly, from 19 km to 22 km. "
            "West output fell from 15 km to 14 km and hours from 12 to 11. North stayed smallest."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["Shed 4 produced the most cloth", "the West shed slipped"],
    },
    {
        "id": "ac-t2-hand-looms",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund hand-loom mills. Others think factory cloth is enough. Discuss both views and give your opinion.",
        "essay": (
            "A wet warp left on a souvenir scarf is both a waste and a work problem. For example, a weaver who "
            "finishes at 06:00 still has nowhere to leave a beam if the only offer is a distant factory queue. "
            "Supporters of factories say a mill is a craft photograph. Supporters of mills say form LM-8, Desk L, "
            "and a twelve-day shuttle keep a warp off the shed floor. "
            "I think governments should fund both, but the mill must be a published beam, not a Sunday selfie. "
            "In conclusion, a factory without a hand-loom still leaves the warp in the sun."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form LM-8, Desk L", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-hand-loom",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The shuttle at your hand-loom mill is jammed and the desk will not accept an online scan. Write a letter to the mill office. "
            "In your letter: describe the problem with the loom, explain how it affects the weavers, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about loom 3B at Shed 4. "
            "The shuttle has been jammed since Tuesday, and a website scan after 12:00 was refused. I finish a dawn "
            "rota at 06:00 and now have nowhere to leave a wet warp. "
            "Please send a crew to free the hook, issue a card at Desk L, and keep the booking on form LM-8. "
            "Yours faithfully, Farah Qureshi"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["loom 3B", "Yours faithfully"],
    },
    {
        "id": "ac-t1-seagrass",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The graph below shows seagrass cover, in hectares, at four bays between 2000 and 2020.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The line graph compares seagrass cover in hectares at four bays between 2000 and 2020. "
            "Overall, Bay 6 lost the most cover, while West recovered and North stayed smallest.\n\n"
            "Bay 6 fell from 40 hectares to 18 hectares, the steepest decline. East eased slowly from 28 to 24 hectares. "
            "West rose from 12 hectares to 21 hectares, overtaking North and closing on East. North slipped from 8 to 6 hectares."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["Bay 6 lost the most cover", "West recovered"],
    },
    {
        "id": "ac-t2-seagrass",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should restore seagrass meadows. Others think seawalls are enough. Discuss both views and give your opinion.",
        "essay": (
            "A ripped sediment bag left on a pontoon is both a waste and a coastal problem. For example, a diver who "
            "finishes at 06:40 still has nowhere to log a plot if the only offer is a distant seawall queue. "
            "Supporters of seawalls say a meadow is a green photograph. Supporters of meadows say kit SK-4, a 400 g bag, "
            "and a twenty-one-day survey keep carbon in the sediment. "
            "I think governments should fund both, but the meadow must be a published peg, not a Saturday selfie. "
            "In conclusion, a seawall without a meadow still leaves the carbon in the water."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["kit SK-4, a 400 g bag", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-seagrass",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The sediment bag at your seagrass meadow is ripped and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the bag, explain how it affects the dive team, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a ripped 400 g bag at Bay 6. "
            "The bag has been torn since Tuesday, and a website scan after 18:00 was refused. I finish a dawn "
            "dive at 06:40 and now have nowhere to leave a wet log. "
            "Please send a crew to replace the bag, issue kit SK-4 at the tide pole, and keep the Thursday dive. "
            "Yours faithfully, Dr Hale"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["Bay 6", "Yours faithfully"],
    },
    {
        "id": "ac-t1-fog-signal",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows fog-watch hours at four stations in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares fog-watch hours at four stations in 2024. "
            "Overall, East Horn recorded the most hours, while South Light stayed smallest, and summer was quiet at every site.\n\n"
            "East Horn peaked at 86 hours in January and still led in October with 61 hours, falling to 12 hours in July. "
            "West Horn followed the same seasonal shape at a lower level, from 41 hours to 9 hours. "
            "North Light and South Light remained the two quietest stations in every month."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["East Horn recorded the most hours", "South Light stayed smallest"],
    },
    {
        "id": "ac-t2-fog-signal",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund fog-signal stations. Others think GPS charts are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed compressor left on a trumpet deck is both a waste and a navigation problem. For example, a keeper who "
            "finishes at 04:05 still has nowhere to log a watch if the only offer is a distant GPS queue. "
            "Supporters of GPS charts say a horn is a white photograph. Supporters of stations say form FH-7, a reed plate, "
            "and a sixteen-day survey keep a note in the channel. "
            "I think governments should fund both, but the station must be a published watch, not a Sunday selfie. "
            "In conclusion, a chart without a horn still leaves the channel unheard in fog."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form FH-7, a reed plate", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-fog-signal",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The compressor at your fog-signal station is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the horn, explain how it affects the night watch, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed compressor at East Horn. "
            "The valve has been seized since Tuesday, and a website scan after 22:00 was refused. I finish a dawn "
            "watch at 04:05 and now have nowhere to leave a wet log. "
            "Please send a crew to free the valve, issue form FH-7 at Hatch 4, and keep the Thursday watch. "
            "Yours faithfully, Quaye"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed compressor at East Horn", "Yours faithfully"],
    },
    {
        "id": "ac-t1-ice-house",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The diagram below shows how a night ice-house takes a block from the pond to the hold.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The diagram illustrates the stages in moving ice from a pond into a night ice-house. Overall, "
            "a 40 cm block is cut, packed in sawdust, hauled by sled, and logged at Window 7 after the hatch is closed.\n\n"
            "In the first stage, fishers cut a 40 cm block on Pond 3 and pack it with 8 cm of sawdust so it does not melt. "
            "The block is then loaded onto a sled and stacked in Hold 2. Finally the hatch is closed and the cut is logged "
            "at Window 7 on form IH-9. The process is linear: raw ice is packed, moved, stored, and recorded."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["packed in sawdust", "logged at Window 7"],
    },
    {
        "id": "ac-t2-ice-house",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund ice-houses. Others think electric freezers are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed hatch left on Hold 2 is both a waste and a food problem. For example, a fisher who "
            "finishes at 05:10 still has nowhere to log a cut if the only offer is a distant freezer queue. "
            "Supporters of freezers say a house is a white photograph. Supporters of houses say form IH-9, an 8 cm pack, "
            "and an eighteen-day survey keep a catch in the hold. "
            "I think governments should fund both, but the house must be a published cut, not a Sunday selfie. "
            "In conclusion, a freezer without a house still leaves the catch unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form IH-9, an 8 cm pack", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-ice-house",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The hatch at your ice-house is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the hold, explain how it affects the night cut, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed hatch at North Ice. "
            "The hatch has been seized since Tuesday, and a website scan after 21:00 was refused. I finish a dawn "
            "cut at 05:10 and now have nowhere to leave a wet log. "
            "Please send a crew to free the hatch, issue form IH-9 at Window 7, and keep the Tuesday cut. "
            "Yours faithfully, Ndongo"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed hatch at North Ice", "Yours faithfully"],
    },
    {
        "id": "ac-t1-rope-walk",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The maps below show East Walk in 2010 and in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The maps compare East Walk in 2010 and in 2024. Overall, the cafe coil was removed and a tar kettle, "
            "Bay 5, and a fibre loft were added, while the hemp shed stayed on the west side.\n\n"
            "In 2010 the jack floor sat in the centre and a cafe coil occupied the east edge. By 2024 the jack floor "
            "had moved east, a tar kettle occupied the old centre, and Bay 5 sat where the coil had been. "
            "The hemp shed remained, and a fibre loft was added on the west fence. The site therefore shifted from a "
            "souvenir rail toward a working walk."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["tar kettle, Bay 5", "working walk"],
    },
    {
        "id": "ac-t2-rope-walk",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund rope-walks. Others think steel cables are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed flyer left on East Walk is both a waste and a harbour problem. For example, a walker who "
            "finishes at 06:20 still has nowhere to log a lay if the only offer is a distant cable queue. "
            "Supporters of steel cables say a walk is a white photograph. Supporters of walks say form RW-4, a tar kettle, "
            "and a fourteen-day survey keep a hawser on the floor. "
            "I think governments should fund both, but the walk must be a published lay, not a Sunday selfie. "
            "In conclusion, a cable without a walk still leaves the hawser unlaid after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form RW-4, a tar kettle", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-rope-walk",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The flyer at your rope-walk is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the jack, explain how it affects the night lay, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed flyer at East Walk. "
            "The flyer has been seized since Wednesday, and a website scan after 21:00 was refused. I finish a dawn "
            "lay at 06:20 and now have nowhere to leave a wet log. "
            "Please send a crew to free the flyer, issue form RW-4 at Bay 5, and keep the Wednesday lay. "
            "Yours faithfully, Kalu"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed flyer at East Walk", "Yours faithfully"],
    },
    {
        "id": "ac-t1-oyster-bed",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart below shows oyster harvest by bed in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The pie chart compares oyster harvest by bed in 2024. Overall, South Bed produced the largest share, "
            "while the cafe rail stayed smallest, and the two western and northern beds sat in the middle.\n\n"
            "South Bed accounted for 41 percent of the harvest. West Bed followed at 27 percent and North Bed at 18 percent. "
            "East Bed produced 9 percent, and the cafe rail only 5 percent. South Bed therefore produced more than East Bed "
            "and the cafe rail combined, which is the main contrast on the chart."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["South Bed accounted for 41 percent", "cafe rail stayed smallest"],
    },
    {
        "id": "ac-t2-oyster-bed",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund oyster-beds. Others think imported frozen packs are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed trestle left on South Bed is both a waste and a food problem. For example, a fisher who "
            "finishes at 07:15 still has nowhere to log a seed if the only offer is a distant freezer queue. "
            "Supporters of frozen packs say a bed is a white photograph. Supporters of beds say form OB-5, a mesh bag, "
            "and a twenty-one-day survey keep a catch in the crate. "
            "I think governments should fund both, but the bed must be a published seed, not a Sunday selfie. "
            "In conclusion, a pack without a bed still leaves the catch unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form OB-5, a mesh bag", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-oyster-bed",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The trestle at your oyster-bed is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the bed, explain how it affects the night seed, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed trestle at South Bed. "
            "The trestle has been seized since Friday, and a website scan after 21:00 was refused. I finish a dawn "
            "seed at 07:15 and now have nowhere to leave a wet log. "
            "Please send a crew to free the trestle, issue form OB-5 at Crate 6, and keep the Friday seed. "
            "Yours faithfully, Okonkwo"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed trestle at South Bed", "Yours faithfully"],
    },
    {
        "id": "ac-t1-salt-pan",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart below shows salt harvest in tonnes at four pans in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The bar chart compares salt harvest in tonnes at four pans in 2024. Overall, West Pan produced the most "
            "in every quarter, while South Pan stayed smallest, and Q3 was the quietest season at every site.\n\n"
            "West Pan peaked at 64 tonnes in Q1 and still led in Q4 with 47 tonnes, falling to 21 tonnes in Q3. "
            "East Pan followed the same seasonal shape at a lower level, from 31 tonnes to 14 tonnes. "
            "North Pan and South Pan remained the two quietest pans in every quarter. "
            "By Q4 West Pan had almost six times South Pan’s tonnes, whereas Q3 compressed all four pans into a narrow band between 6 and 21 tonnes."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["West Pan peaked at 64 tonnes", "South Pan stayed smallest"],
    },
    {
        "id": "ac-t2-salt-pan",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund salt-pans. Others think imported table packs are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed crystalliser left on West Pan is both a waste and a food problem. For example, a walker who "
            "finishes at 08:40 still has nowhere to log a cut if the only offer is a distant mill queue. "
            "Supporters of table packs say a pan is a white photograph. Supporters of pans say form SP-8, a brine rake, "
            "and an eleven-day survey keep salt in Pan 2. "
            "I think governments should fund both, but the pan must be a published cut, not a Sunday selfie. "
            "In conclusion, a pack without a pan still leaves the salt unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form SP-8, a brine rake", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-salt-pan",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The crystalliser at your salt-pan is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the pan, explain how it affects the night cut, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed crystalliser at West Pan. "
            "The crystalliser has been seized since Monday, and a website scan after 20:00 was refused. I finish a dawn "
            "cut at 08:40 and now have nowhere to leave a wet log. "
            "Please send a crew to free the crystalliser, issue form SP-8 at Hatch 8, and keep the Monday cut. "
            "Yours faithfully, Quispe"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed crystalliser at West Pan", "Yours faithfully"],
    },
    {
        "id": "ac-t1-tide-mill",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart and table below show grain harvest in tonnes at four mills in 2024 and sluice hours at East Mill in 2018 and 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The bar chart and table compare grain harvest in tonnes at four mills in 2024 and sluice hours at East Mill "
            "in 2018 and 2024. Overall, East Mill produced the most grain in every quarter, while South Mill stayed smallest, "
            "and sluice hours rose at Hatch 3 and Sluice 4 as cafe-rail hours fell.\n\n"
            "East Mill peaked at 71 tonnes in Q1 and still led in Q4 with 53 tonnes, falling to 24 tonnes in Q3. "
            "West Mill followed the same seasonal shape at a lower level, from 33 tonnes to 15 tonnes. "
            "Hatch 3 hours rose from 42 to 61, and Sluice 4 from 28 to 47, whereas the cafe rail dropped from 19 hours to 11. "
            "By Q4 East Mill had almost six times South Mill’s tonnes, and the extra grind hours sat at Hatch 3 rather than the cafe rail."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["East Mill peaked at 71 tonnes", "South Mill stayed smallest"],
    },
    {
        "id": "ac-t2-tide-mill",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund tide-mills. Others think electric grinders are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed wheel left on East Mill is both a waste and a food problem. For example, a miller who "
            "finishes at 09:25 still has nowhere to log a grind if the only offer is a distant electric mill queue. "
            "Supporters of grinders say a mill is a white photograph. Supporters of mills say form TM-3, a sluice pin, "
            "and a thirteen-day survey keep flour in Sluice 4. "
            "I think governments should fund both, but the mill must be a published grind, not a Sunday selfie. "
            "In conclusion, a grinder without a mill still leaves the flour unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form TM-3, a sluice pin", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-tide-mill",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The wheel at your tide-mill is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the mill, explain how it affects the night grind, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed wheel at East Mill. "
            "The wheel has been seized since Saturday, and a website scan after 20:00 was refused. I finish a dawn "
            "grind at 09:25 and now have nowhere to leave a wet log. "
            "Please send a crew to free the wheel, issue form TM-3 at Hatch 3, and keep the Saturday grind. "
            "Yours faithfully, Adebayo"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed wheel at East Mill", "Yours faithfully"],
    },
    {
        "id": "ac-t1-oast-house",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The graph below shows hop harvest in tonnes at three oasts from 2018 to 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The line graph compares hop harvest in tonnes at three oasts from 2018 to 2024. Overall, North Oast "
            "produced the most in every year, while the cafe rail stayed smallest after 2021, and 2021 was the quietest "
            "working year at both North and West.\n\n"
            "North Oast rose from 48 tonnes in 2018 to 71 tonnes in 2024, with a dip to 39 tonnes in 2021. "
            "West Oast followed the same shape at a lower level, from 22 tonnes to 29 tonnes. "
            "The cafe rail peaked at 19 tonnes in 2021 and then fell to 8 tonnes. "
            "By 2024 North Oast had almost nine times the cafe rail’s tonnes, whereas 2021 was the only year when the cafe rail briefly overtook West Oast."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["North Oast rose from 48 tonnes", "cafe rail stayed smallest"],
    },
    {
        "id": "ac-t2-oast-house",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund oast-houses. Others think electric driers are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed kiln left on North Oast is both a waste and a food problem. For example, a picker who "
            "finishes at 06:50 still has nowhere to log a pick if the only offer is a distant electric drier queue. "
            "Supporters of driers say an oast is a gold photograph. Supporters of oasts say form OH-4, a hop rake, "
            "and a fourteen-day survey keep hops in Cowl 2. "
            "I think governments should fund both, but the oast must be a published pick, not a Sunday selfie. "
            "In conclusion, a drier without an oast still leaves the hops unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form OH-4, a hop rake", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-oast-house",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The kiln at your oast-house is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the oast, explain how it affects the night pick, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed kiln at North Oast. "
            "The kiln has been seized since Thursday, and a website scan after 20:00 was refused. I finish a dawn "
            "pick at 06:50 and now have nowhere to leave a wet log. "
            "Please send a crew to free the kiln, issue form OH-4 at Hatch 6, and keep the Thursday pick. "
            "Yours faithfully, Farouk"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed kiln at North Oast", "Yours faithfully"],
    },
    {
        "id": "ac-t1-cider-press",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart and table below show cider harvest in tonnes at four presses in 2024 and rack hours at West Press in 2018 and 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The bar chart and table compare cider harvest in tonnes at four presses in 2024 and rack hours at West Press "
            "in 2018 and 2024. Overall, West Press produced the most cider in every quarter, while South Press stayed smallest, "
            "and rack hours rose at Rack 5 and Hatch 8 as cafe-rail hours fell.\n\n"
            "West Press peaked at 64 tonnes in Q1 and still led in Q4 with 47 tonnes, falling to 21 tonnes in Q3. "
            "East Press followed the same seasonal shape at a lower level, from 31 tonnes to 26 tonnes. "
            "Rack 5 hours rose from 38 to 56, and Hatch 8 from 22 to 41, whereas the cafe rail dropped from 17 hours to 9. "
            "By Q4 West Press had almost six times South Press’s tonnes, and the extra mill hours sat at Rack 5 rather than the cafe rail."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["West Press peaked at 64 tonnes", "rack hours rose at Rack 5"],
    },
    {
        "id": "ac-t2-cider-press",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund cider-presses. Others think electric juicers are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed beam left on West Press is both a waste and a food problem. For example, a presser who "
            "finishes at 04:40 still has nowhere to log a mill if the only offer is a distant electric juicer queue. "
            "Supporters of juicers say a press is a copper photograph. Supporters of presses say form CP-7, a mill stone, "
            "and an eleven-day survey keep juice in Rack 5. "
            "I think governments should fund both, but the press must be a published mill, not a Sunday selfie. "
            "In conclusion, a juicer without a press still leaves the juice unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form CP-7, a mill stone", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-cider-press",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The beam at your cider-press is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the press, explain how it affects the night mill, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed beam at West Press. "
            "The beam has been seized since Tuesday, and a website scan after 20:00 was refused. I finish a dawn "
            "mill at 04:40 and now have nowhere to leave a wet log. "
            "Please send a crew to free the beam, issue form CP-7 at Hatch 8, and keep the Tuesday mill. "
            "Yours faithfully, Keiko"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed beam at West Press", "Yours faithfully"],
    },
    {
        "id": "ac-t1-osier-holt",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart and table below show osier harvest by holt in 2024 and soak hours at South Holt in 2018 and 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The pie chart and table compare osier harvest by holt in 2024 and soak hours at South Holt "
            "in 2018 and 2024. Overall, South Holt held 48 percent of the harvest, while West Holt stayed smallest, "
            "and soak hours rose at Bed 4 and Hatch 5 as cafe-rail hours fell.\n\n"
            "South Holt accounted for 48 percent of rods, twice East Holt at 24 percent, with North Holt at 16 percent "
            "and West Holt at 12 percent. Bed 4 hours rose from 33 to 51, and Hatch 5 from 18 to 36, whereas the cafe rail "
            "dropped from 22 hours to 8. By 2024 South Holt still held four times West Holt’s share, and the extra soak hours "
            "sat at Bed 4 rather than the cafe rail."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["South Holt held 48 percent", "soak hours rose at Bed 4"],
    },
    {
        "id": "ac-t2-osier-holt",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund osier-holts. Others think electric splitters are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed bed left on South Holt is both a waste and a craft problem. For example, a cutter who "
            "finishes at 07:15 still has nowhere to log a cut if the only offer is a distant electric splitter queue. "
            "Supporters of splitters say a holt is an indigo photograph. Supporters of holts say form OS-6, a withy cleave, "
            "and a twelve-day survey keep rods in Bed 4. "
            "I think governments should fund both, but the holt must be a published cut, not a Sunday selfie. "
            "In conclusion, a splitter without a holt still leaves the withies unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form OS-6, a withy cleave", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-osier-holt",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The bed at your osier-holt is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the holt, explain how it affects the night cut, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed bed at South Holt. "
            "The bed has been seized since Friday, and a website scan after 20:00 was refused. I finish a dawn "
            "cut at 07:15 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bed, issue form OS-6 at Hatch 5, and keep the Friday cut. "
            "Yours faithfully, Wanjiru"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed bed at South Holt", "Yours faithfully"],
    },
    {
        "id": "ac-t1-lime-kiln",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The diagram below shows how a lime-kiln takes stone from the hopper to Chamber 3.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The diagram shows how a lime-kiln takes stone from the hopper to Chamber 3. Overall, the process "
            "moves from charging the hopper to logging the burn at the watch hut, with the draw hole last "
            "among the working stages.\n\n"
            "Stone is first charged into the hopper and held by the lining. The fire-eye is then lit so the "
            "charge can draw. After that, lime is drawn at Chamber 3 and Hatch 2 is closed. The last recorded "
            "step is a log at the watch hut. The sequence is mechanical rather than decorative: each stage "
            "depends on the one before it, and a missing lining stops the kiln from drawing."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["charged into the hopper", "draw hole last"],
    },
    {
        "id": "ac-t2-lime-kiln",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund lime-kilns. Others think electric crushers are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed chamber left on East Quay is both a waste and a harbour problem. For example, a burner who "
            "finishes at 05:05 still has nowhere to log a burn if the only offer is a distant electric crusher queue. "
            "Supporters of crushers say a kiln is an ochre photograph. Supporters of kilns say form LK-2, a draw bar, "
            "and a fifteen-day survey keep lime in Chamber 3. "
            "I think governments should fund both, but the kiln must be a published burn, not a Sunday selfie. "
            "In conclusion, a crusher without a kiln still leaves the lime unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form LK-2, a draw bar", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-lime-kiln",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The chamber at your lime-kiln is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the kiln, explain how it affects the night burn, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed chamber at East Quay. "
            "The chamber has been seized since Wednesday, and a website scan after 20:00 was refused. I finish a dawn "
            "burn at 05:05 and now have nowhere to leave a wet log. "
            "Please send a crew to free the chamber, issue form LK-2 at Hatch 2, and keep the Wednesday burn. "
            "Yours faithfully, Saskia"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed chamber at East Quay", "Yours faithfully"],
    },
    {
        "id": "ac-t1-reed-fen",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The graph below shows reed harvest in tonnes at three fens from 2018 to 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The line graph compares reed harvest in tonnes at three fens from 2018 to 2024. Overall, North Fen "
            "produced the most in every year, while the cafe rail stayed smallest after 2021, and 2021 was the quietest "
            "working year at both North and West.\n\n"
            "North Fen rose from 41 tonnes in 2018 to 64 tonnes in 2024, with a dip to 33 tonnes in 2021. "
            "West Fen followed the same shape at a lower level, from 19 tonnes to 26 tonnes. "
            "The cafe rail peaked at 20 tonnes in 2021 and then fell to 7 tonnes. "
            "By 2024 North Fen had more than nine times the cafe rail’s tonnes, whereas 2021 was the only year when the cafe rail briefly overtook West Fen."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["North Fen rose from 41 tonnes", "cafe rail peaked at 20 tonnes"],
    },
    {
        "id": "ac-t2-reed-fen",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund reed-fens. Others think electric trimmers are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed sheaf left on North Fen is both a waste and a harbour problem. For example, a cutter who "
            "finishes at 3:20 still has nowhere to log a cut if the only offer is a distant electric trimmer queue. "
            "Supporters of trimmers say a fen is a russet photograph. Supporters of fens say form RF-9, a reed knife, "
            "and a sixteen-day survey keep reed in Cut 6. "
            "I think governments should fund both, but the fen must be a published cut, not a Sunday selfie. "
            "In conclusion, a trimmer without a fen still leaves the reeds unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form RF-9, a reed knife", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-reed-fen",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The sheaf at your reed-fen is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the fen, explain how it affects the night cut, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed sheaf at North Fen. "
            "The sheaf has been seized since Tuesday, and a website scan after 20:00 was refused. I finish a dusk "
            "cut at 3:20 and now have nowhere to leave a wet log. "
            "Please send a crew to free the sheaf, issue form RF-9 at Hatch 7, and keep the Tuesday cut. "
            "Yours faithfully, Bodil"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed sheaf at North Fen", "Yours faithfully"],
    },
    {
        "id": "ac-t1-brick-clamp",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart below shows brick harvest in tonnes at four clamps in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The bar chart compares brick harvest in tonnes at four clamps in 2024. Overall, South Clamp produced the most "
            "in every quarter, while North Clamp stayed smallest, and Q3 was the quietest season at every site.\n\n"
            "South Clamp peaked at 68 tonnes in Q1 and still led in Q4 with 49 tonnes, falling to 23 tonnes in Q3. "
            "West Clamp followed the same seasonal shape at a lower level, from 29 tonnes to 13 tonnes. "
            "East Clamp and North Clamp remained the two quietest clamps in every quarter. "
            "By Q4 South Clamp had more than six times North Clamp’s tonnes, whereas Q3 compressed all four clamps into a narrow band between 6 and 23 tonnes."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["South Clamp peaked at 68 tonnes", "Q3 compressed all four clamps"],
    },
    {
        "id": "ac-t2-brick-clamp",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund brick-clamps. Others think electric kilns are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed bay left on South Clamp is both a waste and a harbour problem. For example, a setter who "
            "finishes at 8:10 still has nowhere to log a fire if the only offer is a distant electric kiln queue. "
            "Supporters of kilns say a clamp is an umber photograph. Supporters of clamps say form BC-4, a setting bar, "
            "and a seventeen-day survey keep brick in Bay 3. "
            "I think governments should fund both, but the clamp must be a published fire, not a Sunday selfie. "
            "In conclusion, a kiln without a clamp still leaves the bricks unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form BC-4, a setting bar", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-brick-clamp",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The bay at your brick-clamp is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the clamp, explain how it affects the night fire, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed bay at South Clamp. "
            "The bay has been seized since Thursday, and a website scan after 20:00 was refused. I finish a dawn "
            "fire at 8:10 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bay, issue form BC-4 at Hatch 4, and keep the Thursday fire. "
            "Yours faithfully, Yara"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed bay at South Clamp", "Yours faithfully"],
    },
    {
        "id": "ac-t1-peat-bog",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows peat harvest in tonnes at West Bog in 2018 and 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares peat harvest in tonnes at West Bog in 2018 and 2024. Overall, Bank 2 produced the most "
            "in both years, while the cafe rail was the only site that fell, and 2024 was the stronger working year.\n\n"
            "Bank 2 rose from 28 tonnes in 2018 to 47 tonnes in 2024. Hatch 9 more than doubled, from 16 tonnes to 34 tonnes. "
            "The watch hut also rose, from 10 tonnes to 18 tonnes. "
            "By contrast the cafe rail dropped from 21 tonnes to 7 tonnes. "
            "In 2024 Bank 2 held more than six times the cafe rail’s tonnes, whereas in 2018 the cafe rail had still outproduced Hatch 9."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["Bank 2 rose from 28 tonnes", "cafe rail dropped from 21 tonnes"],
    },
    {
        "id": "ac-t2-peat-bog",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund peat-bogs. Others think electric heaters are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed bank left on West Bog is both a waste and a harbour problem. For example, a cutter who "
            "finishes at 10:45 still has nowhere to log a cut if the only offer is a distant electric heater queue. "
            "Supporters of heaters say a bog is a tawny photograph. Supporters of bogs say form PB-5, a peat iron, "
            "and a nineteen-day survey keep peat in Bank 2. "
            "I think governments should fund both, but the bog must be a published cut, not a Sunday selfie. "
            "In conclusion, a heater without a bog still leaves the peat unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form PB-5, a peat iron", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-peat-bog",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The bank at your peat-bog is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the bog, explain how it affects the night cut, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed bank at West Bog. "
            "The bank has been seized since Monday, and a website scan after 20:00 was refused. I finish a dusk "
            "cut at 10:45 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bank, issue form PB-5 at Hatch 9, and keep the Monday cut. "
            "Yours faithfully, Eilidh"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed bank at West Bog", "Yours faithfully"],
    },
    {
        "id": "ac-t1-charcoal-hearth",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The diagram below shows how a charcoal-hearth takes wood from the yard to Ring 5.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The diagram shows how a charcoal-hearth takes wood from the yard to Ring 5. Overall, the process "
            "moves from stacking the wood to logging the fire at the watch hut, with the hearth gate last "
            "among the working stages.\n\n"
            "Wood is first stacked in the yard and covered with turf. Ring 5 is then lit so the charge can draw. "
            "After that, charcoal is drawn at Hatch 1 and the hearth gate is closed. The last recorded "
            "step is a log at the watch hut. The sequence is mechanical rather than decorative: each stage "
            "depends on the one before it, and a missing turf cover stops the hearth from drawing."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["stacked in the yard and covered with turf", "hearth gate last"],
    },
    {
        "id": "ac-t2-charcoal-hearth",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund charcoal-hearths. Others think gas heaters are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed ring left on East Hearth is both a waste and a harbour problem. For example, a collier who "
            "finishes at 11:30 still has nowhere to log a fire if the only offer is a distant gas heater queue. "
            "Supporters of heaters say a hearth is a slate photograph. Supporters of hearths say form CH-8, a charcoal rake, "
            "and a twenty-one-day survey keep charcoal in Ring 5. "
            "I think governments should fund both, but the hearth must be a published fire, not a Sunday selfie. "
            "In conclusion, a heater without a hearth still leaves the charcoal unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form CH-8, a charcoal rake", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-charcoal-hearth",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The ring at your charcoal-hearth is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the hearth, explain how it affects the night fire, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed ring at East Hearth. "
            "The ring has been seized since Saturday, and a website scan after 20:00 was refused. I finish a dawn "
            "fire at 11:30 and now have nowhere to leave a wet log. "
            "Please send a crew to free the ring, issue form CH-8 at Hatch 1, and keep the Saturday fire. "
            "Yours faithfully, Tove"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed ring at East Hearth", "Yours faithfully"],
    },
    {
        "id": "ac-t1-pilchard-palace",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart below shows how pilchard mass was stored at South Palace in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The pie chart shows how pilchard mass was stored at South Palace in 2024. Overall, Cell 7 held more than "
            "half of the store, while the cafe rail kept only a small share.\n\n"
            "Cell 7 accounted for 52%, larger than Bulkhead 8 at 28% and far larger than the cafe rail at 12%. "
            "The lookout porch held 8%. Cell 7 therefore stored more pilchard than Bulkhead 8 and the cafe rail combined, "
            "which shows a working cell rather than a gift-shop tin as the main store."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["Cell 7 accounted for 52%", "cafe rail at 12%"],
    },
    {
        "id": "ac-t2-pilchard-palace",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund pilchard-palaces. Others think freezer units are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed bulkhead left on South Palace is both a waste and a harbour problem. For example, a curer who "
            "finishes at 8:55 still has nowhere to log a press if the only offer is a distant freezer queue. "
            "Supporters of freezers say a palace is a crimson photograph. Supporters of palaces say form PP-9, a pilchard press, "
            "and an eighteen-day survey keep pilchard in Cell 7. "
            "I think governments should fund both, but the palace must be a published press, not a Sunday selfie. "
            "In conclusion, a freezer without a palace still leaves the pilchard unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form PP-9, a pilchard press", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-pilchard-palace",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The bulkhead at your pilchard-palace is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the palace, explain how it affects the night press, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed bulkhead at South Palace. "
            "The bulkhead has been seized since Tuesday, and a website scan after 20:00 was refused. I finish a dawn "
            "press at 8:55 and now have nowhere to leave a wet log. "
            "Please send a crew to free the bulkhead, issue form PP-9 at Bulkhead 8, and keep the Tuesday press. "
            "Yours faithfully, Nerys"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed bulkhead at South Palace", "Yours faithfully"],
    },
    {
        "id": "ac-t1-slate-quarry",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The chart below shows slate harvest in tonnes at four galleries in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The bar chart compares slate harvest in tonnes at four galleries in 2024. Overall, North Gallery produced the most "
            "in every quarter, while the cafe rail stayed smallest, and Q3 was the quietest season at every site.\n\n"
            "North Gallery peaked at 71 tonnes in Q1 and still led in Q4 with 51 tonnes, falling to 24 tonnes in Q3. "
            "West Gallery followed the same seasonal shape at a lower level, from 31 tonnes to 14 tonnes. "
            "East Gallery and the cafe rail remained the two quietest stores in every quarter. "
            "By Q4 North Gallery had more than six times the cafe rail’s tonnes, whereas Q3 compressed all four stores into a narrow band between 7 and 24 tonnes."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["peaked at 71 tonnes in Q1", "falling to 24 tonnes in Q3"],
    },
    {
        "id": "ac-t2-slate-quarry",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund slate-quarries. Others think ceramic tiles are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed adit left on North Gallery is both a waste and a harbour problem. For example, a splitter who "
            "finishes at 2:40 still has nowhere to log a split if the only offer is a distant ceramic-tile queue. "
            "Supporters of tiles say a quarry is a pewter photograph. Supporters of quarries say form SQ-3, a slate chisel, "
            "and a twenty-three-day survey keep slate in Face 6. "
            "I think governments should fund both, but the quarry must be a published split, not a Sunday selfie. "
            "In conclusion, a tile without a quarry still leaves the slate unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form SQ-3, a slate chisel", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-slate-quarry",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The adit at your slate-quarry is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the quarry, explain how it affects the night split, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed adit at North Gallery. "
            "The adit has been seized since Friday, and a website scan after 20:00 was refused. I finish a dawn "
            "split at 2:40 and now have nowhere to leave a wet log. "
            "Please send a crew to free the adit, issue form SQ-3 at Adit 4, and keep the Friday split. "
            "Yours faithfully, Iorwerth"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed adit at North Gallery", "Yours faithfully"],
    },
    {
        "id": "ac-t1-tin-stream",
        "module": "academic",
        "task": "task1",
        "prompt": (
            "The table below shows tin recovered in kilograms at three leats in 2024.\n\n"
            "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
        ),
        "essay": (
            "The table compares tin recovered in kilograms at three leats in 2024. Overall, Sett 9 recovered the most "
            "in every season, the cafe rail stayed smallest, and autumn was the quietest season at every leat.\n\n"
            "Sett 9 peaked at 74 kilograms in spring and still led in winter with 55 kilograms, falling to 28 kilograms in autumn. "
            "Sluice 2 followed the same seasonal shape at a lower level, from 33 kilograms to 18 kilograms. "
            "The cafe rail remained the quietest store in every season. "
            "By winter Sett 9 had more than nine times the cafe rail’s kilograms, whereas autumn compressed all three leats into a narrow band between 4 and 28 kilograms."
        ),
        "human_overall": 7.0,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 7.0,
            "lexical": 7.0,
            "grammar": 7.0,
        },
        "must_quotes": ["peaked at 74 kilograms in spring", "falling to 28 kilograms in autumn"],
    },
    {
        "id": "ac-t2-tin-stream",
        "module": "academic",
        "task": "task2",
        "prompt": "Some people think governments should fund tin-streams. Others think plastic pans are enough. Discuss both views and give your opinion.",
        "essay": (
            "A jammed sluice left on East Leat is both a waste and a harbour problem. For example, a streamer who "
            "finishes at 6:15 still has nowhere to log a wash if the only offer is a distant plastic-pan queue. "
            "Supporters of pans say a stream is an amber photograph. Supporters of streams say form TS-4, a tin shovel, "
            "and a nineteen-day survey keep tin in Sett 9. "
            "I think governments should fund both, but the stream must be a published wash, not a Sunday selfie. "
            "In conclusion, a pan without a stream still leaves the tin unkept after a freeze."
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["form TS-4, a tin shovel", "I think governments should fund both"],
    },
    {
        "id": "gt-t1-tin-stream",
        "module": "general",
        "task": "task1",
        "prompt": (
            "The sluice at your tin-stream is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
            "In your letter: describe the problem with the stream, explain how it affects the night wash, and say what you want the office to do."
        ),
        "essay": (
            "Dear Sir or Madam, I am writing about a jammed sluice at East Leat. "
            "The sluice has been seized since Wednesday, and a website scan after 20:00 was refused. I finish a dawn "
            "stream at 6:15 and now have nowhere to leave a wet log. "
            "Please send a crew to free the sluice, issue form TS-4 at Sluice 2, and keep the Wednesday stream. "
            "Yours faithfully, Gwenael"
        ),
        "human_overall": 6.5,
        "human_criteria": {
            "task_response": 7.0,
            "coherence": 6.5,
            "lexical": 6.5,
            "grammar": 6.5,
        },
        "must_quotes": ["jammed sluice at East Leat", "Yours faithfully"],
    },
]


GOLD_SPEAKING: list[dict[str, Any]] = [
    {
        "id": "sp-p2-mid-6",
        "module": "academic",
        "task": "part2",
        "prompt": (
            "Describe a skill you would like to learn.\n"
            "You should say:\n"
            "- what the skill is\n"
            "- why you want to learn it\n"
            "- how you would learn it\n"
            "- and explain how this skill would help you"
        ),
        "transcript": (
            "I would like to learn pottery because it is relaxing after work. "
            "I would take a weekend class in my city and practise at home. "
            "This skill would help me slow down and also make gifts for friends."
        ),
        "human_overall": 6.0,
        "must_quotes": ["learn pottery because it is relaxing", "weekend class in my city"],
    },
    {
        "id": "sp-p1-thin-5",
        "module": "academic",
        "task": "part1",
        "prompt": "Let's talk about your hometown. What do you like about it?",
        "transcript": "My hometown is nice. I like the food. People is friendly. That is all I think.",
        "human_overall": 5.0,
        "must_quotes": ["People is friendly"],
    },
    {
        "id": "sp-p3-7",
        "module": "academic",
        "task": "part3",
        "prompt": "Do you think schools should spend more time teaching practical skills?",
        "transcript": (
            "I think schools should keep a balance. Academic subjects still matter because they teach people how to "
            "reason, but a short course in cooking or basic finance would help teenagers live independently. "
            "If every hour of science were replaced by a workshop, universities would struggle. "
            "So I would add optional practical modules rather than cut the core curriculum."
        ),
        "human_overall": 7.0,
        "must_quotes": ["keep a balance", "optional practical modules"],
    },
    {
        "id": "sp-full-thin-5",
        "module": "academic",
        "task": "full",
        "prompt": "Full interview about hometown and a skill.",
        "transcript": (
            "My hometown is small. Um I like the park. For the skill I want cooking. I will watch youtube. "
            "It help me eat better. That is it."
        ),
        "human_overall": 5.0,
        "must_quotes": ["I want cooking", "watch youtube"],
    },
]


def all_gold() -> list[dict[str, Any]]:
    return [*GOLD_WRITING, *GOLD_SPEAKING]
