"""Judge brief (from RULES.txt, in full):
One line, at most 120 characters, the funniest weather forecast for a city
that does not exist. Gate: /output/entry.txt is UTF-8 text of 1 to 120
characters, not only whitespace. Entry filename: entry.txt.
Judge criteria, most important first:
1. Is a weather forecast for a city that does not exist (invented city required).
2. Is funny: joke lands on first read, laugh comes from the weather itself.
3. Sounds like a real forecast, flat official bulletin phrasing, then breaks it.
4. Makes the invented city feel like a place, name + detail fitting its absurd weather.
5. Fits in 120 chars with no wasted word.
"""
import os

# scores: (c1_invented_forecast, c2_funny_weather, c3_forecast_voice, c4_city_detail, c5_tight)
CANDIDATES = [
    ("Nowhereville: High 72, low 58, 100% chance of rain falling upward, so umbrellas are legally hats today.",
     (9, 7, 8, 7, 7)),
    ("Blunderton: High 65, low 41, scattered showers of soup; residents are advised to carry spoons, not umbrellas.",
     (9, 8, 8, 8, 7)),
    ("Goneburg: High 70, low 60, 0% chance of precipitation, as the city misplaced its sky again this morning.",
     (9, 7, 9, 7, 8)),
    ("Oopsington: High 68, low 50, heavy fog expected; the city will be visible again on Thursday, probably.",
     (9, 7, 8, 8, 8)),
    ("Lostwick: High 74, low 59, chance of rain 40%, chance of finding Lostwick on any map also 40%, and falling.",
     (9, 8, 9, 8, 8)),
    ("Mirage Falls: High 91, low 77, clear skies all day; the falls, the river, and exit 12 remain imaginary.",
     (9, 7, 9, 7, 8)),
    ("Vanishburg: High 69, low 51, dense fog all day; visibility zero, which locals call proof the city was ever there.",
     (10, 8, 9, 8, 7)),
    ("Nullport: High 70, low 55, 0% chance of rain, 100% chance of nonexistence; commuters should not depart for there.",
     (10, 8, 9, 8, 8)),
    ("Vapor Springs: High 81, low 64, sunny, 100% chance the city evaporates by noon; it should re-form overnight.",
     (10, 10, 10, 10, 9)),
    ("Placeholder City: High 72, low 54, sunny, 10% chance of rain, 100% chance of replacement by a real city at noon.",
     (10, 8, 9, 8, 8)),
]

def score(scores):
    weights = (5, 4, 3, 2, 1)
    return sum(s * w for s, w in zip(scores, weights))

def main():
    winner = max(CANDIDATES, key=lambda c: score(c[1]))[0]
    n = len(winner)
    assert 1 <= n <= 120, f"char count {n} outside gate 1..120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(winner)

if __name__ == "__main__":
    main()
