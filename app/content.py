"""
Curated wellbeing content for the Mental Health Companion.

Design notes
------------
* There was no content dataset, so everything here is hand-curated.
* Videos / music use YouTube, Spotify and YouTube Music *search links*
  (built by the helpers below). Search links never go dead, always show
  fresh results, and need no API key. A few individually verified links
  (WHO, NHS, Tele-MANAS, one Telugu video, one Telugu podcast episode) are
  listed as direct links.
* Each item carries `tags` (the needs it helps with) and `lang`
  ('te' Telugu, 'hi' Hindi, 'en' English, 'any' language-free).
  `recommend.py` uses these to personalise the lists.
* To add or change content, just edit the lists – no other code changes.

Needs / tags used everywhere:
  stress, anxiety, low_mood, motivation, confidence, social, sleep,
  focus, habits, support, mood, energy
"""
from urllib.parse import quote_plus, quote


def yt(q):
    return "https://www.youtube.com/results?search_query=" + quote_plus(q)


def spotify(q):
    return "https://open.spotify.com/search/" + quote(q)


def ytmusic(q):
    return "https://music.youtube.com/search?q=" + quote_plus(q)


LANG_NAMES = {"te": "తెలుగు · Telugu", "hi": "हिन्दी · Hindi", "en": "English", "any": "Any language"}
LANG_SHORT = {"te": "Telugu", "hi": "Hindi", "en": "English", "any": "Instrumental"}


def V(title, creator, lang, tags, desc, q=None, url=None, vid=None):
    return dict(kind="video", title=title, creator=creator, lang=lang, tags=tags, desc=desc,
                url=url or yt(q), query=q, vid=vid, is_search=url is None)


