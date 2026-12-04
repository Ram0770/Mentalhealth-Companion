from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("login/", views.login, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.logout, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("check-in/", views.assess, name="assess"),
    path("result/<int:pk>/", views.result, name="result"),
    path("videos/", views.videos, name="videos"),
    path("music/", views.music, name="music"),
    path("articles/", views.articles, name="articles"),
    path("exercises/", views.exercises, name="exercises"),
    path("breathe/", views.breathe, name="breathe"),
    path("help/", views.help_page, name="help"),
    path("model-insights/", views.insights, name="insights"),
    path("api/yt/", views.yt_json, name="yt"),
]
