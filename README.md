# Auratalk Admin (Django)

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Main URLs
- Dashboard (custom): `/` (login required)
- Django Admin: `/admin/`
- Swagger docs: `/api/schema/docs/`

## Partner onboarding endpoints (as per provided Flutter README)
- POST `/api/send-otp`
- POST `/api/verify-otp`
- POST `/api/partner/apply`
- POST `/api/upload-document`
- POST `/api/bank-details`
- POST `/api/application-submit`
- GET  `/api/application-status`
- GET  `/api/profile`
- PUT  `/api/profile/update`