# ───────────────────────────── MOTIVATIONAL VIDEOS ─────────────────────────────
VIDEOS = [
    # Telugu
    V("Sharpen yourself – discipline & routine", "Venu Kalyan", "te", ["motivation", "habits", "energy"],
      "A Telugu motivational talk on discipline, daily routine and self-improvement.",
      url="https://www.youtube.com/watch?v=BlMEeEpwIM4", vid="BlMEeEpwIM4"),
    V("BR Shafi – Telugu motivation & personality development", "BR Shafi", "te", ["motivation", "confidence", "low_mood"],
      "Popular Telugu speaker on self-belief, careers and getting back up after failure.", q="BR Shafi Telugu motivational speech"),
    V("Dantu Muralikrishna – positive thinking talks", "Dantu Muralikrishna", "te", ["motivation", "stress", "low_mood"],
      "Calm, wisdom-led Telugu talks that simplify life problems and build a positive outlook.", q="Dantu Muralikrishna Telugu motivational"),
    V("Sripadaram – small changes, big results", "Sripadaram", "te", ["habits", "motivation", "focus"],
      "Practical Telugu self-improvement advice that is easy to follow.", q="Sripadaram Telugu motivation"),
    V("Telugu study & exam motivation", "Various creators", "te", ["motivation", "focus", "stress"],
      "Short Telugu videos for students: focus, exam stress, consistency.", q="Telugu study motivation students exam stress"),
    V("Telugu stories of people who never gave up", "Various creators", "te", ["motivation", "confidence", "low_mood"],
      "Real-life Telugu success and comeback stories.", q="Telugu inspirational real life success stories"),
    V("Garikapati Narasimha Rao – life lessons", "Garikapati Narasimha Rao", "te", ["stress", "low_mood", "support"],
      "Well-known Telugu pravachanam on handling life's ups and downs with a steady mind.", q="Garikapati Narasimha Rao motivational speech"),
    V("Chaganti Koteswara Rao – peace of mind", "Chaganti Koteswara Rao", "te", ["stress", "anxiety", "sleep"],
      "Gentle Telugu discourses on contentment and inner peace.", q="Chaganti Koteswara Rao peace of mind pravachanam"),
    V("Telugu guided meditation for stress", "Various creators", "te", ["stress", "anxiety", "sleep"],
      "Guided meditation in Telugu to slow down racing thoughts.", q="Telugu guided meditation stress relief"),
    # Hindi
    V("Sandeep Maheshwari – change your mindset", "Sandeep Maheshwari", "hi", ["motivation", "confidence", "focus"],
      "Hindi talks on confidence, focus and stopping overthinking.", q="Sandeep Maheshwari motivation overthinking"),
    V("Gaur Gopal Das – life lessons (Hindi)", "Gaur Gopal Das", "hi", ["stress", "low_mood", "support"],
      "Warm, story-driven Hindi talks on peace, gratitude and relationships.", q="Gaur Gopal Das Hindi life lessons peace"),
    V("Hindi motivation for hard days", "Various creators", "hi", ["low_mood", "motivation", "energy"],
      "Short Hindi videos to lift your mood and restart your day.", q="Hindi motivational video low mood"),
    V("Hindi guided meditation for anxiety", "Various creators", "hi", ["anxiety", "stress", "sleep"],
      "Calm guided meditation in Hindi.", q="Hindi guided meditation anxiety relief"),
    V("Hindi: exam & career stress", "Various creators", "hi", ["stress", "focus", "motivation"],
      "Hindi talks for students and job-seekers handling pressure.", q="Hindi motivation students career stress"),
    # English
    V("Jay Shetty – how to calm your mind", "Jay Shetty", "en", ["stress", "anxiety", "habits"],
      "Short, practical English videos on overthinking, habits and purpose.", q="Jay Shetty calm your mind overthinking"),
    V("TED – the power of vulnerability", "Brené Brown (TED)", "en", ["social", "confidence", "support"],
      "A classic talk on connection, shame and why asking for help is strength.", q="Brene Brown The power of vulnerability TED"),
    V("TED talks on mental health & anxiety", "TED / TEDx", "en", ["anxiety", "support", "stress"],
      "Short expert talks that normalise mental health struggles.", q="TED talk anxiety mental health"),
    V("TEDx – how to stay motivated", "TEDx", "en", ["motivation", "habits", "focus"],
      "Evidence-based talks on building motivation and habits.", q="TEDx how to stay motivated habits"),
    V("Simon Sinek – finding your purpose", "Simon Sinek", "en", ["motivation", "low_mood", "confidence"],
      "Talks on purpose, resilience and showing up when it's hard.", q="Simon Sinek purpose resilience talk"),
    V("Building self-confidence (English)", "Various creators", "en", ["confidence", "social"],
      "Practical English videos on self-esteem and social confidence.", q="how to build self confidence psychology talk"),
    V("Guided meditation for sleep (English)", "Various creators", "en", ["sleep", "anxiety", "stress"],
      "Sleep meditations and body-scans.", q="guided sleep meditation 20 minutes"),
    V("Dealing with burnout (English)", "Various creators", "en", ["stress", "energy", "habits"],
      "Understanding and recovering from burnout.", q="how to recover from burnout talk"),
    V("Gentle chair yoga & stretching (for 55+)", "Various creators", "en", ["senior", "stress", "energy", "mood"],
      "Slow, seated yoga and joint-friendly stretches.", q="chair yoga for seniors gentle stretching"),
    V("Telugu bhajans & peaceful pravachanam", "Various creators", "te", ["senior", "stress", "sleep", "anxiety"],
      "Calm devotional listening for a restful mind.", q="Telugu bhajans peaceful morning"),
    V("Yoga & pranayama in Telugu (easy level)", "Various creators", "te", ["senior", "stress", "energy", "habits"],
      "Simple breathing and yoga routines in Telugu.", q="Telugu yoga pranayama beginners easy"),
    V("Hindi yoga & pranayama for everyone", "Various creators", "hi", ["senior", "stress", "energy", "habits"],
      "Easy-paced Hindi yoga and breathing sessions.", q="Hindi yoga pranayama beginners seniors"),
    V("Stop doomscrolling – a calmer phone habit", "Various creators", "en", ["genz", "focus", "habits", "anxiety"],
      "Practical ways to cut screen overload and feel calmer.", q="how to stop doomscrolling digital detox"),
    V("Study, career & comparison stress (Gen Z)", "Various creators", "en", ["genz", "stress", "confidence", "motivation"],
      "Talks on exam pressure, comparison and finding your pace.", q="career confusion comparison stress young adults talk"),
    V("Telugu: career & life confusion for youth", "Various creators", "te", ["genz", "motivation", "confidence", "stress"],
      "Telugu talks for students and young professionals.", q="Telugu motivation youth career confusion"),
    V("Mood swings: why they happen", "Various creators", "en", ["mood", "support"],
      "Explainers from clinicians on mood changes and what helps.", q="mood swings explained psychologist"),
]

