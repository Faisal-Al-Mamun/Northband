export type VisualKind = "line" | "bar" | "pie" | "table" | "map" | "process" | "combo";

export type VisualSeries = {
  key: string;
  label: string;
  color: string;
};

export type TaskVisualSpec = {
  id: string;
  kind: VisualKind;
  title: string;
  yLabel?: string;
  xKey?: string;
  series?: VisualSeries[];
  rows?: Record<string, string | number>[];
  locations?: { id: string; label: string; x: number; y: number; note?: string }[];
  before?: { id: string; label: string; x: number; y: number; note?: string }[];
  after?: { id: string; label: string; x: number; y: number; note?: string }[];
  steps?: { id: string; label: string; note?: string }[];
  panels?: TaskVisualSpec[];
};

const HOUSEHOLDS: TaskVisualSpec = {
  id: "households-ew",
  kind: "line",
  title: "Households in owned and rented accommodation, England and Wales, 1918–2011",
  yLabel: "Percentage of households",
  xKey: "year",
  series: [
    { key: "Owned", label: "Owned", color: "#1b4d4a" },
    { key: "Rented", label: "Rented", color: "#8a6328" },
  ],
  rows: [
    { year: "1918", Owned: 23, Rented: 77 },
    { year: "1939", Owned: 32, Rented: 68 },
    { year: "1953", Owned: 32, Rented: 68 },
    { year: "1961", Owned: 42, Rented: 58 },
    { year: "1971", Owned: 50, Rented: 50 },
    { year: "1981", Owned: 58, Rented: 42 },
    { year: "1991", Owned: 67, Rented: 33 },
    { year: "2001", Owned: 69, Rented: 31 },
    { year: "2011", Owned: 64, Rented: 36 },
  ],
};

const ENERGY: TaskVisualSpec = {
  id: "energy-2020",
  kind: "bar",
  title: "Share of energy use by sector, 2020",
  yLabel: "Percentage of total energy use",
  xKey: "sector",
  series: [{ key: "Share", label: "Share", color: "#1b4d4a" }],
  rows: [
    { sector: "Transport", Share: 29 },
    { sector: "Industry", Share: 25 },
    { sector: "Residential", Share: 22 },
    { sector: "Commercial", Share: 15 },
    { sector: "Agriculture & other", Share: 9 },
  ],
};

const ENERGY_MIX: TaskVisualSpec = {
  id: "energy-mix-2000-2020",
  kind: "bar",
  title: "Energy produced by source in a European country, 2000 and 2020",
  yLabel: "Percentage of total energy produced",
  xKey: "source",
  series: [
    { key: "y2000", label: "2000", color: "#1b4d4a" },
    { key: "y2020", label: "2020", color: "#8a6328" },
  ],
  rows: [
    { source: "Coal", y2000: 42, y2020: 18 },
    { source: "Gas", y2000: 28, y2020: 31 },
    { source: "Nuclear", y2000: 22, y2020: 21 },
    { source: "Renewables", y2000: 8, y2020: 30 },
  ],
};

const INTERNET: TaskVisualSpec = {
  id: "internet-users",
  kind: "line",
  title: "Internet users as a percentage of the population, 2000–2020",
  yLabel: "Percentage of population",
  xKey: "year",
  series: [
    { key: "UK", label: "UK", color: "#1b4d4a" },
    { key: "USA", label: "USA", color: "#8a6328" },
    { key: "China", label: "China", color: "#3d6b7a" },
  ],
  rows: [
    { year: "2000", UK: 27, USA: 43, China: 2 },
    { year: "2005", UK: 70, USA: 68, China: 9 },
    { year: "2010", UK: 85, USA: 72, China: 34 },
    { year: "2015", UK: 92, USA: 75, China: 50 },
    { year: "2020", UK: 95, USA: 89, China: 70 },
  ],
};

const LIBRARY_VISITS: TaskVisualSpec = {
  id: "library-visits",
  kind: "pie",
  title: "Reasons for visiting a public library (survey of 1,000 adults)",
  xKey: "reason",
  series: [{ key: "Percent", label: "Percent", color: "#1b4d4a" }],
  rows: [
    { reason: "Borrow books", Percent: 38 },
    { reason: "Study / work", Percent: 24 },
    { reason: "Use computers", Percent: 18 },
    { reason: "Children’s activities", Percent: 12 },
    { reason: "Other", Percent: 8 },
  ],
};

