from django.db import models
from django.conf import settings

from apps.partners.models import Partner


class Call(models.Model):
    class CallType(models.TextChoices):
        VOICE = 'voice', 'Voice'
        VIDEO = 'video', 'Video'

    class CallStatus(models.TextChoices):
        STARTED = 'started', 'Started'
        ENDED = 'ended', 'Ended'
        FAILED = 'failed', 'Failed'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='calls')
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, related_name='calls')

    call_type = models.CharField(max_length=10, choices=CallType.choices)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(blank=True, null=True)
    duration = models.PositiveIntegerField(default=0, help_text='seconds')

    coins_used = models.PositiveIntegerField(default=0)
    call_status = models.CharField(max_length=10, choices=CallStatus.choices, default=CallStatus.STARTED)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Call#{self.id} {self.user_id}->{self.partner_id} {self.call_type} {self.call_status}"
