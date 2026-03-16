from django.db import models


class Notification(models.Model):
    class Target(models.TextChoices):
        ALL_USERS = 'all_users', 'All Users'
        SPECIFIC_USERS = 'specific_users', 'Specific Users'
        PARTNERS = 'partners', 'Partners'

    title = models.CharField(max_length=120)
    message = models.TextField()
    target = models.CharField(max_length=20, choices=Target.choices)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