# ───────────────────────────────── MUSIC ──────────────────────────────────
def M(title, lang, tags, desc, q):
    return dict(kind="music", title=title, lang=lang, tags=tags, desc=desc, query=q,
                url=yt(q), spotify=spotify(q), ytmusic=ytmusic(q))


MUSIC = [
    # Telugu
    M("Telugu soothing melodies", "te", ["stress", "anxiety", "sleep", "low_mood"], "Soft Telugu film melodies for winding down.", "Telugu soothing melody songs jukebox"),
    M("Telugu feel-good hits", "te", ["low_mood", "energy", "mood"], "Upbeat Telugu songs to lift your mood.", "Telugu feel good songs jukebox"),
    M("Telugu motivational songs", "te", ["motivation", "confidence", "energy"], "High-energy Telugu songs for workouts and tough days.", "Telugu motivational songs jukebox"),
    M("Telugu peaceful devotional", "te", ["stress", "anxiety", "sleep"], "Peaceful bhajans and devotional songs in Telugu.", "Telugu devotional peaceful songs"),
    M("Telugu night-time relaxing songs", "te", ["sleep", "anxiety"], "Slow, gentle Telugu songs for bedtime.", "Telugu relaxing night songs"),
    M("Telugu friendship & togetherness songs", "te", ["social", "low_mood"], "Songs about friends and family to feel connected.", "Telugu friendship songs"),
    # Hindi
    M("Hindi soothing songs", "hi", ["stress", "anxiety", "sleep", "low_mood"], "Soft Hindi songs – unplugged and acoustic.", "Hindi soothing songs unplugged"),
    M("Hindi feel-good songs", "hi", ["low_mood", "energy", "mood"], "Cheerful Hindi songs to brighten the day.", "Hindi feel good songs playlist"),
    M("Hindi motivational songs", "hi", ["motivation", "confidence", "energy"], "Hindi songs about not giving up.", "Hindi motivational songs playlist"),
    M("Hindi sufi & peaceful", "hi", ["stress", "anxiety", "mood"], "Sufi and spiritual Hindi music for calm.", "Hindi sufi peaceful songs"),
    M("Hindi late-night chill", "hi", ["sleep", "anxiety"], "Slow Hindi songs for late-night unwinding.", "Hindi late night chill songs"),
    M("Hindi friendship & life songs", "hi", ["social", "low_mood"], "Songs about friends, home and belonging.", "Hindi friendship songs"),
    # English
    M("English calm acoustic", "en", ["stress", "anxiety", "low_mood"], "Gentle acoustic and indie for slowing down.", "calm acoustic songs playlist"),
    M("English uplifting pop", "en", ["low_mood", "energy", "mood"], "Feel-good English pop.", "feel good uplifting pop songs"),
    M("English motivational / workout", "en", ["motivation", "confidence", "energy"], "Energetic tracks for workouts and focus.", "motivational workout songs playlist"),
    M("Lo-fi beats for study & focus", "en", ["focus", "stress", "habits"], "Lo-fi instrumentals for concentration.", "lofi beats study focus"),
    M("English sleep & night songs", "en", ["sleep", "anxiety"], "Slow, quiet tracks for bedtime.", "sleep songs calm playlist"),
    M("Songs about hope & healing", "en", ["low_mood", "support", "mood"], "Songs that sit with hard feelings and lift you gently.", "songs about hope and healing playlist"),
    M("Telugu melodies – Sid Sriram & more", "te", ["low_mood", "mood", "stress"], "Modern Telugu melodies with a soulful voice.", "Sid Sriram Telugu melodies jukebox"),
    M("Telugu evergreen SPB hits", "te", ["mood", "stress", "low_mood"], "Timeless S. P. Balasubrahmanyam songs.", "SP Balasubrahmanyam Telugu evergreen hits"),
    M("Hindi – Arijit Singh soft songs", "hi", ["low_mood", "stress", "mood"], "Gentle, emotional Hindi songs.", "Arijit Singh soft romantic calm songs jukebox"),
    M("Hindi old classics (Kishore, Lata, Rafi)", "hi", ["mood", "stress", "social"], "Golden-era Hindi songs that feel like home.", "old hindi evergreen songs Kishore Kumar Lata Mangeshkar"),
    M("English – chill indie & folk", "en", ["stress", "mood", "low_mood"], "Warm, easy-listening indie and folk.", "chill indie folk playlist"),
    M("Old Telugu golden melodies", "te", ["senior", "mood", "social", "low_mood"], "Timeless Telugu film songs that feel like home.", "old Telugu golden melodies Ghantasala Susheela"),
    M("Telugu bhajans & kirtanalu", "te", ["senior", "stress", "sleep", "anxiety"], "Peaceful devotional music for mornings and evenings.", "Telugu bhajans kirtanalu peaceful"),
    M("Hindi retro classics for the evening", "hi", ["senior", "mood", "social"], "Gentle old Hindi songs.", "hindi retro classics old songs evening"),
    M("Telugu / Hindi lo-fi chill (study & focus)", "any", ["genz", "focus", "stress"], "Lo-fi beats to study, work or unwind.", "lofi telugu hindi chill beats study"),
    M("Gen Z reset: feel-good indie & pop", "en", ["genz", "mood", "energy", "low_mood"], "Easygoing, current feel-good tracks.", "feel good indie pop playlist"),
    # Instrumental / any language
    M("Relaxing piano", "any", ["stress", "anxiety", "sleep", "focus"], "Slow solo piano, no lyrics.", "relaxing piano music stress relief"),
    M("Indian flute meditation", "any", ["stress", "anxiety", "sleep"], "Bansuri flute for deep relaxation.", "bansuri flute meditation music"),
    M("Veena / Carnatic instrumental calm", "any", ["stress", "focus", "mood"], "Gentle Carnatic instrumentals.", "veena carnatic instrumental relaxing"),
    M("Rain & nature sounds", "any", ["sleep", "anxiety", "focus"], "Rainfall, forest and ocean sounds.", "rain and nature sounds for sleep"),
    M("Binaural / 432 Hz calm", "any", ["anxiety", "sleep", "stress"], "Slow ambient tones for relaxation.", "432 hz relaxing ambient music"),
]

