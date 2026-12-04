import random
from functools import wraps

from django.contrib.auth.hashers import check_password, make_password
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.db import IntegrityError

from . import content as C, ml, recommend as R, youtube
from .models import Assessment, User


# ── helpers ────────────────────────────────────────────────────────────────
def current_user(request):
    email = request.session.get("useremail")
    return User.objects.filter(email=email).first() if email else None


def login_required(view):
    @wraps(view)
    def wrapper(request, *a, **kw):
        user = current_user(request)
        if not user:
            messages.info(request, "Please sign in to continue.")
            return redirect(f"/login/?next={request.path}")
        request.mh_user = user
        return view(request, *a, **kw)
    return wrapper


def page(request, template, **ctx):
    ctx.setdefault("user", current_user(request))
    ctx.setdefault("helpline", C.HELPLINES[0])
    return render(request, template, ctx)


def _prefs(request):
    return R.clean_langs(request.GET.getlist("lang")) if request.GET.get("lang") else [c for c, _ in R.LANGS]


# ── public pages ───────────────────────────────────────────────────────────
def home(request):
    return page(request, "home.html", affirmation=random.choice(C.AFFIRMATIONS),
                counts=dict(videos=len(C.VIDEOS), music=len(C.MUSIC), articles=len(C.ARTICLES), exercises=len(C.EXERCISES)))


def help_page(request):
    return page(request, "help.html", emergency=C.EMERGENCY_NOTE)


def breathe(request):
    return page(request, "breathe.html")


def insights(request):
    return page(request, "insights.html", info=ml.insights())


def yt_json(request):
    q = (request.GET.get("q") or "")[:120]
    return JsonResponse({"enabled": youtube.enabled(), "items": youtube.search(q) if q else []})


# ── auth ───────────────────────────────────────────────────────────────────
def register(request):
    if request.method == "POST":
        p = request.POST
        name, email, pw = p.get("username", "").strip(), p.get("email", "").strip().lower(), p.get("password", "")
        errors = []
        if not name: errors.append("Please enter your name.")
        if "@" not in email: errors.append("Please enter a valid email.")
        if len(pw) < 6: errors.append("Password must be at least 6 characters.")
        try:
            age = int(p.get("age") or 0)
            if not 10 <= age <= 100: errors.append("Please enter a valid age (10–100).")
        except ValueError:
            age = 0; errors.append("Age must be a number.")
        if email and User.objects.filter(email=email).exists(): errors.append("That email is already registered – try signing in.")
        if errors:
            for e in errors: messages.error(request, e)
            return page(request, "register.html", form=p)
        try:
            User.objects.create(firstname=name, email=email, password=make_password(pw), age=age,
                                gender=p.get("gender", ""), phone=p.get("phone", ""), address=p.get("address", ""))
        except IntegrityError:
            messages.error(request, "That email is already registered.")
            return page(request, "register.html", form=p)
        messages.success(request, "Account created. Please sign in.")
        return redirect("login")
    return page(request, "register.html", form={})


def login(request):
    nxt = request.GET.get("next") or request.POST.get("next") or "/dashboard/"
    if not nxt.startswith("/") or nxt.startswith("//"):
        nxt = "/dashboard/"
    if request.method == "POST":
        ident, pw = request.POST.get("username", "").strip(), request.POST.get("password", "")
        user = (User.objects.filter(email__iexact=ident).first() or User.objects.filter(firstname=ident).first())
        ok = False
        if user:
            if check_password(pw, user.password):
                ok = True
            elif user.password == pw:                     # legacy plaintext account → upgrade to a hash
                user.password = make_password(pw); user.save(update_fields=["password"]); ok = True
        if ok:
            request.session.cycle_key()
            request.session["useremail"] = user.email
            return redirect(nxt)
        messages.error(request, "Incorrect email/username or password.")
    return page(request, "login.html", next=nxt)


def logout(request):
    request.session.flush()
    messages.success(request, "You've been signed out. Take care!")
    return redirect("home")


# ── signed-in pages ────────────────────────────────────────────────────────
@login_required
def dashboard(request):
    user = request.mh_user
    last = user.assessments.first()
    history = list(user.assessments.all()[:8])[::-1]
    return page(request, "dashboard.html", last=last, history=history,
                affirmation=random.choice(C.AFFIRMATIONS), level_text=R.LEVEL_TEXT.get(last.level) if last else None)


@login_required
def assess(request):
    user = request.mh_user
    if request.method == "POST":
        answers = R.clean_answers(request.POST)
        langs = R.clean_langs(request.POST.getlist("lang"))
        score, level, needs, crisis, factors = R.profile(answers, user.age)
        a = Assessment.objects.create(user=user, answers=answers, languages=langs, score=score, level=level)
        return redirect("result", pk=a.pk)
    last = user.assessments.first()
    return page(request, "assess.html", questions=R.QUESTIONS, langs=R.LANGS,
                prev_langs=last.languages if last else [c for c, _ in R.LANGS])


@login_required
def result(request, pk):
    a = get_object_or_404(Assessment, pk=pk, user=request.mh_user)
    score, level, needs, crisis, factors = R.profile(a.answers, a.user.age)
    title, text = R.LEVEL_TEXT[level]
    sugg = R.build_suggestions(needs, a.languages)
    plan = [x for x in (
        next((e for e in sugg["exercises"] if e["minutes"] <= 5), sugg["exercises"][0]),
        sugg["music"][0] if sugg["music"] else None,
        sugg["videos"][0] if sugg["videos"] else None) if x]
    return page(request, "result.html", a=a, score=score, level=level, title=title, text=text, crisis=crisis,
                factors=factors, s=sugg, calm=100 - score, plan=plan, langs=a.languages,
                lang_names=[C.LANG_SHORT[l] for l in a.languages], yt_enabled=youtube.enabled())


# ── content library (public) ───────────────────────────────────────────────
def _library(request, template, items, extra=None):
    lang, tag = request.GET.get("lang") or None, request.GET.get("tag") or None
    ctx = dict(items=R.filter_items(items, lang, tag), lang=lang, tag=tag, langs=R.LANGS,
               tags=[(k, v) for k, v in R.NEED_LABELS.items()], yt_enabled=youtube.enabled())
    ctx.update(extra or {})
    return page(request, template, **ctx)


def videos(request):
    return _library(request, "library.html", C.VIDEOS, dict(section="videos", title="Motivational videos",
                    blurb="Telugu, Hindi and English talks, stories and guided sessions.", icon="🎬"))


def music(request):
    return _library(request, "library.html", C.MUSIC, dict(section="music", title="Music for your mood",
                    blurb="Telugu, Hindi, English and instrumental – open on YouTube, Spotify or YouTube Music.", icon="🎵"))


def articles(request):
    return _library(request, "library.html", C.ARTICLES, dict(section="articles", title="Articles & podcasts",
                    blurb="Trusted health sources (WHO, NHS, Govt. of India) plus Telugu and Hindi reading.", icon="📖"))


def exercises(request):
    return _library(request, "library.html", C.EXERCISES, dict(section="exercises", title="Exercises & practices",
                    blurb="Breathing, grounding, yoga, movement, sleep and mindset – with simple steps.", icon="🧘"))
