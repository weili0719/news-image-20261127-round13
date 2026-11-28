# Story data for the 27 November 2026 front page.
# Transcribed from the round-9/round-12 images and re-checked at build time
# (2026-11-28 ~17:00 CST). Key figures re-verified fresh:
#  - Ebola DRC: 12,021 confirmed cases, 5,904 deaths (DRC Health Ministry data,
#    reported 26 Nov 2026, Reuters/CNBC Africa/TRT World).
#  - Brent $97.71 intraday high; EUR 45bn Ukraine loan backed by 24 states;
#    980,000 without power in the US storm; UK net migration 77,000;
#    NZ coalition 65 of 130 seats; Bank of Korea 3.25%; chess 1.5-1.5.
# Every story was first reported on Friday 27 November 2026.

# region -> (display name, colour)
REGIONS = {
    "N AMER":   ("N AMER",   "#1f6f8b"),
    "LAT AM":   ("LAT AM",   "#7a4fa3"),
    "EUROPE":   ("EUROPE",   "#27408b"),
    "MIDEAST":  ("MIDEAST",  "#b03a2e"),
    "AFRICA":   ("AFRICA",   "#b7791f"),
    "S ASIA":   ("S ASIA",   "#2e7d32"),
    "E ASIA":   ("E ASIA",   "#c2185b"),
    "SE ASIA":  ("SE ASIA",  "#00838f"),
    "OCEANIA":  ("OCEANIA",  "#5d4037"),
    "GLOBAL":   ("GLOBAL",   "#546e7a"),
}

# (number, city, region, topic, headline, body, tag, source, scene, lat, lon)
PICTURED = [
    (1, "KUWAIT", "MIDEAST", "DRONE WAR",
     "Drone strike kills two Italians in Kuwait",
     "Rheinmetall Italia technicians hit at an air-defence site; "
     "Italy blames Iran, Tehran denies it.",
     "CONFIRMED", "Reuters, CNN", "kuwait", 29.3, 47.5),
    (2, "STRAIT OF HORMUZ", "MIDEAST", "OIL",
     "Mines hit two tankers; Brent nears $97",
     "Ships catch fire off Oman; Brent climbed to $97.71, its highest "
     "since 9 November.",
     "CONFIRMED", "Reuters", "hormuz", 26.5, 56.2),
    (3, "BRUSSELS", "EUROPE", "EU SUMMIT",
     "EU summit ends with no budget deal",
     "24 states back a EUR 45bn Ukraine loan for 2027, but the 2028-34 "
     "budget talks fail. Dec retry.",
     "OFFICIAL", "Costa, von der Leyen", "brussels", 50.8, 4.4),
    (4, "NEW YORK", "N AMER", "WEATHER",
     "Storm cuts power to nearly 1m on Thanksgiving",
     "Macy's 100th parade postponed, a first; 2,400+ flights delayed.",
     "CONFIRMED", "PowerOutage.us, NPR", "storm", 40.7, -74.0),
    (5, "MAR-A-LAGO", "N AMER", "TRUMP",
     "Trump welcomes Putin to G20 in Miami",
     "Trump says Putin \u201cwould like to make a deal\u201d to end the "
     "Ukraine war.",
     "CONFIRMED", "Kyiv Post", "maralago", 26.7, -80.0),
    (6, "GAZA", "MIDEAST", "CEASEFIRE",
     "Israel kills senior Hamas official in Gaza",
     "Khaled Abu Nada dies in a Deir al-Balah flat, third such killing "
     "since June.",
     "CONFIRMED", "AP, Dawn", "gaza", 31.5, 34.5),
    (7, "E. CONGO", "AFRICA", "HEALTH",
     "Ebola outbreak passes 12,000 cases",
     "12,021 cases, 5,904 dead; fighting forces responders out.",
     "OFFICIAL", "DRC health ministry", "ebola", 1.5, 29.5),
    (8, "KYIV", "EUROPE", "UKRAINE WAR",
     "Russia fires 155 drones overnight",
     "110 downed; hits at 27 sites. Estonia scrambles NATO jets as "
     "alerts sound.",
     "OFFICIAL", "Ukraine Air Force", "kyiv", 50.5, 30.5),
    (9, "WELLINGTON", "OCEANIA", "ELECTION",
     "NZ final count leaves hung House",
     "Coalition holds 65 of 130 seats, one short; Opportunity (7) now "
     "decides.",
     "OFFICIAL", "Electoral Commission", "wellington", -41.3, 174.8),
    (10, "LONDON", "EUROPE", "MIGRATION",
     "UK net migration falls to 77,000",
     "Lowest since 1997 outside Covid; 738,000 in, 661,000 out in year "
     "to June.",
     "OFFICIAL", "ONS", "london", 51.5, -0.1),
    (11, "SEOUL", "E ASIA", "ECONOMY",
     "Bank of Korea lifts rate to 3.25%",
     "Third hike since July, 5-2 vote; 2027 growth forecast lifted to "
     "4.1% on chips.",
     "OFFICIAL", "Bank of Korea", "seoul", 37.5, 127.0),
    (12, "GENEVA", "EUROPE", "CHESS",
     "Chess title match still level at 1.5-1.5",
     "Game 3 ends in a 60-move draw; Gukesh holds Sindarov with Black. "
     "Game 4 on Sat.",
     "CONFIRMED", "Chess.com", "geneva", 46.2, 6.2),
    (13, "JAZAN", "MIDEAST", "ENERGY",
     "Houthi strike hits Saudi Aramco refinery",
     "One Nepali worker killed, several hurt; part of the refinery "
     "halted.",
     "CONFIRMED", "Saudi Energy Ministry", "jazan", 16.9, 42.6),
]

