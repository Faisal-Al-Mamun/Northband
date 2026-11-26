export type SpeakingPart = "part1" | "part2" | "part3";

export type SpeakingTopic = { topic: string; examiner: string; questions: string[] };

export type SpeakingSet = {
  id: string;
  title: string;
  part1: SpeakingTopic;
  part1_topics?: SpeakingTopic[];
  part2: { topic: string; examiner: string; bullets: string[]; explain: string };
  part3: { examiner: string; questions: string[] };
};

export const SPEAKING_SETS: SpeakingSet[] = [
  {
    id: "skills",
    title: "Hometown / learning a skill",
    part1: {
      topic: "Let's talk about your hometown.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Where is your hometown?",
        "What do you like most about living there?",
        "Has your hometown changed much in recent years?",
        "Would you like to continue living there in the future?",
      ],
    },
    part2: {
      topic: "Describe a skill you would like to learn.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what the skill is", "why you want to learn it", "how you would learn it"],
      explain: "how this skill would help you",
    },
    part3: {
      examiner:
        "We've been talking about learning a skill, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Do you think schools should spend more time teaching practical skills? Why or why not?",
        "What skills do you think will be most useful in the future?",
        "Is it better to learn a new skill from a teacher or by yourself?",
        "Some people say we should keep learning throughout our lives. Do you agree?",
      ],
    },
  },
  {
    id: "travel",
    title: "Free time / a place to visit",
    part1: {
      topic: "Let's talk about what you do in your free time.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "What do you usually do in your free time?",
        "Did you have the same hobbies when you were a child?",
        "Do you prefer to spend free time alone or with other people?",
        "Is there a new hobby you would like to try?",
      ],
    },
    part2: {
      topic: "Describe a place you would like to visit.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it is", "how you would get there", "what you would do there"],
      explain: "why you would like to visit this place",
    },
    part3: {
      examiner:
        "We've been talking about a place you would like to visit, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Why do you think people enjoy travelling to other countries?",
        "What are the advantages and disadvantages of tourism for a local area?",
        "Do you think it is better to travel independently or on an organised tour?",
        "How might travel change in the next twenty years?",
      ],
    },
  },
  {
    id: "work",
    title: "Work or study / a helpful person",
    part1: {
      topic: "Let's talk about your work or studies.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you work or are you a student?",
        "What do you enjoy most about that?",
        "What is the most difficult part of your work or studies?",
        "What would you like to do in the future?",
      ],
    },
    part2: {
      topic: "Describe a person who has helped you in an important way.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["who this person is", "how they helped you", "when this happened"],
      explain: "why this help was important to you",
    },
    part3: {
      examiner:
        "We've been talking about a person who helped you, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Do you think people are less willing to help others than in the past?",
        "Should helping others be taught in schools?",
        "What are the advantages of volunteering in the community?",
        "Some people prefer to solve problems alone. Is that a good approach?",
      ],
    },
  },
  {
    id: "media",
    title: "Daily news / an interesting book",
    part1: {
      topic: "Let's talk about news and the media.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "How do you usually get the news?",
        "Do you prefer reading the news or watching it?",
        "Is there too much news in daily life?",
        "Did you follow the news when you were younger?",
      ],
    },
    part2: {
      topic: "Describe a book that you found interesting.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what the book was", "when you read it", "what it was about"],
      explain: "why you found it interesting",
    },
    part3: {
      examiner:
        "We've been talking about a book you found interesting, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Do you think people read less than they used to? Why?",
        "Should children be encouraged to read more paper books than screens?",
        "What makes a book become a classic?",
        "How might reading habits change in the next twenty years?",
      ],
    },
  },
  {
    id: "food",
    title: "Food / a memorable meal",
    part1: {
      topic: "Let's talk about food and cooking.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "What kinds of food do you like to eat?",
        "Do you prefer eating at home or in a restaurant?",
        "Did you help with cooking when you were a child?",
        "Is there a dish you would like to learn to cook?",
      ],
    },
    part2: {
      topic: "Describe a memorable meal you have had.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where you had it", "who you were with", "what you ate"],
      explain: "why this meal was memorable",
    },
    part3: {
      examiner: "We've been talking about a meal you remember, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Why do you think people enjoy eating together?",
        "Has the way people eat changed in your country?",
        "Should schools teach children how to cook?",
        "What are the advantages and disadvantages of eating in restaurants?",
      ],
    },
  },
  {
    id: "home",
    title: "Where you live / a neighbour",
    part1: {
      topic: "Let's talk about your home.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you live in a house or an apartment?",
        "What is your favourite room, and why?",
        "Would you like to change anything about your home?",
        "Do you prefer living in a quiet or a busy area?",
      ],
    },
    part2: {
      topic: "Describe a neighbour you know.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["who they are", "how you know them", "what they are like"],
      explain: "how you feel about having this person as a neighbour",
    },
    part3: {
      examiner: "We've been talking about neighbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Do you think it is important to know your neighbours?",
        "How have neighbourhoods changed compared with the past?",
        "What makes a community a good place to live?",
        "Should cities design more shared spaces for residents?",
      ],
    },
  },
  {
    id: "sport",
    title: "Sport / a public event",
    part1: {
      topic: "Let's talk about sport and exercise.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you play any sports?",
        "How often do you exercise?",
        "Did you do sport at school?",
        "Is there a sport you would like to try?",
      ],
    },
    part2: {
      topic: "Describe a public event you attended.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what the event was", "where it was", "who you went with"],
      explain: "why you remember this event",
    },
    part3: {
      examiner: "We've been talking about a public event, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Why do people enjoy large public events?",
        "Should governments spend money on sports facilities?",
        "Do you think watching sport is as valuable as playing it?",
        "How might big events affect a local area?",
      ],
    },
  },
  {
    id: "weather",
    title: "Weather / a season you like",
    part1: {
      topic: "Let's talk about the weather.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "What is the weather like where you live?",
        "Do you prefer hot weather or cold weather?",
        "Does the weather affect your mood?",
        "What do you like to do on a rainy day?",
      ],
    },
    part2: {
      topic: "Describe a season you enjoy.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["which season it is", "what the weather is like", "what you usually do then"],
      explain: "why you enjoy this season",
    },
    part3: {
      examiner: "We've been talking about seasons and weather, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "How does weather affect the way people live in your country?",
        "Do you think people worry more about climate than in the past?",
        "Should individuals or governments do more to protect the environment?",
        "How might daily life change if summers become much hotter?",
      ],
    },
  },
  {
    id: "college",
    title: "Work or college / a course you took",
    part1: {
      topic: "Let's talk about work or college.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you work, or are you studying at the moment?",
        "What do you like most about that?",
        "Would you like to change what you do in the future?",
        "Is it easy to find training where you live?",
      ],
    },
    part2: {
      topic: "Describe a course or training programme you have taken.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "where you took it", "what you had to do"],
      explain: "why this course was useful to you",
    },
    part3: {
      examiner:
        "We've been talking about a course you took, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Do you think apprenticeships are more useful than university degrees?",
        "Should employers pay for adult training?",
        "What makes a training course successful?",
        "How might work-based learning change in the next twenty years?",
      ],
    },
  },
  {
    id: "harbour",
    title: "Transport / a journey at night",
    part1: {
      topic: "Let's talk about how you travel.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "How do you usually get to work or college?",
        "Do you ever travel late at night?",
        "Is public transport reliable where you live?",
        "Would you rather walk, cycle, or take a bus?",
      ],
    },
    part2: {
      topic: "Describe a journey you made at night.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where you were going", "how you travelled", "who you were with"],
      explain: "why you remember this journey",
    },
    part3: {
      examiner:
        "We've been talking about a night journey, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities run night buses even when they lose money?",
        "What problems do shift workers face when the last train has gone?",
        "Do tourist services help or harm people who live in a harbour city?",
        "How might night travel change in the next twenty years?",
      ],
    },
  },
  {
    id: "museum",
    title: "Museums / a talk you attended",
    part1: {
      topic: "Let's talk about museums and galleries.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you enjoy visiting museums?",
        "Did you go to museums when you were a child?",
        "What kind of exhibition would you like to see?",
        "Are museums free where you live?",
      ],
    },
    part2: {
      topic: "Describe a talk or exhibition you attended.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was about", "where it was", "who you went with"],
      explain: "why you remember this talk or exhibition",
    },
    part3: {
      examiner:
        "We've been talking about a talk you attended, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities spend public money on galleries as well as flood gates?",
        "What makes a museum visit useful rather than just a photograph?",
        "Do evening talks help people who work during the day?",
        "How might museums change if more tickets move online?",
      ],
    },
  },
  {
    id: "neighbour",
    title: "Neighbours / a time you helped someone",
    part1: {
      topic: "Let's talk about your neighbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you know the people who live near you?",
        "How often do you speak to your neighbours?",
        "Is it easy to ask a neighbour for help where you live?",
        "Would you like to know your neighbours better?",
      ],
    },
    part2: {
      topic: "Describe a time you helped a neighbour or someone in your community.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["who the person was", "what help they needed", "what you did"],
      explain: "why this help mattered",
    },
    part3: {
      examiner:
        "We've been talking about helping a neighbour, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should neighbours be expected to help each other, or is that a job for the council?",
        "What makes a community kitchen useful rather than a Saturday photograph?",
        "Do evening services help people who finish a shift after the last bus?",
        "How might neighbours stay in touch if more tickets and forms move online?",
      ],
    },
  },
  {
    id: "nightbus",
    title: "Transport / a time you waited after dark",
    part1: {
      topic: "Let's talk about travelling after dark.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you often travel after it gets dark?",
        "Is the last bus or train reliable where you live?",
        "Do you prefer to walk or wait at a stop at night?",
        "Has night travel changed in your town in recent years?",
      ],
    },
    part2: {
      topic: "Describe a time you waited for a bus or train after dark.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where you were going", "how long you waited", "what the stop was like"],
      explain: "how you felt about that wait",
    },
    part3: {
      examiner:
        "We've been talking about waiting after dark, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities light the last 80 metres to a door, or only the tourist street?",
        "What makes a night bus useful rather than a festival photograph?",
        "Do night nurseries help people who finish a shift after the last bus?",
        "How might night travel change if more tickets move online?",
      ],
    },
  },
  {
    id: "heatshade",
    title: "Weather / a place with shade",
    part1: {
      topic: "Let's talk about hot weather.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Is it often hot where you live?",
        "What do you do when the afternoon is too hot?",
        "Are there trees or shade on your street?",
        "Has summer weather changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you go when you need shade or cool air.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it is", "when you go there", "what you do there"],
      explain: "why this place feels cooler than the street",
    },
    part3: {
      examiner:
        "We've been talking about finding shade, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities plant trees on hot streets, or only paint cool roofs?",
        "Who should water a new tree in the first three years?",
        "Do heatwaves change how people travel to work?",
        "How might daily life change if nights stay warm?",
      ],
    },
  },
  {
    id: "raingarden",
    title: "Environment / a planted street",
    part1: {
      topic: "Let's talk about plants in your street.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Are there trees or planted beds near your home?",
        "Who looks after them?",
        "Do you notice when a pit is dry?",
        "Has your street changed after heavy rain in recent years?",
      ],
    },
    part2: {
      topic: "Describe a planted place in your town that is meant to handle rain or heat.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it is", "what it looks like", "how people use it"],
      explain: "whether you think it actually works",
    },
    part3: {
      examiner:
        "We've been talking about planted streets, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities build rain gardens, or only paint drains and roofs?",
        "Who should water a new shade tree in the first three years?",
        "Do flooded kerbs change how people wait for a bus?",
        "How might streets change if storms become more common?",
      ],
    },
  },
  {
    id: "mistkiosk",
    title: "Travel / a hot place you wait",
    part1: {
      topic: "Let's talk about waiting for transport.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "How do you usually travel to work or class?",
        "Is there shade at your nearest stop?",
        "What do you do when a stop is too hot?",
        "Has summer waiting changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you wait that is often too hot.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it is", "when you wait there", "what you do while you wait"],
      explain: "whether anything has been done to make it cooler",
    },
    part3: {
      examiner:
        "We've been talking about waiting in the heat, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund mist kiosks at stops, or only plant trees?",
        "Who should inspect a spray ring every week?",
        "Do heatwaves change how people wait for a bus?",
        "How might daily travel change if nights stay warm?",
      ],
    },
  },
  {
    id: "nightlocker",
    title: "Travel / something you leave overnight",
    part1: {
      topic: "Let's talk about leaving things at work.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you leave a bag or helmet anywhere during the day?",
        "Is it easy to store things at a station?",
        "What would you do if a locker was jammed?",
        "Has storage at stops changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you need to leave in a safe place overnight.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it is", "where you leave it", "how you keep it safe"],
      explain: "whether the place is good enough after dark",
    },
    part3: {
      examiner:
        "We've been talking about leaving things overnight, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund night lockers for shift workers, or only bike lanes?",
        "Who should issue a locker code — a hospital desk or a depot?",
        "Do theft fears change how people cycle at night?",
        "How might travel change if lockers stay closed after 16:00?",
      ],
    },
  },
  {
    id: "communityfridge",
    title: "Food / something you share with neighbours",
    part1: {
      topic: "Let's talk about sharing food.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you share leftover food where you live?",
        "Is it easy to find a community fridge?",
        "What would you do if a fridge latch was jammed?",
        "Has food sharing changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have shared with a neighbour.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "who you shared it with", "how you kept it safe"],
      explain: "whether sharing food is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about sharing food, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund community fridges, or only food banks?",
        "Who should issue a fridge key — a bakery desk or a council hatch?",
        "Do waste fears change how people share leftover food?",
        "How might neighbourhoods change if fridges stay closed after 17:00?",
      ],
    },
  },
  {
    id: "repaircafe",
    title: "Objects / something you repaired",
    part1: {
      topic: "Let's talk about repairing things.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you repair broken things where you live?",
        "Is it easy to find a repair café?",
        "What would you do if a vice was jammed?",
        "Has repairing things changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have repaired or wanted to repair.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "how you tried to fix it", "who helped you"],
      explain: "whether repairing things is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about repairing things, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund repair cafés, or only new-buy vouchers?",
        "Who should issue a tool key — a loft desk or a council hatch?",
        "Do waste fears change how people repair everyday objects?",
        "How might neighbourhoods change if lofts stay closed after 08:50?",
      ],
    },
  },
  {
    id: "cargohub",
    title: "Transport / something you moved on a bike",
    part1: {
      topic: "Let's talk about carrying things.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you carry shopping or tools on a bike?",
        "Is it easy to find a cargo-bike hub?",
        "What would you do if a hitch was jammed?",
        "Has local delivery changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have moved without a car.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "how you moved it", "who helped you"],
      explain: "whether moving things without a van is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about moving things without a car, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund cargo-bike hubs, or only van vouchers?",
        "Who should issue a hitch key — a yard desk or a council hatch?",
        "Do traffic fears change how people move crates after dark?",
        "How might neighbourhoods change if yards stay closed after 07:15?",
      ],
    },
  },
  {
    id: "washhouse",
    title: "Home / something you washed",
    part1: {
      topic: "Let's talk about washing clothes.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you wash clothes where you live?",
        "Is it easy to find a community wash-house?",
        "What would you do if a dryer was jammed?",
        "Has laundry changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have washed or wanted to wash away from home.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "where you washed it", "who helped you"],
      explain: "whether washing things away from home is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about washing clothes, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund community wash-houses, or only home machines?",
        "Who should issue a dryer card — a stack desk or a council window?",
        "Do cost fears change how people wash after dark?",
        "How might neighbourhoods change if stacks stay closed after 05:45?",
      ],
    },
  },
  {
    id: "nightkiln",
    title: "Art / something you fired or made",
    part1: {
      topic: "Let's talk about making things with clay.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you make things with clay where you live?",
        "Is it easy to find a night kiln?",
        "What would you do if a glaze was jammed?",
        "Has pottery changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have made or wanted to fire away from home.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "where you fired it", "who helped you"],
      explain: "whether firing things away from home is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about making things with clay, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund night kilns, or only home ovens?",
        "Who should issue a glaze card — a studio desk or a council hatch?",
        "Do cost fears change how people fire pots after dark?",
        "How might neighbourhoods change if studios stay closed after 09:20?",
      ],
    },
  },
  {
    id: "nightdome",
    title: "Science / something you watched in the sky",
    part1: {
      topic: "Let's talk about looking at the night sky.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you look at stars where you live?",
        "Is it easy to find a night observatory?",
        "What would you do if a lens was jammed?",
        "Has stargazing changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have watched in the sky away from home.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "where you watched it", "who helped you"],
      explain: "whether watching the sky away from home is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about looking at the night sky, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should cities fund night observatories, or only home binoculars?",
        "Who should issue a lens card — a dome desk or a council hatch?",
        "Do light fears change how people watch the sky after dark?",
        "How might neighbourhoods change if domes stay closed after 10:05?",
      ],
    },
  },
  {
    id: "glacierstake",
    title: "Science / something you measured outdoors",
    part1: {
      topic: "Let's talk about measuring things outdoors.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you measure anything outdoors where you live?",
        "Is it easy to visit a field camp?",
        "What would you do if a measuring rod was jammed?",
        "Has outdoor science changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have measured or wanted to measure away from home.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "where you measured it", "who helped you"],
      explain: "whether measuring things away from home is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about measuring things outdoors, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund glacier-field camps, or only satellite photos?",
        "Who should issue a mass-balance card — a camp desk or a city office?",
        "Do cost fears change how people do field science at dawn?",
        "How might labs change if camps stay unread after 06:15?",
      ],
    },
  },
  {
    id: "handloom",
    title: "Work / something you made with cloth",
    part1: {
      topic: "Let's talk about making cloth.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you make or mend cloth where you live?",
        "Is it easy to visit a mill?",
        "What would you do if a loom was jammed?",
        "Has making cloth changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe something you have made or wanted to weave away from home.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["what it was", "where you made it", "who helped you"],
      explain: "whether making cloth away from home is easy after work",
    },
    part3: {
      examiner:
        "We've been talking about making cloth, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund hand-loom mills, or only factories?",
        "Who should issue a loom card — a mill desk or a city office?",
        "Do cost fears change how people weave at dawn?",
        "How might streets change if mills stay unread after 07:05?",
      ],
    },
  },
  {
    id: "seagrass",
    title: "The environment / a place of water",
    part1: {
      topic: "Let's talk about the sea.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you live near the sea or a river?",
        "Is it easy to visit a meadow or beach?",
        "What would you do if you saw a damaged plant in the water?",
        "Has the coast near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place of water you have visited or wanted to protect.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what you saw there", "who you went with"],
      explain: "whether that place is easy to keep healthy after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about the sea, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments restore seagrass meadows, or only build seawalls?",
        "Who should log a dive — a field scientist or a city office?",
        "Do cost fears change how people protect coasts?",
        "How might harbours change if meadows stay unsurveyed after 6:40?",
      ],
    },
  },
  {
    id: "fogsignal",
    title: "The environment / a place of weather",
    part1: {
      topic: "Let's talk about weather.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you live somewhere that gets fog or rain?",
        "Is it easy to travel when the weather is poor?",
        "What would you do if a warning light failed near you?",
        "Has the weather near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where the weather made travel difficult.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what the weather was like", "who you were with"],
      explain: "whether that place is easy to keep safe after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about weather, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund fog-signal stations, or only GPS charts?",
        "Who should log a night watch — a keeper or a city office?",
        "Do cost fears change how people protect shipping?",
        "How might harbours change if horns stay uninspected after 4:05?",
      ],
    },
  },
  {
    id: "icehouse",
    title: "The environment / a place of food",
    part1: {
      topic: "Let's talk about food stores.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you keep food cold at home?",
        "Is it easy to store food when the weather is hot?",
        "What would you do if a freezer failed near you?",
        "Has food storage near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where food was stored for later use.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about food stores, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund ice-houses, or only electric freezers?",
        "Who should log a night cut — a fisher or a city office?",
        "Do cost fears change how people keep food after a freeze?",
        "How might harbours change if houses stay uninspected after 5:10?",
      ],
    },
  },
  {
    id: "ropewalk",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about traditional work.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you know any traditional jobs near you?",
        "Is it easy to keep old skills alive?",
        "What would you do if a local workshop closed?",
        "Has work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people made something by hand.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was made there", "who worked there"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about traditional work, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund rope-walks, or only steel cables?",
        "Who should log a night lay — a walker or a city office?",
        "Do cost fears change how people keep harbour skills?",
        "How might harbours change if walks stay uninspected after 6:20?",
      ],
    },
  },
  {
    id: "oysterbed",
    title: "The environment / a place of food",
    part1: {
      topic: "Let's talk about seafood.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you eat seafood at home?",
        "Is it easy to buy fresh fish near you?",
        "What would you do if a local fish stall closed?",
        "Has food from the sea near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where seafood was gathered or stored.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was gathered there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about seafood, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund oyster-beds, or only imported frozen packs?",
        "Who should log a night seed — a fisher or a city office?",
        "Do cost fears change how people keep seafood after a freeze?",
        "How might harbours change if beds stay uninspected after 7:15?",
      ],
    },
  },
  {
    id: "saltpan",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about salt and food.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you use salt when you cook?",
        "Is it easy to buy local food near you?",
        "What would you do if a local food mill closed?",
        "Has food work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people made or stored a basic food.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was made or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about salt and food, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund salt-pans, or only imported table packs?",
        "Who should log a night cut — a walker or a city office?",
        "Do cost fears change how people keep basic food after a freeze?",
        "How might harbours change if pans stay uninspected after 8:40?",
      ],
    },
  },
  {
    id: "tidemill",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about mills and food.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you use flour when you cook?",
        "Is it easy to buy local grain near you?",
        "What would you do if a local mill closed?",
        "Has food work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people ground or stored grain.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was ground or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about mills and food, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund tide-mills, or only electric grinders?",
        "Who should log a night grind — a miller or a city office?",
        "Do cost fears change how people keep grain after a freeze?",
        "How might harbours change if mills stay uninspected after 9:25?",
      ],
    },
  },
  {
    id: "oasthouse",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about hops and food.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you drink tea or beer at home?",
        "Is it easy to buy local hops or herbs near you?",
        "What would you do if a local food kiln closed?",
        "Has food work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people dried or stored a crop.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was dried or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about hops and food, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund oast-houses, or only electric driers?",
        "Who should log a night pick — a picker or a city office?",
        "Do cost fears change how people keep hops after a freeze?",
        "How might harbours change if oasts stay uninspected after 6:50?",
      ],
    },
  },
  {
    id: "ciderpress",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about apples and food.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you drink juice or cider at home?",
        "Is it easy to buy local apples or juice near you?",
        "What would you do if a local food press closed?",
        "Has food work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people pressed or stored fruit.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was pressed or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about apples and food, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund cider-presses, or only electric juicers?",
        "Who should log a night mill — a presser or a city office?",
        "Do cost fears change how people keep juice after a freeze?",
        "How might harbours change if presses stay uninspected after 4:40?",
      ],
    },
  },
  {
    id: "osierholt",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about willow and craft.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you use baskets or willow at home?",
        "Is it easy to buy local rods or withies near you?",
        "What would you do if a local osier-holt closed?",
        "Has craft work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people cut or stored willow.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was cut or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about willow and craft, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund osier-holts, or only electric splitters?",
        "Who should log a night cut — a cutter or a city office?",
        "Do cost fears change how people keep withies after a freeze?",
        "How might harbours change if holts stay uninspected after 7:15?",
      ],
    },
  },
  {
    id: "limekiln",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about stone and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice lime or stone buildings near you?",
        "Is it easy to visit a working quay or kiln near you?",
        "What would you do if a local lime-kiln closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people burned or stored lime.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was burned or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about stone and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund lime-kilns, or only electric crushers?",
        "Who should log a night burn — a burner or a city office?",
        "Do cost fears change how people keep lime after a freeze?",
        "How might harbours change if kilns stay uninspected after 5:05?",
      ],
    },
  },
  {
    id: "reedfen",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about reeds and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice reed or thatch buildings near you?",
        "Is it easy to visit a working quay or fen near you?",
        "What would you do if a local reed-fen closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people cut or stored reed.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was cut or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about reeds and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund reed-fens, or only electric trimmers?",
        "Who should log a night cut — a cutter or a city office?",
        "Do cost fears change how people keep reed after a freeze?",
        "How might harbours change if fens stay uninspected after 3:20?",
      ],
    },
  },
  {
    id: "brickclamp",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about brick and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice brick or clamp buildings near you?",
        "Is it easy to visit a working quay or clamp near you?",
        "What would you do if a local brick-clamp closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people fired or stored brick.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was fired or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about brick and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund brick-clamps, or only electric kilns?",
        "Who should log a night fire — a setter or a city office?",
        "Do cost fears change how people keep brick after a freeze?",
        "How might harbours change if clamps stay uninspected after 8:10?",
      ],
    },
  },
  {
    id: "peatbog",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about peat and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice peat or bog land near you?",
        "Is it easy to visit a working quay or bog near you?",
        "What would you do if a local peat-bog closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people cut or stored peat.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was cut or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about peat and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund peat-bogs, or only electric heaters?",
        "Who should log a night cut — a cutter or a city office?",
        "Do cost fears change how people keep peat after a freeze?",
        "How might harbours change if bogs stay uninspected after 10:45?",
      ],
    },
  },
  {
    id: "charcoalhearth",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about charcoal and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice charcoal or hearth work near you?",
        "Is it easy to visit a working quay or hearth near you?",
        "What would you do if a local charcoal-hearth closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people fired or stored charcoal.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was fired or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about charcoal and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund charcoal-hearths, or only gas heaters?",
        "Who should log a night fire — a collier or a city office?",
        "Do cost fears change how people keep charcoal after a freeze?",
        "How might harbours change if hearths stay uninspected after 11:30?",
      ],
    },
  },
  {
    id: "pilchardpalace",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about pilchards and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice pilchard or palace work near you?",
        "Is it easy to visit a working quay or palace near you?",
        "What would you do if a local pilchard-palace closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people pressed or stored pilchard.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was pressed or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about pilchards and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund pilchard-palaces, or only freezer units?",
        "Who should log a night press — a curer or a city office?",
        "Do cost fears change how people keep pilchard after a freeze?",
        "How might harbours change if palaces stay uninspected after 8:55?",
      ],
    },
  },
  {
    id: "slatequarry",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about slate and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice slate or quarry work near you?",
        "Is it easy to visit a working quay or quarry near you?",
        "What would you do if a local slate-quarry closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people split or stored slate.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was split or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about slate and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund slate-quarries, or only ceramic tiles?",
        "Who should log a night split — a splitter or a city office?",
        "Do cost fears change how people keep slate after a freeze?",
        "How might harbours change if quarries stay uninspected after 2:40?",
      ],
    },
  },
  {
    id: "tinstream",
    title: "The environment / a place of work",
    part1: {
      topic: "Let's talk about tin and harbours.",
      examiner: "Now, in this first part, I'd like to ask you some questions about yourself.",
      questions: [
        "Do you notice tin or stream work near you?",
        "Is it easy to visit a working quay or leat near you?",
        "What would you do if a local tin-stream closed?",
        "Has harbour work near you changed in recent years?",
      ],
    },
    part2: {
      topic: "Describe a place you have visited where people streamed or stored tin.",
      examiner:
        "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. Before you talk, you will have one minute to think about what you are going to say. You can make some notes if you wish. Do you understand?",
      bullets: ["where it was", "what was streamed or stored there", "who used it"],
      explain: "whether that place is easy to keep useful after busy weekends",
    },
    part3: {
      examiner:
        "We've been talking about tin and harbours, and I'd like to discuss with you one or two more general questions related to this.",
      questions: [
        "Should governments fund tin-streams, or only plastic pans?",
        "Who should log a night wash — a streamer or a city office?",
        "Do cost fears change how people keep tin after a freeze?",
        "How might harbours change if streams stay uninspected after 6:15?",
      ],
    },
  },
];

