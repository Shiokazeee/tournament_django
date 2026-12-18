from django.db import models


class Participant(models.Model):
    name = models.CharField(max_length=50)
    nickname = models.CharField(max_length=50, unique=True)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    age = models.IntegerField()

    def __str__(self):
        return f'{self.nickname} ({self.name})'