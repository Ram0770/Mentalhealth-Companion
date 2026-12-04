"""Questionnaire definition, transparent wellness scoring, and personalised suggestions."""
import math
from . import content as C

# ── Questionnaire (6 short, gentle questions; options are (value, label)) ───
def _o(no, maybe, yes):
    return [("No", no), ("Maybe", maybe), ("Yes", yes)]


QUESTIONS = [
    dict(key="Mood_Swings", label="How has your mood been lately?",
         options=[("Low", "Fairly steady"), ("Medium", "Up and down"), ("High", "Very up and down")]),
    dict(key="Growing_Stress", label="Has stress been building up?", options=_o("Not really", "A little", "Yes, quite a bit")),
    dict(key="Changes_Habits", label="How are your sleep and eating?", options=_o("Normal", "A bit off", "Quite disturbed")),
    dict(key="Work_Interest", label="How is your interest in everyday things?", options=_o("Same as usual", "A little less", "Hard to enjoy things")),
    dict(key="Social_Weakness", label="How does being around people feel?", options=_o("Easy", "Sometimes hard", "Hard right now")),
    dict(key="Coping_Struggles", label="Is daily life hard to manage?", options=_o("Not at all", "Sometimes", "Often")),
]
# Questions we no longer ask are treated as "No" (neutral)
DEFAULTS = {"self_employed": "No", "family_history": "No", "treatment": "No", "Mental_Health_History": "No",
            "mental_health_interview": "No"}
DEFAULTS.update({q["key"]: q["options"][0][0] for q in QUESTIONS})
LANGS = [("te", "తెలుగు Telugu"), ("hi", "हिन्दी Hindi"), ("en", "English")]

NEED_LABELS = {
    "stress": "stress", "anxiety": "anxious thoughts", "low_mood": "low mood", "motivation": "motivation",
    "confidence": "confidence", "social": "feeling connected", "sleep": "sleep", "focus": "focus",
    "habits": "daily routine", "support": "getting support", "mood": "mood balance", "energy": "energy",
}


def clean_answers(post):
    out = {}
    for q in QUESTIONS:
        v = post.get(q["key"])
        out[q["key"]] = v if v in [o[0] for o in q["options"]] else DEFAULTS[q["key"]]
    for k, v in DEFAULTS.items():
        out.setdefault(k, v)
    return out


def clean_langs(values):
    ok = [c for c, _ in LANGS if c in values]
    return ok or [c for c, _ in LANGS]


# ── Transparent scoring ─────────────────────────────────────────────────────
def _w(v, yes=1.0, maybe=0.5):
    return yes if v == "Yes" else maybe if v == "Maybe" else 0.0


def age_group(age):
    if age is None: return "adult"
    return "genz" if age <= 28 else "senior" if age >= 60 else "adult"


def profile(a, age=None):
    """Return (score 0-100, level, needs dict, crisis flag, factors list)."""
    stress = _w(a["Growing_Stress"], 1)
    coping = _w(a["Coping_Struggles"], 1)
    mood = {"High": 1.0, "Medium": 0.5}.get(a["Mood_Swings"], 0.0)
    habits = _w(a["Changes_Habits"])
    hist = _w(a["Mental_Health_History"])
    work = _w(a["Work_Interest"])
    social = _w(a["Social_Weakness"])
    fam = _w(a["family_history"], 1)
    talk = {"No": 1.0, "Maybe": 0.5}.get(a["mental_health_interview"], 0.0)

    raw = 2 * stress + 2 * mood + 2 * coping + habits + hist + 1.5 * work + social + 0.5 * fam + talk
    score = min(100, round(100 * raw / 9.5))
    level = "steady" if score < 30 else "strain" if score < 60 else "high"
    crisis = score >= 60 or (coping and mood >= 1 and stress)

    needs = {
        "stress": 2 * stress + coping,
        "anxiety": stress + mood + coping,
        "low_mood": 1.5 * work + mood + 0.5 * coping,
        "motivation": 2 * work + 0.5 * hist,
        "confidence": 1.5 * social + talk,
        "social": 2 * social + talk,
        "sleep": 2 * habits + stress,
        "focus": work + stress,
        "habits": 2 * habits + 0.5 * work,
        "support": 2 * hist + fam + 0.5 * talk + (2 if crisis else 0),
        "mood": 2 * mood,
        "energy": work + 0.5 * habits + 0.5 * mood,
    }
    grp = age_group(age)
    needs["senior"] = 3.0 if grp == "senior" else 0.0
    needs["genz"] = 3.0 if grp == "genz" else 0.0
    for k in needs:           # small baseline so general wellbeing items still appear
        needs[k] += 0.3
    factors = [(NEED_LABELS[k], round(v, 1)) for k, v in sorted(needs.items(), key=lambda x: -x[1])
               if v > 0.8 and k in NEED_LABELS][:4]
    return score, level, needs, bool(crisis), factors


LEVEL_TEXT = {
    "steady": ("Feeling steady", "Things look mostly comfortable right now. Here are a few ideas to keep your balance."),
    "strain": ("A little stretched", "You may be carrying some pressure. Small, gentle steps like music, a short walk or a kind word to yourself can help."),
    "high": ("Time for extra care", "You seem to be carrying a lot. You don't have to handle it alone. Talking to someone you trust or a counsellor can help, and these gentle steps may ease things a little."),
}


# ── Personalised picks ──────────────────────────────────────────────────────
def _score(item, needs):
    return sum(needs.get(t, 0) for t in item["tags"])


def _why(item, needs):
    ts = sorted([t for t in item["tags"] if t in NEED_LABELS and needs.get(t, 0) > 0.8], key=lambda t: -needs[t])[:2]
    return [NEED_LABELS[t] for t in ts]


def pick(items, needs, langs, n=6, include_any=True):
    allowed = set(langs) | ({"any"} if include_any else set())
    pool = [dict(i, score=_score(i, needs), why=_why(i, needs)) for i in items if i["lang"] in allowed]
    pool.sort(key=lambda i: -i["score"])
    # round-robin across languages so each chosen language is represented
    buckets = {}
    for i in pool:
        buckets.setdefault(i["lang"], []).append(i)
    order = [l for l in list(langs) + ["any"] if l in buckets]
    out = []
    while len(out) < n and any(buckets.values()):
        for l in order:
            if buckets.get(l) and len(out) < n:
                out.append(buckets[l].pop(0))
    return out


def build_suggestions(needs, langs):
    return dict(
        videos=pick(C.VIDEOS, needs, langs, 6, include_any=False),
        music=pick(C.MUSIC, needs, langs, 6),
        articles=pick(C.ARTICLES, needs, langs, 6, include_any=False),
        exercises=pick(C.EXERCISES, needs, ["any"], 6),
    )


def filter_items(items, lang=None, tag=None):
    out = [i for i in items if (not lang or i["lang"] == lang)
           and (not tag or tag in i["tags"])]
    return out