const PART1_EXAMINER = "Now, in this first part, I'd like to ask you some questions about yourself.";

const EXTRA_PART1: SpeakingTopic[] = [
  {
    topic: "Let's talk about your daily routine.",
    examiner: PART1_EXAMINER,
    questions: [
      "What time do you usually get up?",
      "Is your weekday different from your weekend?",
      "Do you prefer mornings or evenings?",
    ],
  },
  {
    topic: "Let's talk about friends.",
    examiner: PART1_EXAMINER,
    questions: [
      "How often do you see your friends?",
      "What do you usually do together?",
      "Have your friendships changed since childhood?",
    ],
  },
];

export function part1Topics(set: SpeakingSet): SpeakingTopic[] {
  if (set.part1_topics?.length) return set.part1_topics;
  return [set.part1, ...EXTRA_PART1];
}

export const SPEAK_LIMITS: Record<SpeakingPart, number> = {
  part1: 5 * 60,
  part2: 2 * 60,
  part3: 5 * 60,
};

export function formatSpeakingPrompt(part: SpeakingPart, set: SpeakingSet): string {
  if (part === "part1") {
    return part1Topics(set)
      .map((topic) => [topic.topic, ...topic.questions.map((item) => `- ${item}`)].join("\n"))
      .join("\n\n");
  }
  if (part === "part2") {
    return [
      set.part2.topic,
      "You should say:",
      ...set.part2.bullets.map((item) => `- ${item}`),
      `- and explain ${set.part2.explain}`,
    ].join("\n");
  }
  return set.part3.questions.map((item) => `- ${item}`).join("\n");
}