const CATALOG: { spec: TaskVisualSpec; tests: RegExp[] }[] = [
  {
    spec: HOUSEHOLDS,
    tests: [/household/i, /owned and rented/i, /england and wales/i, /1918/],
  },
  {
    spec: ENERGY_MIX,
    tests: [/energy produced/i, /coal, gas, nuclear/i, /2000 and 2020/],
  },
  {
    spec: ENERGY,
    tests: [/energy use/i, /by sector/i],
  },
  {
    spec: INTERNET,
    tests: [/internet users/i, /percentage of the population/i],
  },
  {
    spec: LIBRARY_VISITS,
    tests: [/public library/i, /reasons for visiting/i],
  },
  {
    spec: {
      id: "commute-modes",
      kind: "bar",
      title: "Main mode of travel to work in a city, 1990–2020",
      yLabel: "Percentage of workers",
      xKey: "mode",
      series: [
        { key: "y1990", label: "1990", color: "#1b4d4a" },
        { key: "y2005", label: "2005", color: "#8a6328" },
        { key: "y2020", label: "2020", color: "#3d6b7a" },
      ],
      rows: [
        { mode: "Car", y1990: 62, y2005: 58, y2020: 44 },
        { mode: "Bus", y1990: 18, y2005: 16, y2020: 14 },
        { mode: "Rail", y1990: 9, y2005: 12, y2020: 18 },
        { mode: "Cycle / walk", y1990: 8, y2005: 10, y2020: 16 },
        { mode: "Work from home", y1990: 3, y2005: 4, y2020: 8 },
      ],
    },
    tests: [/travelled to work/i, /1990, 2005 and 2020/i],
  },
  {
    spec: {
      id: "uni-enrolment",
      kind: "bar",
      title: "University enrolment by field, 2010 and 2022",
      yLabel: "Percentage of students",
      xKey: "field",
      series: [
        { key: "y2010", label: "2010", color: "#1b4d4a" },
        { key: "y2022", label: "2022", color: "#8a6328" },
      ],
      rows: [
        { field: "Business", y2010: 28, y2022: 24 },
        { field: "STEM", y2010: 22, y2022: 31 },
        { field: "Health", y2010: 14, y2022: 18 },
        { field: "Arts & humanities", y2010: 21, y2022: 15 },
        { field: "Education", y2010: 15, y2022: 12 },
      ],
    },
    tests: [/enrolment by field/i, /2010 and 2022/i],
  },
  {
    spec: {
      id: "water-use",
      kind: "pie",
      title: "Freshwater use by sector, 2021",
      xKey: "sector",
      series: [{ key: "Percent", label: "Percent", color: "#1b4d4a" }],
      rows: [
        { sector: "Agriculture", Percent: 54 },
        { sector: "Industry", Percent: 22 },
        { sector: "Households", Percent: 16 },
        { sector: "Energy", Percent: 5 },
        { sector: "Other", Percent: 3 },
      ],
    },
    tests: [/freshwater was used/i, /water was used in a country in 2021/i],
  },
  {
    spec: {
      id: "island-resort",
      kind: "map",
      title: "An island before and after the construction of a tourist resort",
      locations: [],
      before: [
        { id: "b1", label: "Beach", x: 22, y: 62 },
        { id: "b2", label: "Palm trees", x: 48, y: 40 },
        { id: "b3", label: "Pier", x: 78, y: 58 },
      ],
      after: [
        { id: "a1", label: "Reception", x: 48, y: 36 },
        { id: "a2", label: "Hotel", x: 30, y: 28 },
        { id: "a3", label: "Restaurant", x: 68, y: 30 },
        { id: "a4", label: "Pier", x: 80, y: 58 },
        { id: "a5", label: "Swim", x: 22, y: 62 },
      ],
    },
    tests: [/island before and after/i, /tourist resort/i],
  },
  {
    spec: {
      id: "cement-process",
      kind: "process",
      title: "How cement is produced and used to make concrete",
      steps: [
        { id: "s1", label: "Limestone + clay" },
        { id: "s2", label: "Crusher" },
        { id: "s3", label: "Mixer" },
        { id: "s4", label: "Rotating heater" },
        { id: "s5", label: "Grinder" },
        { id: "s6", label: "Cement bags" },
        { id: "s7", label: "Cement + water + sand + gravel → concrete" },
      ],
    },
    tests: [/cement is produced/i, /make concrete/i],
  },
  {
    spec: {
      id: "school-subjects",
      kind: "table",
      title: "Average weekly hours of selected subjects in three countries, 2022",
      xKey: "subject",
      series: [
        { key: "A", label: "Country A", color: "#1b4d4a" },
        { key: "B", label: "Country B", color: "#8a6328" },
        { key: "C", label: "Country C", color: "#3d6b7a" },
      ],
      rows: [
        { subject: "Maths", A: 5.0, B: 4.5, C: 6.0 },
        { subject: "Science", A: 4.0, B: 3.5, C: 5.0 },
        { subject: "Language", A: 6.5, B: 7.0, C: 5.5 },
        { subject: "Arts", A: 2.0, B: 3.0, C: 1.5 },
        { subject: "PE", A: 2.5, B: 2.0, C: 2.0 },
      ],
    },
    tests: [/weekly hours of selected subjects/i, /three countries, 2022/i],
  },
  {
    spec: {
      id: "museum-combo",
      kind: "combo",
      title: "City museum visits and income, 2018 and 2022",
      panels: [
        {
          id: "museum-visits",
          kind: "bar",
          title: "Visits (thousands)",
          yLabel: "Thousands of visits",
          xKey: "group",
          series: [
            { key: "y2018", label: "2018", color: "#1b4d4a" },
            { key: "y2022", label: "2022", color: "#8a6328" },
          ],
          rows: [
            { group: "Adults", y2018: 42, y2022: 38 },
            { group: "Students", y2018: 18, y2022: 27 },
            { group: "Children", y2018: 15, y2022: 21 },
          ],
        },
        {
          id: "museum-income",
          kind: "table",
          title: "Income (£ million)",
          xKey: "source",
          series: [
            { key: "y2018", label: "2018", color: "#1b4d4a" },
            { key: "y2022", label: "2022", color: "#8a6328" },
          ],
          rows: [
            { source: "Tickets", y2018: 1.8, y2022: 1.6 },
            { source: "Shop", y2018: 0.4, y2022: 0.7 },
            { source: "Grants", y2018: 0.9, y2022: 1.1 },
          ],
        },
      ],
    },
    tests: [/museum’s income in 2018 and 2022/i, /chart and table below show the number of visits/i],
  },
  {
    spec: {
      id: "harbour-ferry-table",
      kind: "table",
      title: "Harbour ferry passengers and ticket income, 2018 and 2024",
      yLabel: "Passengers (thousands) / income (£ million)",
      xKey: "service",
      series: [
        { key: "p2018", label: "Passengers 2018", color: "#1b4d4a" },
        { key: "p2024", label: "Passengers 2024", color: "#8a6328" },
        { key: "i2018", label: "Income 2018", color: "#3d6b7a" },
        { key: "i2024", label: "Income 2024", color: "#6b4c7a" },
      ],
      rows: [
        { service: "East loop", p2018: 210, p2024: 186, i2018: 1.1, i2024: 1.0 },
        { service: "West loop", p2018: 164, p2024: 171, i2018: 0.8, i2024: 0.9 },
        { service: "Night boat", p2018: 38, p2024: 61, i2018: 0.2, i2024: 0.4 },
      ],
    },
    tests: [/harbour-ferry passenger numbers/i, /harbour ferry passengers and ticket income/i],
  },
  {
    spec: {
      id: "tidal-gate-process",
      kind: "process",
      title: "How a harbour storm-surge gate is closed and reopened",
      steps: [
        { id: "s1", label: "Pair of gauges read" },
        { id: "s2", label: "Named lookout on outer pile" },
        { id: "s3", label: "Close at 4.2 m if river is falling" },
        { id: "s4", label: "Hold inner road" },
        { id: "s5", label: "Reopen when head falls (~90 min)" },
      ],
    },
    tests: [/storm-surge gate is closed/i, /harbour storm-surge gate/i],
  },
  {
    spec: {
      id: "night-bus-table",
      kind: "table",
      title: "Night-bus passengers and ticket income, 2019 and 2025",
      xKey: "service",
      yLabel: "Passengers (thousands) / income (£ million)",
      series: [
        { key: "p2019", label: "Passengers 2019", color: "#1b4d4a" },
        { key: "p2025", label: "Passengers 2025", color: "#8a6328" },
        { key: "i2019", label: "Income 2019", color: "#3d6b7a" },
        { key: "i2025", label: "Income 2025", color: "#6b4c7a" },
      ],
      rows: [
        { service: "East corridor", p2019: 42, p2025: 61, i2019: 0.3, i2025: 0.5 },
        { service: "West corridor", p2019: 38, p2025: 36, i2019: 0.2, i2025: 0.2 },
        { service: "Hospital loop", p2019: 19, p2025: 33, i2019: 0.1, i2025: 0.3 },
      ],
    },
    tests: [/night-bus passenger numbers/i, /night-bus passengers and ticket income/i],
  },
  {
    spec: {
      id: "rain-garden-process",
      kind: "process",
      title: "How a street rain garden takes runoff and releases leftover water",
      steps: [
        { id: "s1", label: "Kerb inlet" },
        { id: "s2", label: "Mulch layer" },
        { id: "s3", label: "Engineered soil" },
        { id: "s4", label: "Underdrain" },
        { id: "s5", label: "Overflow weir" },
        { id: "s6", label: "Shade tree" },
      ],
    },
    tests: [/street rain garden takes runoff/i, /rain garden takes runoff from the kerb/i],
  },
  {
    spec: {
      id: "mist-kiosk-table",
      kind: "table",
      title: "Mean wait (minutes) and mist hours at three stops, 2019 and 2025",
      yLabel: "Minutes / hours",
      xKey: "stop",
      series: [
        { key: "w2019", label: "Wait 2019", color: "#1b4d4a" },
        { key: "w2025", label: "Wait 2025", color: "#8a6328" },
        { key: "m2019", label: "Mist hours 2019", color: "#3d6b7a" },
        { key: "m2025", label: "Mist hours 2025", color: "#6b4c7a" },
      ],
      rows: [
        { stop: "Stop 16", w2019: 18, w2025: 9, m2019: 0, m2025: 4 },
        { stop: "Civic square", w2019: 14, w2025: 11, m2019: 0, m2025: 2 },
        { stop: "Night depot", w2019: 22, w2025: 21, m2019: 0, m2025: 0 },
      ],
    },
    tests: [/mean wait times and mist hours/i, /mist hours at three bus stops/i],
  },
  {
    spec: {
      id: "night-locker-table",
      kind: "table",
      title: "Lost codes and issued lockers at three depots, 2019 and 2025",
      yLabel: "Count",
      xKey: "depot",
      series: [
        { key: "l2019", label: "Lost 2019", color: "#1b4d4a" },
        { key: "l2025", label: "Lost 2025", color: "#8a6328" },
        { key: "i2019", label: "Issued 2019", color: "#3d6b7a" },
        { key: "i2025", label: "Issued 2025", color: "#6b4c7a" },
      ],
      rows: [
        { depot: "Night depot", l2019: 42, l2025: 18, i2019: 120, i2025: 210 },
        { depot: "Civic square", l2019: 31, l2025: 28, i2019: 80, i2025: 90 },
        { depot: "Hospital bay", l2019: 19, l2025: 8, i2019: 60, i2025: 140 },
      ],
    },
    tests: [/lost locker codes and issued lockers/i, /issued lockers at three depots/i],
  },
  {
    spec: {
      id: "community-fridge-table",
      kind: "table",
      title: "Empty shelves and issued drops at three porches, 2019 and 2025",
      yLabel: "Count",
      xKey: "porch",
      series: [
        { key: "e2019", label: "Empty 2019", color: "#1b4d4a" },
        { key: "e2025", label: "Empty 2025", color: "#8a6328" },
        { key: "d2019", label: "Drops 2019", color: "#3d6b7a" },
        { key: "d2025", label: "Drops 2025", color: "#6b4c7a" },
      ],
      rows: [
        { porch: "East porch", e2019: 38, e2025: 12, d2019: 40, d2025: 160 },
        { porch: "Civic square", e2019: 22, e2025: 20, d2019: 30, d2025: 40 },
        { porch: "Night depot", e2019: 15, e2025: 14, d2019: 10, d2025: 12 },
      ],
    },
    tests: [/empty shelves and issued food drops/i, /issued food drops at three porches/i],
  },
  {
    spec: {
      id: "repair-cafe-table",
      kind: "table",
      title: "Overdue tools and issued loans at three lofts, 2019 and 2025",
      yLabel: "Count",
      xKey: "loft",
      series: [
        { key: "o2019", label: "Overdue 2019", color: "#1b4d4a" },
        { key: "o2025", label: "Overdue 2025", color: "#8a6328" },
        { key: "l2019", label: "Loans 2019", color: "#3d6b7a" },
        { key: "l2025", label: "Loans 2025", color: "#6b4c7a" },
      ],
      rows: [
        { loft: "West loft", o2019: 36, o2025: 11, l2019: 45, l2025: 170 },
        { loft: "Civic square", o2019: 24, o2025: 21, l2019: 28, l2025: 38 },
        { loft: "Night depot", o2019: 16, o2025: 15, l2019: 12, l2025: 14 },
      ],
    },
    tests: [/overdue tools and issued loans/i, /issued loans at three lofts/i],
  },
  {
    spec: {
      id: "cargo-hub-table",
      kind: "table",
      title: "Overdue crates and issued loans at three yards, 2019 and 2025",
      yLabel: "Count",
      xKey: "yard",
      series: [
        { key: "o2019", label: "Overdue 2019", color: "#1b4d4a" },
        { key: "o2025", label: "Overdue 2025", color: "#8a6328" },
        { key: "l2019", label: "Loans 2019", color: "#3d6b7a" },
        { key: "l2025", label: "Loans 2025", color: "#6b4c7a" },
      ],
      rows: [
        { yard: "North yard", o2019: 33, o2025: 10, l2019: 50, l2025: 180 },
        { yard: "Civic square", o2019: 25, o2025: 22, l2019: 26, l2025: 36 },
        { yard: "Night depot", o2019: 17, o2025: 16, l2019: 11, l2025: 13 },
      ],
    },
    tests: [/overdue crates and issued loans/i, /issued loans at three yards/i],
  },
  {
    spec: {
      id: "wash-house-process",
      kind: "process",
      title: "How a community wash-house takes a load from the hopper to the line",
      steps: [
        { id: "s1", label: "Coin hopper" },
        { id: "s2", label: "Sort clothes" },
        { id: "s3", label: "Load drum" },
        { id: "s4", label: "Soap powder" },
        { id: "s5", label: "Extractor" },
        { id: "s6", label: "Line" },
      ],
    },
    tests: [/community wash-house takes a load/i, /load from the coin hopper/i],
  },
  {
    spec: {
      id: "night-kiln-map",
      kind: "map",
      title: "A night-kiln yard before and after a Friday firing desk",
      before: [
        { id: "b1", label: "Clay shed", x: 22, y: 58 },
        { id: "b2", label: "Gift shop", x: 48, y: 36 },
        { id: "b3", label: "Gate 9", x: 78, y: 60 },
      ],
      after: [
        { id: "a1", label: "Firing desk", x: 48, y: 36 },
        { id: "a2", label: "Kiln NK-3", x: 28, y: 28 },
        { id: "a3", label: "Hatch 8", x: 68, y: 30 },
        { id: "a4", label: "Gate 9", x: 80, y: 58 },
        { id: "a5", label: "Glaze rail", x: 22, y: 62 },
      ],
    },
    tests: [/night-kiln yard before and after/i, /friday firing desk/i],
  },
  {
    spec: {
      id: "night-dome-pie",
      kind: "pie",
      title: "Share of night-observatory viewings by visitor group, 2025",
      xKey: "group",
      series: [{ key: "Percent", label: "Percent", color: "#1b4d4a" }],
      rows: [
        { group: "Night-shift", Percent: 42 },
        { group: "Students", Percent: 27 },
        { group: "Tourists", Percent: 18 },
        { group: "Schools", Percent: 13 },
      ],
    },
    tests: [/night-observatory viewings by visitor group/i, /share of night-observatory viewings/i],
  },
  {
    spec: {
      id: "glacier-melt-table",
      kind: "table",
      title: "Summer melt by glacier basin, 2025 (centimetres)",
      yLabel: "Centimetres of melt",
      xKey: "basin",
      series: [
        { key: "June", label: "June", color: "#1b4d4a" },
        { key: "July", label: "July", color: "#8a6328" },
        { key: "August", label: "August", color: "#3d4f5f" },
      ],
      rows: [
        { basin: "North", June: 18, July: 31, August: 24 },
        { basin: "East", June: 12, July: 22, August: 19 },
        { basin: "South", June: 9, July: 16, August: 14 },
        { basin: "West", June: 7, July: 11, August: 10 },
      ],
    },
    tests: [/summer melt, in centimetres/i, /four glacier basins in 2025/i],
  },
  {
    spec: {
      id: "hand-loom-combo",
      kind: "combo",
      title: "Cloth output and shift hours at four mill sheds, 2024 and 2025",
      panels: [
        {
          id: "loom-output",
          kind: "bar",
          title: "Cloth output (kilometres)",
          yLabel: "Kilometres of cloth",
          xKey: "shed",
          series: [
            { key: "y2024", label: "2024", color: "#1b4d4a" },
            { key: "y2025", label: "2025", color: "#8a6328" },
          ],
          rows: [
            { shed: "Shed 4", y2024: 28, y2025: 36 },
            { shed: "East", y2024: 19, y2025: 22 },
            { shed: "West", y2024: 15, y2025: 14 },
            { shed: "North", y2024: 11, y2025: 13 },
          ],
        },
        {
          id: "loom-shifts",
          kind: "table",
          title: "Dawn shift hours per week",
          xKey: "shed",
          series: [
            { key: "y2024", label: "2024", color: "#1b4d4a" },
            { key: "y2025", label: "2025", color: "#8a6328" },
          ],
          rows: [
            { shed: "Shed 4", y2024: 18, y2025: 24 },
            { shed: "East", y2024: 14, y2025: 16 },
            { shed: "West", y2024: 12, y2025: 11 },
            { shed: "North", y2024: 9, y2025: 10 },
          ],
        },
      ],
    },
    tests: [/cloth output and shift hours/i, /four mill sheds in 2024 and 2025/i],
  },
  {
    spec: {
      id: "seagrass-line",
      kind: "line",
      title: "Seagrass cover (hectares) at four bays, 2000–2020",
      yLabel: "Hectares",
      xKey: "year",
      series: [
        { key: "Bay6", label: "Bay 6", color: "#1b4d4a" },
        { key: "East", label: "East", color: "#8a6328" },
        { key: "West", label: "West", color: "#3d6b7a" },
        { key: "North", label: "North", color: "#8a4a3a" },
      ],
      rows: [
        { year: "2000", Bay6: 40, East: 28, West: 12, North: 8 },
        { year: "2005", Bay6: 38, East: 27, West: 14, North: 8 },
        { year: "2010", Bay6: 31, East: 26, West: 16, North: 7 },
        { year: "2015", Bay6: 22, East: 25, West: 19, North: 7 },
        { year: "2020", Bay6: 18, East: 24, West: 21, North: 6 },
      ],
    },
    tests: [/seagrass cover, in hectares/i, /four bays between 2000 and 2020/i],
  },
  {
    spec: {
      id: "fog-watch-table",
      kind: "table",
      title: "Fog-watch hours at four stations, 2024",
      yLabel: "Hours",
      xKey: "month",
      series: [
        { key: "East", label: "East Horn", color: "#1b4d4a" },
        { key: "West", label: "West Horn", color: "#8a6328" },
        { key: "North", label: "North Light", color: "#3d6b7a" },
        { key: "South", label: "South Light", color: "#8a4a3a" },
      ],
      rows: [
        { month: "Jan", East: 86, West: 41, North: 22, South: 18 },
        { month: "Apr", East: 54, West: 33, North: 19, South: 16 },
        { month: "Jul", East: 12, West: 9, North: 8, South: 7 },
        { month: "Oct", East: 61, West: 38, North: 21, South: 14 },
      ],
    },
    tests: [/fog-watch hours at four stations/i, /four stations in 2024/i],
  },
  {
    spec: {
      id: "ice-house-process",
      kind: "process",
      title: "How a night ice-house takes a block from the pond to the hold",
      steps: [
        { id: "s1", label: "Cut a 40 cm block" },
        { id: "s2", label: "Pack 8 cm sawdust" },
        { id: "s3", label: "Load the sled" },
        { id: "s4", label: "Stack Hold 2" },
        { id: "s5", label: "Close the hatch" },
        { id: "s6", label: "Log at Window 7" },
      ],
    },
    tests: [/night ice-house takes a block/i, /from the pond to the hold/i],
  },
  {
    spec: {
      id: "east-walk-map",
      kind: "map",
      title: "East Walk in 2010 and 2024",
      locations: [],
      before: [
        { id: "b1", label: "Hemp shed", x: 22, y: 62 },
        { id: "b2", label: "Jack floor", x: 48, y: 40 },
        { id: "b3", label: "Cafe coil", x: 78, y: 58 },
      ],
      after: [
        { id: "a1", label: "Hemp shed", x: 18, y: 62 },
        { id: "a2", label: "Jack floor", x: 72, y: 48 },
        { id: "a3", label: "Tar kettle", x: 50, y: 36 },
        { id: "a4", label: "Bay 5", x: 68, y: 16 },
        { id: "a5", label: "Fibre loft", x: 18, y: 30 },
      ],
    },
    tests: [/east walk in 2010/i, /maps below show east walk/i],
  },
  {
    spec: {
      id: "oyster-harvest-pie",
      kind: "pie",
      title: "Oyster harvest by bed, 2024",
      xKey: "bed",
      series: [{ key: "Percent", label: "Percent", color: "#1b4d4a" }],
      rows: [
        { bed: "South Bed", Percent: 41 },
        { bed: "West Bed", Percent: 27 },
        { bed: "North Bed", Percent: 18 },
        { bed: "East Bed", Percent: 9 },
        { bed: "Cafe rail", Percent: 5 },
      ],
    },
    tests: [/oyster harvest by bed/i, /harvest by bed in 2024/i],
  },
  {
    spec: {
      id: "salt-harvest-bar",
      kind: "bar",
      title: "Salt harvest at four pans, 2024 (tonnes)",
      xKey: "quarter",
      series: [
        { key: "West", label: "West Pan", color: "#1b4d4a" },
        { key: "East", label: "East Pan", color: "#8a6328" },
        { key: "North", label: "North Pan", color: "#3d6b7a" },
        { key: "South", label: "South Pan", color: "#8a4a3a" },
      ],
      rows: [
        { quarter: "Q1", West: 64, East: 31, North: 18, South: 9 },
        { quarter: "Q2", West: 52, East: 28, North: 16, South: 8 },
        { quarter: "Q3", West: 21, East: 14, North: 11, South: 6 },
        { quarter: "Q4", West: 47, East: 26, North: 17, South: 8 },
      ],
    },
    tests: [/salt harvest in tonnes at four pans/i, /four pans in 2024/i],
  },
  {
    spec: {
      id: "tide-mill-combo",
      kind: "combo",
      title: "Grain harvest and sluice hours, East Mill",
      panels: [
        {
          id: "tide-mill-grain",
          kind: "bar",
          title: "Grain harvest at four mills, 2024 (tonnes)",
          yLabel: "Tonnes",
          xKey: "quarter",
          series: [
            { key: "East", label: "East Mill", color: "#1b4d4a" },
            { key: "West", label: "West Mill", color: "#8a6328" },
            { key: "North", label: "North Mill", color: "#3d6b7a" },
            { key: "South", label: "South Mill", color: "#8a4a3a" },
          ],
          rows: [
            { quarter: "Q1", East: 71, West: 33, North: 19, South: 11 },
            { quarter: "Q2", East: 58, West: 29, North: 17, South: 10 },
            { quarter: "Q3", East: 24, West: 15, North: 12, South: 7 },
            { quarter: "Q4", East: 53, West: 28, North: 18, South: 9 },
          ],
        },
        {
          id: "tide-mill-sluice",
          kind: "table",
          title: "Sluice hours at East Mill",
          xKey: "site",
          series: [
            { key: "y2018", label: "2018", color: "#1b4d4a" },
            { key: "y2024", label: "2024", color: "#8a6328" },
          ],
          rows: [
            { site: "Hatch 3", y2018: 42, y2024: 61 },
            { site: "Sluice 4", y2018: 28, y2024: 47 },
            { site: "Cafe rail", y2018: 19, y2024: 11 },
            { site: "Watch hut", y2018: 14, y2024: 22 },
          ],
        },
      ],
    },
    tests: [
      /grain harvest in tonnes at four mills/i,
      /sluice hours at East Mill/i,
      /chart and table below show grain harvest/i,
    ],
  },
  {
    spec: {
      id: "oast-harvest-line",
      kind: "line",
      title: "Hop harvest at three oasts, 2018–2024 (tonnes)",
      yLabel: "Tonnes",
      xKey: "year",
      series: [
        { key: "North", label: "North Oast", color: "#1b4d4a" },
        { key: "West", label: "West Oast", color: "#8a6328" },
        { key: "Cafe", label: "Cafe rail", color: "#3d6b7a" },
      ],
      rows: [
        { year: "2018", North: 48, West: 22, Cafe: 11 },
        { year: "2019", North: 51, West: 24, Cafe: 14 },
        { year: "2020", North: 44, West: 21, Cafe: 16 },
        { year: "2021", North: 39, West: 18, Cafe: 19 },
        { year: "2022", North: 62, West: 27, Cafe: 12 },
        { year: "2023", North: 58, West: 25, Cafe: 10 },
        { year: "2024", North: 71, West: 29, Cafe: 8 },
      ],
    },
    tests: [/hop harvest in tonnes at three oasts/i, /three oasts from 2018 to 2024/i],
  },
  {
    spec: {
      id: "cider-press-combo",
      kind: "combo",
      title: "Cider harvest and rack hours, West Press",
      panels: [
        {
          id: "cider-press-harvest",
          kind: "bar",
          title: "Cider harvest at four presses, 2024 (tonnes)",
          yLabel: "Tonnes",
          xKey: "quarter",
          series: [
            { key: "West", label: "West Press", color: "#1b4d4a" },
            { key: "East", label: "East Press", color: "#8a6328" },
            { key: "North", label: "North Press", color: "#3d6b7a" },
            { key: "South", label: "South Press", color: "#8a4a3a" },
          ],
          rows: [
            { quarter: "Q1", West: 64, East: 31, North: 18, South: 9 },
            { quarter: "Q2", West: 52, East: 28, North: 16, South: 8 },
            { quarter: "Q3", West: 21, East: 14, North: 11, South: 6 },
            { quarter: "Q4", West: 47, East: 26, North: 17, South: 8 },
          ],
        },
        {
          id: "cider-press-racks",
          kind: "table",
          title: "Rack hours at West Press",
          xKey: "site",
          series: [
            { key: "y2018", label: "2018", color: "#1b4d4a" },
            { key: "y2024", label: "2024", color: "#8a6328" },
          ],
          rows: [
            { site: "Rack 5", y2018: 38, y2024: 56 },
            { site: "Hatch 8", y2018: 22, y2024: 41 },
            { site: "Cafe rail", y2018: 17, y2024: 9 },
            { site: "Watch hut", y2018: 12, y2024: 19 },
          ],
        },
      ],
    },
    tests: [
      /cider harvest in tonnes at four presses/i,
      /rack hours at West Press/i,
      /chart and table below show cider harvest/i,
    ],
  },
  {
    spec: {
      id: "osier-holt-combo",
      kind: "combo",
      title: "Osier harvest and soak hours, South Holt",
      panels: [
        {
          id: "osier-holt-harvest",
          kind: "pie",
          title: "Osier harvest by holt, 2024",
          xKey: "holt",
          series: [{ key: "Percent", label: "Percent", color: "#1b4d4a" }],
          rows: [
            { holt: "South Holt", Percent: 48 },
            { holt: "East Holt", Percent: 24 },
            { holt: "North Holt", Percent: 16 },
            { holt: "West Holt", Percent: 12 },
          ],
        },
        {
          id: "osier-holt-soaks",
          kind: "table",
          title: "Soak hours at South Holt",
          xKey: "site",
          series: [
            { key: "y2018", label: "2018", color: "#1b4d4a" },
            { key: "y2024", label: "2024", color: "#8a6328" },
          ],
          rows: [
            { site: "Bed 4", y2018: 33, y2024: 51 },
            { site: "Hatch 5", y2018: 18, y2024: 36 },
            { site: "Cafe rail", y2018: 22, y2024: 8 },
            { site: "Watch hut", y2018: 11, y2024: 20 },
          ],
        },
      ],
    },
    tests: [
      /osier harvest by holt/i,
      /soak hours at South Holt/i,
      /chart and table below show osier harvest/i,
    ],
  },
  {
    spec: {
      id: "lime-kiln-process",
      kind: "process",
      title: "How a lime-kiln takes stone from the hopper to Chamber 3",
      steps: [
        { id: "s1", label: "Charge the hopper" },
        { id: "s2", label: "Hold the lining" },
        { id: "s3", label: "Light the fire-eye" },
        { id: "s4", label: "Draw Chamber 3" },
        { id: "s5", label: "Close Hatch 2" },
        { id: "s6", label: "Log at the watch hut" },
      ],
    },
    tests: [
      /lime-kiln takes stone from the hopper/i,
      /hopper to Chamber 3/i,
      /diagram below shows how a lime-kiln/i,
    ],
  },
  {
    spec: {
      id: "reed-fen-harvest-line",
      kind: "line",
      title: "Reed harvest at three fens, 2018–2024 (tonnes)",
      yLabel: "Tonnes",
      xKey: "year",
      series: [
        { key: "North", label: "North Fen", color: "#1b4d4a" },
        { key: "West", label: "West Fen", color: "#8a6328" },
        { key: "Cafe", label: "Cafe rail", color: "#3d6b7a" },
      ],
      rows: [
        { year: "2018", North: 41, West: 19, Cafe: 12 },
        { year: "2019", North: 44, West: 21, Cafe: 15 },
        { year: "2020", North: 38, West: 18, Cafe: 17 },
        { year: "2021", North: 33, West: 16, Cafe: 20 },
        { year: "2022", North: 56, West: 24, Cafe: 11 },
        { year: "2023", North: 52, West: 22, Cafe: 9 },
        { year: "2024", North: 64, West: 26, Cafe: 7 },
      ],
    },
    tests: [
      /reed harvest in tonnes at three fens/i,
      /three fens from 2018 to 2024/i,
      /graph below shows reed harvest/i,
    ],
  },
  {
    spec: {
      id: "brick-clamp-harvest-bar",
      kind: "bar",
      title: "Brick harvest at four clamps, 2024 (tonnes)",
      yLabel: "Tonnes",
      xKey: "quarter",
      series: [
        { key: "South", label: "South Clamp", color: "#1b4d4a" },
        { key: "West", label: "West Clamp", color: "#8a6328" },
        { key: "East", label: "East Clamp", color: "#3d6b7a" },
        { key: "North", label: "North Clamp", color: "#8a4a3a" },
      ],
      rows: [
        { quarter: "Q1", South: 68, West: 29, East: 17, North: 10 },
        { quarter: "Q2", South: 55, West: 26, East: 15, North: 9 },
        { quarter: "Q3", South: 23, West: 13, East: 11, North: 6 },
        { quarter: "Q4", South: 49, West: 25, East: 16, North: 8 },
      ],
    },
    tests: [
      /brick harvest in tonnes at four clamps/i,
      /four clamps in 2024/i,
      /chart below shows brick harvest/i,
    ],
  },
  {
    spec: {
      id: "peat-bog-harvest-table",
      kind: "table",
      title: "Peat harvest at West Bog (tonnes)",
      yLabel: "Tonnes",
      xKey: "site",
      series: [
        { key: "y2018", label: "2018", color: "#1b4d4a" },
        { key: "y2024", label: "2024", color: "#8a6328" },
      ],
      rows: [
        { site: "Bank 2", y2018: 28, y2024: 47 },
        { site: "Hatch 9", y2018: 16, y2024: 34 },
        { site: "Cafe rail", y2018: 21, y2024: 7 },
        { site: "Watch hut", y2018: 10, y2024: 18 },
      ],
    },
    tests: [
      /peat harvest in tonnes at West Bog/i,
      /West Bog in 2018 and 2024/i,
      /table below shows peat harvest/i,
    ],
  },
  {
    spec: {
      id: "charcoal-hearth-process",
      kind: "process",
      title: "How a charcoal-hearth takes wood from the yard to Ring 5",
      steps: [
        { id: "s1", label: "Stack the wood" },
        { id: "s2", label: "Cover with turf" },
        { id: "s3", label: "Light Ring 5" },
        { id: "s4", label: "Draw Hatch 1" },
        { id: "s5", label: "Close the hearth gate" },
        { id: "s6", label: "Log at the watch hut" },
      ],
    },
    tests: [
      /charcoal-hearth takes wood from the yard/i,
      /yard to Ring 5/i,
      /diagram below shows how a charcoal-hearth/i,
    ],
  },
  {
    spec: {
      id: "pilchard-palace-store-pie",
      kind: "pie",
      title: "Pilchard store at South Palace, 2024",
      xKey: "site",
      series: [{ key: "Percent", label: "Percent", color: "#1b4d4a" }],
      rows: [
        { site: "Cell 7", Percent: 52 },
        { site: "Bulkhead 8", Percent: 28 },
        { site: "Cafe rail", Percent: 12 },
        { site: "Lookout porch", Percent: 8 },
      ],
    },
    tests: [
      /pilchard mass was stored at South Palace/i,
      /South Palace in 2024/i,
      /chart below shows how pilchard mass/i,
    ],
  },
  {
    spec: {
      id: "slate-quarry-harvest-bar",
      kind: "bar",
      title: "Slate harvest at four galleries, 2024 (tonnes)",
      yLabel: "Tonnes",
      xKey: "quarter",
      series: [
        { key: "North", label: "North Gallery", color: "#1b4d4a" },
        { key: "West", label: "West Gallery", color: "#8a6328" },
        { key: "East", label: "East Gallery", color: "#3d6b7a" },
        { key: "Cafe", label: "Cafe rail", color: "#8a4a3a" },
      ],
      rows: [
        { quarter: "Q1", North: 71, West: 31, East: 19, Cafe: 11 },
        { quarter: "Q2", North: 58, West: 27, East: 16, Cafe: 9 },
        { quarter: "Q3", North: 24, West: 14, East: 12, Cafe: 7 },
        { quarter: "Q4", North: 51, West: 26, East: 17, Cafe: 8 },
      ],
    },
    tests: [
      /slate harvest in tonnes at four galleries/i,
      /four galleries in 2024/i,
      /chart below shows slate harvest/i,
    ],
  },
  {
    spec: {
      id: "tin-stream-recovery-table",
      kind: "table",
      title: "Tin recovered at three leats, 2024 (kilograms)",
      yLabel: "Kilograms",
      xKey: "leat",
      series: [
        { key: "Spring", label: "Spring", color: "#1b4d4a" },
        { key: "Summer", label: "Summer", color: "#8a6328" },
        { key: "Autumn", label: "Autumn", color: "#3d6b7a" },
        { key: "Winter", label: "Winter", color: "#8a4a3a" },
      ],
      rows: [
        { leat: "Sett 9", Spring: 74, Summer: 61, Autumn: 28, Winter: 55 },
        { leat: "Sluice 2", Spring: 33, Summer: 29, Autumn: 18, Winter: 31 },
        { leat: "Cafe rail", Spring: 9, Summer: 7, Autumn: 4, Winter: 6 },
      ],
    },
    tests: [
      /tin recovered in kilograms at three leats/i,
      /three leats in 2024/i,
      /table below shows tin recovered/i,
    ],
  },
];

