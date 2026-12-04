from django.db import models


class User(models.Model):
    id = models.AutoField(primary_key=True)
    firstname = models.CharField(max_length=250)
    password = models.CharField(max_length=250)          # stores a salted hash (see views.register)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=250)
    phone = models.CharField(max_length=250, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.email


class User1(models.Model):   # unused legacy table, kept so the old migration stays valid
    id = models.AutoField(primary_key=True)
    firstname = models.CharField(max_length=250)
    password = models.CharField(max_length=250)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=250)
    phone = models.CharField(max_length=250)
    address = models.TextField()


class Assessment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="assessments")
    created = models.DateTimeField(auto_now_add=True)
    answers = models.JSONField(default=dict)
    languages = models.JSONField(default=list)
    score = models.IntegerField()
    level = models.CharField(max_length=20)
    ml_label = models.CharField(max_length=30, blank=True)

    @property
    def calm(self):
        return max(0, 100 - self.score)

    class Meta:
        ordering = ["-created"]