export function examinerLine(part: SpeakingPart, set: SpeakingSet): string {
  if (part === "part1") return set.part1.examiner;
  if (part === "part2") return set.part2.examiner;
  return set.part3.examiner;
}

export function speakingQuestions(part: SpeakingPart, set: SpeakingSet): string[] {
  if (part === "part1") {
    return part1Topics(set).flatMap((topic) => topic.questions);
  }
  if (part === "part3") return set.part3.questions;
  return [];
}

export function part1TopicAt(set: SpeakingSet, questionIndex: number): SpeakingTopic | null {
  const topics = part1Topics(set);
  let cursor = 0;
  for (const topic of topics) {
    const next = cursor + topic.questions.length;
    if (questionIndex < next) return topic;
    cursor = next;
  }
  return topics[0] || null;
}

export function packFromCues(cues: unknown, fallback: SpeakingSet): SpeakingSet {
  if (!cues || typeof cues !== "object") return fallback;
  const raw = cues as Record<string, unknown>;
  const part1 = raw.part1;
  if (part1 && typeof part1 === "object" && !Array.isArray(part1) && "questions" in part1) {
    return {
      id: String(raw.id || fallback.id),
      title: String(raw.title || "Mock interview"),
      part1: part1 as SpeakingSet["part1"],
      part1_topics: Array.isArray(raw.part1_topics) ? (raw.part1_topics as SpeakingSet["part1_topics"]) : undefined,
      part2: (raw.part2 as SpeakingSet["part2"]) || fallback.part2,
      part3: (raw.part3 as SpeakingSet["part3"]) || fallback.part3,
    };
  }
  const p1 = String(raw.part1 || "").trim();
  const p2 = String(raw.part2 || "").trim();
  const p3 = String(raw.part3 || "").trim();
  if (!p1 && !p2 && !p3) return fallback;
  const part2Topic = p2.split(/You should say/i)[0].trim() || fallback.part2.topic;
  return {
    id: "mock",
    title: "Mock interview",
    part1: {
      topic: p1 || fallback.part1.topic,
      examiner: fallback.part1.examiner,
      questions: p1 ? [p1] : fallback.part1.questions,
    },
    part2: {
      topic: part2Topic,
      examiner: fallback.part2.examiner,
      bullets: fallback.part2.bullets,
      explain: fallback.part2.explain,
    },
    part3: {
      examiner: fallback.part3.examiner,
      questions: p3 ? p3.split(/(?<=\?)\s+/).filter(Boolean) : fallback.part3.questions,
    },
  };
}