export function findTaskVisual(
  prompt: string,
  opts?: { skill?: string; task?: string; module?: string },
): TaskVisualSpec | null {
  if (opts?.skill && opts.skill !== "writing") return null;
  if (opts?.task && opts.task !== "task1") return null;
  if (opts?.module === "general") return null;
  const text = prompt || "";
  for (const entry of CATALOG) {
    if (entry.tests.some((re) => re.test(text))) return entry.spec;
  }
  return null;
}

export function visualFeatureLabels(visual: TaskVisualSpec | null | undefined): string[] {
  if (!visual) return [];
  if (visual.kind === "combo") return (visual.panels || []).flatMap((panel) => visualFeatureLabels(panel));
  if (visual.kind === "process") return (visual.steps || []).map((step) => step.label).filter(Boolean);
  if (visual.kind === "map") {
    return [...(visual.before || visual.locations || []), ...(visual.after || [])]
      .map((place) => place.label)
      .filter(Boolean);
  }
  const xKey = visual.xKey;
  return (visual.rows || [])
    .map((row) => (xKey ? String(row[xKey] ?? "") : ""))
    .filter((label) => Boolean(label.trim()));
}

export function mentionsVisual(prompt: string) {
  return /\b(charts?|graphs?|figure|diagram|table|map)\b/i.test(prompt);
}

