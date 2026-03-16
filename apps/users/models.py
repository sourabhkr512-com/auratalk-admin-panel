from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser):
    """App User model (used for both users & partners logins via mobile)."""

    class Gender(models.TextChoices):
        MALE = 'male', 'Male'
        FEMALE = 'female', 'Female'
        OTHER = 'other', 'Other'

    name = models.CharField(max_length=120, blank=True)
    mobile = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True)

    gender = models.CharField(max_length=10, choices=Gender.choices, blank=True)
    wallet_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    country = models.CharField(max_length=60, blank=True)
    language = models.CharField(max_length=60, blank=True)
    profile_image = models.ImageField(upload_to='users/', blank=True, null=True)

    is_blocked = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.username:
            self.username = self.mobile
        if not self.name:
            self.name = (self.get_full_name() or '').strip() or self.username
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.mobile})"


class OTPRequest(models.Model):
    class Purpose(models.TextChoices):
        USER_LOGIN = 'user_login', 'User Login'
        PARTNER_LOGIN = 'partner_login', 'Partner Login'

    mobile = models.CharField(max_length=20, db_index=True)
    otp = models.CharField(max_length=6)
    purpose = models.CharField(max_length=20, choices=Purpose.choices)

    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_verified = models.BooleanField(default=False)

    @property
    def is_expired(self):
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"OTP({self.mobile}, {self.purpose}, verified={self.is_verified})"