const CANNED_SPEAK = [
  "in this modern era",
  "in this day and age",
  "double-edged sword",
  "every coin has two sides",
  "it is a well-known fact",
  "with the rapid development",
  "to recapitulate",
  "in a nutshell",
  "last but not least",
  "as we all know",
];

export function part2Canned(transcript: string) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  const lowered = transcript.toLowerCase();
  const hits = CANNED_SPEAK.filter((phrase) => lowered.includes(phrase));
  return { canned: words.length >= 40 && hits.length >= 2, phrases: hits };
}

export function fillerDensity(transcript: string) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  const fillers = ["um", "uh", "er", "erm", "like", "you know", "i mean", "kind of", "sort of", "basically"];
  const lowered = ` ${transcript.toLowerCase()} `;
  let count = 0;
  for (const filler of fillers) {
    count += lowered.split(` ${filler} `).length - 1;
  }
  const per100 = words.length ? (count / words.length) * 100 : 0;
  return { count, per100, high: words.length >= 40 && per100 >= 12 };
}

export function part1TooShort(transcript: string, minWords = 30) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  return { tooShort: words.length > 0 && words.length < minWords, words: words.length };
}

export function part3TooShort(transcript: string, minWords = 40) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  return { tooShort: words.length > 0 && words.length < minWords, words: words.length };
}

