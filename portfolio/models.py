from django.db import models


class Project(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    technology = models.CharField(max_length=200)

    github = models.URLField(blank=True)

    created_at = models.DateField()

    def __str__(self):
        return self.title