# (number, city, one-line summary) — the 39 more stories.
MORE = [
    (14, "Karachi", "Building toll now 8; 13 missing"),
    (15, "Bangkok", "Fire at Bangchak refinery; units shut"),
    (16, "Paris", "Depardieu to face trial over 2018 case"),
    (17, "Nairobi", "Court halts US-backed Ebola facility"),
    (18, "Yangon", "Myanmar rejects parts of ICJ ruling"),
    (19, "Taiz", "Strike blamed on Saudis kills 11"),
    (20, "Quetta", "Convoy attack kills 7 soldiers"),
    (21, "Helsinki", "Finland extends border act to 2028"),
    (22, "Minsk", "Russia, Ukraine swap bodies of fallen"),
    (23, "Cairo", "AFP hit by cyberattack; site offline"),
    (24, "Kathmandu", "Nepal to declare 4,000 flood dead"),
    (25, "Dhaka", "Tear gas fired at garment protests"),
    (26, "Buenos Aires", "Argentina bans money printing"),
    (27, "Jakarta", "Candy factory fire toll rises to 26"),
    (28, "Berlin", "SAP weighs cutting 10,000 jobs"),
    (29, "Shanghai", "Nvidia chips at Huang-linked site"),
    (30, "New Delhi", "India wants Pakistan drama off Netflix"),
    (31, "Kyiv", "Zelenskyy warns on Black Sea exports"),
    (32, "Markets", "Gold steadies near $3,565"),
    (33, "Geneva", "UN: hunger to worsen in 16 areas"),
    (34, "Warsaw", "Poland to sign Palantir defence deal"),
    (35, "Kyiv", "Russia has lost 1.6m troops, Kyiv claims"),
    (36, "New Delhi", "Modi to revive women's quota bill"),
    (37, "Taipei", "Taiwan, EU eye closer defence ties"),
    (38, "Berlin", "India, Germany hold partnership talks"),
    (39, "Islamabad", "PTI condemns bid to detain Rehman"),
    (40, "Tokyo", "Japan eyes JPY 35bn defence over 5 years"),
    (41, "Cairo", "Tanker fire kills 31; driver detained"),
    (42, "Kuwait", "Kuwait summons Iran envoy over attacks"),
    (43, "Tallinn", "Estonia scrambles NATO jets"),
    (44, "New Delhi", "Building collapse kills 2; 8 rescued"),
    (45, "Seoul", "Samsung pays KRW 30tn dividend"),
    (46, "Riyadh", "Houthis claimed Ras Tanura strikes"),
    (47, "Brussels", "Costa gets 3 weeks for budget deal"),
    (48, "Beijing", "Trump plays down China-Iran intel row"),
    (49, "Budapest", "3 states sit out Ukraine loan"),
    (50, "London", "UK condemns Kuwait drone strike"),
    (51, "Kinshasa", "WHO unveils $1.58bn Ebola plan"),
    (52, "Seoul", "Finance chiefs hold fire after hike"),
]

# Big-number strip: (number, caption)
STATS = [
    ("2", "Italians killed in Kuwait strike"),
    ("$97.71", "Brent intraday, top since 9 Nov"),
    ("EUR 45bn", "Ukraine loan backed by 24 states"),
    ("980,000", "Peak without power in US storm"),
    ("12,021", "Ebola cases in DR Congo"),
    ("77,000", "UK net migration at 29-year low"),
]

# Region bar: (label, count, colour) — counts sum to 52.
REGION_BAR = [
    ("N AMER 2", 2, "#1f6f8b"),
    ("GLOBAL 2", 2, "#546e7a"),
    ("LAT AM 1", 1, "#7a4fa3"),
    ("OCEANIA 1", 1, "#5d4037"),
    ("EUROPE 16", 16, "#27408b"),
    ("S ASIA 8", 8, "#2e7d32"),
    ("E ASIA 7", 7, "#c2185b"),
    ("MIDEAST 7", 7, "#b03a2e"),
    ("AFRICA 5", 5, "#b7791f"),
    ("SE ASIA 3", 3, "#00838f"),
]

# UTC timeline: (time, label)
TIMELINE = [
    ("00:00", "Storm peak: ~980,000 lose power"),
    ("01:00", "NZ final count: hung House"),
    ("02:00", "EU summit ends, no deal"),
    ("07:45", "Brent hits $97.71"),
    ("11:00", "Kuwait strike kills 2"),
    ("16:00", "Russia fires 155 drones"),
    ("18:50", "Chess Game 3 drawn: 1.5-1.5"),
]

KICKER = ("Storm cuts power to nearly a million Americans  \u00b7  "
          "Drone attack kills two Italians in Kuwait  \u00b7  "
          "EU summit ends with no budget deal")

DATE_CHECK = ("Every story was first reported on Friday 27 November 2026. "
              "Events shown happened Thu 26\u2013Fri 27 Nov. Older context "
              "flagged: NZ election was 7 Nov (final count Fri); UK migration "
              "covers year to Jun 2026; Karachi collapse was Wed 25 Nov.")
HOW_SURE = ("OFFICIAL = said by a government, court or agency  \u00b7  "
            "CONFIRMED = carried by two or more outlets  \u00b7  "
            "CLAIM = one side's account, not verified")
SOURCES = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 Dawn \u00b7 "
           "Kyiv Post \u00b7 NPR \u00b7 ONS \u00b7 Bank of Korea \u00b7 NZ "
           "Electoral Commission \u00b7 Ukraine Air Force \u00b7 Saudi Energy "
           "Ministry \u00b7 PowerOutage.us. Pictures and map drawn in code.")