export function part2TooShort(transcript: string, minWords = 80) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  return { tooShort: words.length > 0 && words.length < minWords, words: words.length };
}

export function speechRate(transcript: string, durationSeconds: number) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  const wpm = durationSeconds > 0 ? (words.length / durationSeconds) * 60 : 0;
  const ready = words.length >= 40 && durationSeconds >= 20;
  return {
    words: words.length,
    wpm,
    slow: ready && wpm > 0 && wpm < 70,
    rushed: ready && wpm >= 190,
  };
}

export function part2OffTopic(transcript: string, set: SpeakingSet) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  if (words.length < 40) return { offTopic: false };
  const prompt = [set.part2.topic, ...set.part2.bullets, set.part2.explain].join(" ");
  const boilerplate = new Set([
    "describe",
    "explain",
    "include",
    "following",
    "should",
    "would",
    "could",
    "about",
    "what",
    "when",
    "where",
    "which",
    "their",
    "there",
    "this",
    "that",
    "with",
    "from",
    "have",
    "been",
  ]);
  const topicKeys = (prompt.toLowerCase().match(/\b[\w']{4,}\b/g) || [])
    .filter((tok) => !boilerplate.has(tok))
    .slice(0, 12);
  if (topicKeys.length < 3) return { offTopic: false };
  const lowered = transcript.toLowerCase();
  const spoken = lowered.match(/\b[\w']{4,}\b/g) || [];
  const hits = topicKeys.filter((tok) => {
    if (lowered.includes(tok)) return true;
    const stem = tok.slice(0, 4);
    return spoken.some((word) => word.startsWith(stem) || word.includes(stem));
  }).length;
  return { offTopic: hits / topicKeys.length < 0.2 };
}

export function part3Abstract(transcript: string) {
  const words = transcript.trim().split(/\s+/).filter(Boolean);
  if (words.length < 40) return { tooPersonal: false, ready: false };
  const lowered = transcript.toLowerCase();
  const personal = (lowered.match(/\b(i|my|me|we|our)\b/g) || []).length;
  const abstract = /people|society|government|generally|in general|countries|communities/.test(lowered);
  return { tooPersonal: personal >= 6 && !abstract, ready: true };
}

export function cueCoverage(notes: string, set: SpeakingSet) {
  const lowered = notes.toLowerCase();
  const cues = [...set.part2.bullets, set.part2.explain];
  const missing = cues.filter((cue) => {
    const tokens = cue
      .toLowerCase()
      .split(/\s+/)
      .filter((token) => token.length > 3);
    return tokens.length > 0 && !tokens.some((token) => lowered.includes(token));
  });
  return { missing, covered: cues.length - missing.length, total: cues.length };
}

export function formatFullSpeakingPrompt(set: SpeakingSet): string {
  return [
    "Part 1 — Interview",
    formatSpeakingPrompt("part1", set),
    "",
    "Part 2 — Long turn",
    formatSpeakingPrompt("part2", set),
    "",
    "Part 3 — Discussion",
    formatSpeakingPrompt("part3", set),
  ].join("\n");
}
