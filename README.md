# Blog Plus

A Django blog with accounts, profile images, posts, likes, and sharing controls.

## Local setup

1. Create and activate a virtual environment.
2. Install dependencies: `python -m pip install -r requirements.txt`
3. Set the values in `.env.example` as environment variables. Development
   commands work without them, but a real secret is required in production.
   PowerShell example:

   ```powershell
   $env:DJANGO_SECRET_KEY = 'use-a-long-random-value-here'
   $env:DJANGO_DEBUG = 'True'
   $env:DJANGO_ALLOWED_HOSTS = 'localhost,127.0.0.1'
   ```

4. Run migrations: `python manage.py migrate`
5. Start the application: `python manage.py runserver`

## Deployment security

Set `DJANGO_ENV=production`, `DJANGO_DEBUG=False`, and provide a unique
`DJANGO_SECRET_KEY`. Configure exact public hosts in `DJANGO_ALLOWED_HOSTS`,
HTTPS origins in `DJANGO_CSRF_TRUSTED_ORIGINS`, and enable the HTTPS cookie
and redirect settings shown in `.env.example`.

Do not commit `.env`, `db.sqlite3`, collected static files, or user-uploaded profile pictures. The existing `media/profile_pics/me.jpg` may contain personal data; remove it before publishing if it is a real user image.
