from django.db import models

class Link(models.Model):
    original = models.URLField()
    short = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.short} -> {self.original}"

