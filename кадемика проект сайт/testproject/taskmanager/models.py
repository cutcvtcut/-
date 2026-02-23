from django.db import models


class Task(models.Model):
    title = models.CharField('title', max_length=50)
    description = models.CharField('description', max_length=100)

    def __str__(self):
        return self.title