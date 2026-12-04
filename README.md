# Mind Companion (Mental Health Companion)

A Django web app that gives a private wellbeing check-in and personalised suggestions:
motivational videos, music, articles/podcasts and exercises in Telugu, Hindi and English.

## Run it
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

Open http://127.0.0.1:8000/

Optional: set YOUTUBE_API_KEY (YouTube Data API v3) to enable the in-page "Play here" player.
Without a key every card opens a YouTube / Spotify / YouTube Music search.
Production: set DJANGO_DEBUG=0, DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS.

## Where things live
- app/content.py   all curated videos, music, articles, exercises, helplines (edit to add content)
- app/recommend.py questionnaire, transparent wellness score, personalised ranking
- app/ml.py        experimental ML model, trained once, honest cross-validated accuracy
- app/views.py, mh/urls.py   pages and routes
- templates/, app/static/    new UI

A self-care tool, not a medical device or a diagnosis. Free 24x7 helpline in India: Tele-MANAS 14416.