# ───────────────────────────── ARTICLES & PODCASTS ─────────────────────────────
def A(title, source, lang, tags, desc, url, verified=True):
    return dict(kind="article", title=title, source=source, lang=lang, tags=tags, desc=desc, url=url, verified=verified)


def gsearch(q, lang=None):
    u = "https://www.google.com/search?q=" + quote_plus(q)
    return u + (f"&hl={lang}&lr=lang_{lang}" if lang else "")


ARTICLES = [
    A("Depressive disorder (depression) – fact sheet", "World Health Organization", "en", ["low_mood", "support"],
      "Symptoms, causes, treatment and when to seek care.", "https://www.who.int/news-room/fact-sheets/detail/depression"),
    A("Be active for your mental health", "NHS Every Mind Matters", "en", ["mood", "energy", "stress", "low_mood"],
      "How even a few minutes of movement lifts mood and reduces worry.", "https://www.nhs.uk/every-mind-matters/mental-wellbeing-tips/be-active/"),
    A("Exercise for depression", "NHS", "en", ["low_mood", "energy", "habits"],
      "What kinds of activity help, and how to get started.", "https://www.nhs.uk/conditions/stress-anxiety-depression/exercise-for-depression/"),
    A("Every Mind Matters – tips & your Mind Plan", "NHS", "en", ["stress", "anxiety", "sleep", "low_mood"],
      "Free, practical advice for stress, anxiety, low mood and sleep.", "https://www.nhs.uk/every-mind-matters/"),
    A("Tele-MANAS – free 24×7 mental health helpline", "Government of India (PIB)", "en", ["support"],
      "Call 14416 or 1-800-891-4416, free, multi-language support.", "https://pib.gov.in/PressReleasePage.aspx?PRID=2022057"),
    A("Mental health: what is Tele-MANAS and how to use it", "Vikaspedia", "en", ["support"],
      "How the helpline works, who can call, and what to expect.", "https://en.vikaspedia.in/viewcontent/health/mental-health/tele-manas"),
    A("TGV Telugu podcast – Mental health ఎందుకు sentimental గా అనిపిస్తుంది (Ep. 154)", "TGV Telugu", "te", ["support", "stress", "anxiety"],
      "A Telugu podcast episode on mental health, stress and self-care.", "https://shows.acast.com/tgvtelugu/episodes/tgvt154"),
    A("TGV Telugu – Building confidence & overcoming self-doubt", "TGV Telugu", "te", ["confidence", "motivation"],
      "Telugu podcast conversation on self-doubt and confidence.", "https://shows.acast.com/tgvtelugu/episodes/building-confidence-overcoming-self-doubt-jagan-mantha-and-n"),
    A("Telugu articles: stress & anxiety tips", "Web search (Telugu)", "te", ["stress", "anxiety"],
      "Search results in Telugu for stress and anxiety self-help.", gsearch("ఒత్తిడి తగ్గించుకోవడం ఎలా మానసిక ఆరోగ్యం చిట్కాలు", "te"), verified=False),
    A("Telugu articles: depression & low mood", "Web search (Telugu)", "te", ["low_mood", "support"],
      "Search results in Telugu on low mood and when to seek help.", gsearch("డిప్రెషన్ లక్షణాలు చికిత్స మానసిక ఆరోగ్యం", "te"), verified=False),
    A("Telugu articles: better sleep", "Web search (Telugu)", "te", ["sleep", "habits"],
      "Search results in Telugu on sleep habits.", gsearch("మంచి నిద్ర కోసం చిట్కాలు", "te"), verified=False),
    A("Hindi articles: तनाव कम करने के तरीके", "Web search (Hindi)", "hi", ["stress", "anxiety"],
      "Search results in Hindi for stress management.", gsearch("तनाव कम करने के तरीके मानसिक स्वास्थ्य", "hi"), verified=False),
    A("Hindi articles: अवसाद के लक्षण और इलाज", "Web search (Hindi)", "hi", ["low_mood", "support"],
      "Search results in Hindi on low mood and treatment.", gsearch("अवसाद के लक्षण और इलाज", "hi"), verified=False),
    A("Hindi articles: अच्छी नींद के लिए टिप्स", "Web search (Hindi)", "hi", ["sleep", "habits"],
      "Search results in Hindi on sleep.", gsearch("अच्छी नींद के लिए टिप्स", "hi"), verified=False),
    A("Overcoming overthinking – evidence-based tips", "Web search (English)", "en", ["anxiety", "stress", "focus"],
      "Search results on practical anti-overthinking techniques.", gsearch("how to stop overthinking CBT techniques", "en"), verified=False),
    A("Building social confidence – psychology tips", "Web search (English)", "en", ["social", "confidence"],
      "Search results on easing social anxiety and connecting.", gsearch("how to overcome social anxiety self help", "en"), verified=False),
    A("Healthy daily routine for mental wellbeing", "Web search (English)", "en", ["habits", "energy", "mood"],
      "Search results on sleep, food, movement and routine.", gsearch("daily routine for mental wellbeing sleep exercise food", "en"), verified=False),
]