const FALLBACK_COLORS = ["#1b4d4a", "#8a6328", "#3d6b7a", "#6b4f3a"];

export function normalizeTaskVisual(raw: TaskVisualSpec | null | undefined): TaskVisualSpec | null {
  if (!raw) return null;
  const kind = raw.kind;
  if (kind === "map") {
    const before = raw.before || raw.locations || [];
    const after = raw.after || [];
    if (!before.length && !after.length) return null;
    return { ...raw, id: raw.id || "bank-map", kind: "map", title: raw.title, before, after };
  }
  if (kind === "process") {
    if (!raw.steps?.length) return null;
    return { ...raw, id: raw.id || "bank-process", kind: "process", title: raw.title, steps: raw.steps };
  }
  if (kind === "combo" && raw.panels?.length) {
    const panels = raw.panels.map((panel) => normalizeTaskVisual(panel)).filter(Boolean) as TaskVisualSpec[];
    if (!panels.length) return null;
    return { ...raw, id: raw.id || "bank-combo", kind: "combo", title: raw.title, panels };
  }
  if (!Array.isArray(raw.rows) || raw.rows.length === 0) return null;
  const series = (raw.series || []).map((item, index) => ({
    key: item.key,
    label: item.label || item.key,
    color: item.color || FALLBACK_COLORS[index % FALLBACK_COLORS.length],
  }));
  if (!series.length) return null;
  const chartKind = kind === "line" || kind === "pie" || kind === "table" ? kind : "bar";
  return {
    id: raw.id || "bank-visual",
    kind: chartKind,
    title: raw.title,
    yLabel: raw.yLabel,
    xKey: raw.xKey || "label",
    series,
    rows: raw.rows,
  };
}
