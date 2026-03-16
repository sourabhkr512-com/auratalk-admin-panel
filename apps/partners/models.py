from django.db import models
from django.conf import settings


class Partner(models.Model):
    class Gender(models.TextChoices):
        MALE = 'male', 'Male'
        FEMALE = 'female', 'Female'
        OTHER = 'other', 'Other'

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        APPROVED = 'approved', 'Approved'
        REJECTED = 'rejected', 'Rejected'
        BLOCKED = 'blocked', 'Blocked'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='partner',
    )

    name = models.CharField(max_length=120)
    mobile = models.CharField(max_length=20, unique=True)
    age = models.PositiveIntegerField(default=18)
    gender = models.CharField(max_length=10, choices=Gender.choices, blank=True)

    profile_photo = models.ImageField(upload_to='partners/', blank=True, null=True)
    bio = models.TextField(blank=True)
    languages = models.CharField(max_length=200, blank=True, help_text='Comma separated')
    skills = models.CharField(max_length=200, blank=True)

    call_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    video_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    wallet_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    online_status = models.BooleanField(default=False)
    verification_status = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.mobile})"


class PartnerApplication(models.Model):
    class ApplicationStatus(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        SUBMITTED = 'submitted', 'Submitted'
        UNDER_REVIEW = 'under_review', 'Under Review'
        APPROVED = 'approved', 'Approved'
        REJECTED = 'rejected', 'Rejected'

    partner = models.OneToOneField(Partner, on_delete=models.CASCADE, related_name='application')

    city = models.CharField(max_length=80, blank=True)
    state = models.CharField(max_length=80, blank=True)
    agency_name = models.CharField(max_length=120, blank=True)

    status = models.CharField(max_length=20, choices=ApplicationStatus.choices, default=ApplicationStatus.DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class KYCDocument(models.Model):
    class DocType(models.TextChoices):
        SELFIE = 'selfie', 'Selfie'
        ID_FRONT = 'id_front', 'ID Front'
        ID_BACK = 'id_back', 'ID Back'

    partner = models.ForeignKey(Partner, on_delete=models.CASCADE, related_name='kyc_documents')
    doc_type = models.CharField(max_length=20, choices=DocType.choices)
    file = models.FileField(upload_to='partner_kyc/')
    created_at = models.DateTimeField(auto_now_add=True)


class PartnerBankDetails(models.Model):
    partner = models.OneToOneField(Partner, on_delete=models.CASCADE, related_name='bank_details')
    upi_id = models.CharField(max_length=120, blank=True)
    bank_account = models.CharField(max_length=50, blank=True)
    ifsc = models.CharField(max_length=20, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