# ───────────────────────── EXERCISES & PRACTICES (original content) ─────────────────────────
def E(title, minutes, tags, desc, steps, icon, kind="Practice", video=None):
    return dict(kind="exercise", title=title, minutes=minutes, tags=tags, desc=desc,
                steps=steps, icon=icon, type=kind, video=yt(video) if video else None, lang="any")


EXERCISES = [
    E("Box breathing", 3, ["stress", "anxiety", "focus"], "A steady 4-4-4-4 breath that calms the nervous system.",
      ["Sit comfortably, shoulders relaxed.", "Breathe in through the nose for 4 counts.", "Hold for 4 counts.",
       "Breathe out slowly for 4 counts.", "Hold empty for 4 counts. Repeat 6–8 rounds."], "🫁", "Breathing", "box breathing guided 4 minutes"),
    E("4-7-8 breathing", 4, ["sleep", "anxiety", "stress"], "A slow, long-exhale pattern many people use before sleep.",
      ["Breathe in quietly through the nose for 4.", "Hold for 7.", "Exhale through the mouth for 8.",
       "Repeat 4 rounds. Stop if you feel dizzy and breathe normally."], "🌙", "Breathing", "4-7-8 breathing technique guided"),
    E("5-4-3-2-1 grounding", 3, ["anxiety", "stress", "mood"], "Brings attention back to the present when thoughts are racing.",
      ["Name 5 things you can see.", "4 things you can feel (touch).", "3 things you can hear.",
       "2 things you can smell.", "1 thing you can taste. Breathe slowly between each."], "🌿", "Grounding"),
    E("10-minute mood-lift walk", 10, ["low_mood", "energy", "mood", "habits"], "Light activity outdoors boosts mood and energy.",
      ["Step outside, ideally in daylight.", "Walk at a comfortable pace, phone in pocket.",
       "Notice three things around you (trees, sounds, sky).", "Aim to do this daily – short walks count."], "🚶", "Movement"),
    E("Desk stretch break", 5, ["stress", "energy", "focus", "habits"], "Release neck, shoulder and back tension from long sitting.",
      ["Neck: tilt ear to shoulder, 20 s each side.", "Shoulder rolls: 10 backward, 10 forward.",
       "Seated twist: 20 s each side.", "Stand, reach up, then fold forward gently for 20 s."], "🧘", "Movement", "5 minute desk stretches"),
    E("Progressive muscle relaxation", 10, ["stress", "sleep", "anxiety"], "Tense and release muscle groups to drop body tension.",
      ["Lie down or sit. Start with your feet.", "Tense a muscle group for 5 seconds.",
       "Release suddenly and notice the difference for 10 seconds.", "Move up: calves, thighs, stomach, hands, arms, shoulders, face."], "😌", "Relaxation", "progressive muscle relaxation guided"),
    E("Gentle yoga: child's pose & cat-cow", 8, ["stress", "anxiety", "mood", "sleep"], "Slow floor poses linked with the breath.",
      ["Cat-cow: on hands and knees, arch and round your spine with the breath, 10 rounds.",
       "Child's pose: sit back on heels, forehead down, arms forward, 1 minute.",
       "Finish lying on your back with knees hugged in for 30 s."], "🪷", "Yoga", "gentle yoga for stress beginners"),
    E("Surya Namaskar (easy pace)", 12, ["energy", "low_mood", "habits", "motivation"], "A flowing morning sequence to wake up body and mind.",
      ["Warm up with shoulder and hip circles.", "Do 3–5 rounds at a slow pace, matching breath to movement.",
       "Rest in standing pose for 5 breaths.", "Skip if you have back, wrist or blood-pressure issues – check with a doctor first."], "☀️", "Yoga", "surya namaskar beginners"),
    E("Three good things (gratitude journal)", 5, ["low_mood", "mood", "habits"], "A simple writing habit shown to shift attention to what's working.",
      ["Each night, write 3 things that went okay today.", "Add one line on why each happened.",
       "Keep it small – a good chai counts.", "Read the list back when you feel low."], "📓", "Writing"),
    E("Brain dump before sleep", 5, ["sleep", "anxiety", "stress"], "Move worries from your head onto paper.",
      ["Set a 5-minute timer.", "Write everything on your mind, unfiltered.",
       "Circle the 1 thing you can do tomorrow; write the first step.", "Close the notebook – it's parked until morning."], "✍️", "Writing"),
    E("Reach-out message (5 minutes)", 5, ["social", "low_mood", "support"], "Small connection beats isolation.",
      ["Pick one person you trust – friend, sibling, teacher, colleague.", "Send: \"Hey, been a bit stressed – free for a quick call?\"",
       "If calling feels hard, start with a voice note or a walk together.", "If you feel unsafe or hopeless, call Tele-MANAS 14416 now."], "💬", "Connection"),
    E("Sleep wind-down routine", 30, ["sleep", "habits", "anxiety"], "A repeatable pre-sleep routine helps your body switch off.",
      ["Same wake-up time daily, even on weekends.", "Stop screens ~30–60 minutes before bed or use night mode.",
       "Dim lights, warm shower or herbal tea, light stretching.", "If awake for 20+ minutes, get up, do something quiet, return when sleepy."], "🛏️", "Sleep"),
    E("Two-minute start rule", 2, ["motivation", "habits", "focus"], "Beat procrastination by making the first step tiny.",
      ["Choose one task you've been avoiding.", "Commit to only 2 minutes.", "Set a timer and begin – open the book, write one line, put on shoes.",
       "Often you'll keep going. If not, you still showed up."], "⏱️", "Mindset"),
    E("Chair yoga & gentle joint moves", 10, ["senior", "energy", "mood", "stress"], "Seated, low-impact movement for stiffness and low energy.",
      ["Sit tall on a sturdy chair, feet flat.", "Roll shoulders back 8 times, then neck gently side to side.",
       "Raise arms overhead while breathing in, lower while breathing out (6 times).", "March gently in place for 30 seconds. Stop if anything hurts; check with your doctor first."], "🪑", "Gentle movement", "chair yoga for seniors"),
    E("Evening walk with someone", 20, ["senior", "social", "mood", "sleep"], "A slow walk and a chat lifts mood and helps sleep.",
      ["Pick a flat, familiar route and comfortable shoes.", "Invite a family member, neighbour or friend.", "Walk slowly and talk about anything pleasant.", "Rest whenever you like."], "🌇", "Movement"),
    E("One-hour phone break", 60, ["genz", "anxiety", "focus", "habits", "sleep"], "Give your mind a quiet hour from notifications.",
      ["Put the phone on Do Not Disturb and out of reach.", "Do something with your hands: draw, cook, tidy or walk.", "Notice how your mind feels after 20 minutes.", "Do this daily before bed if you can."], "📵", "Mindset"),
    E("Pomodoro focus sprint", 25, ["focus", "motivation", "stress"], "25 minutes focused, 5 minutes rest.",
      ["Pick ONE task. Phone away.", "Work for 25 minutes.", "Take a 5-minute break: water, stretch, window.",
       "After 4 rounds take a 15–20 minute break."], "🍅", "Focus"),
    E("Mindful music listening", 10, ["stress", "anxiety", "mood"], "Use your favourite calm song as an anchor.",
      ["Put on a calm track (Telugu, Hindi or English).", "Close your eyes. Follow one instrument for the whole song.",
       "When your mind wanders, gently return to it.", "Notice how your body feels at the end."], "🎧", "Mindfulness"),
]

# ──────────────────────────── HELPLINES ────────────────────────────
HELPLINES = [
    dict(name="Tele-MANAS (Govt. of India)", number="14416", alt="1-800-891-4416",
         detail="Free, 24×7, confidential, multi-language tele-mental-health support across India.",
         url="https://pib.gov.in/PressReleasePage.aspx?PRID=2022057"),
]
EMERGENCY_NOTE = "If you or someone near you is in immediate danger, call your local emergency number (112 in India) or go to the nearest hospital."

AFFIRMATIONS = [
    "You don't have to do everything today. One small step is enough.",
    "Feeling low is not weakness. It's a signal to be kind to yourself.",
    "Progress is not a straight line. Rest is part of the journey.",
    "Asking for help is a sign of strength, not failure.",
    "This feeling is real, and it is not permanent.",
    "మెల్లగా అయినా ముందుకు వెళ్లడమే విజయం. (Moving forward, even slowly, is success.)",
    "छोटे कदम भी मंज़िल तक पहुँचाते हैं। (Small steps also reach the destination.)",
]
