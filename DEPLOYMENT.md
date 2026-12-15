# Deployment

The application is a Django WSGI site. The `Procfile` starts it with Gunicorn.
Configure these environment variables in the hosting service before deployment:

- `DJANGO_DEBUG=False`
- `DJANGO_SECRET_KEY`: a newly generated private key; never reuse the development value.
- `DJANGO_ALLOWED_HOSTS`: comma-separated public hostnames without URL schemes.
- `DJANGO_CSRF_TRUSTED_ORIGINS`: comma-separated HTTPS origins, including schemes.
- `DATABASE_URL`: a persistent PostgreSQL connection URL. TLS is required in production.
- `DJANGO_MEDIA_ROOT`: a writable persistent disk path for product uploads and internship CVs.
- `DJANGO_EMAIL_HOST`, `DJANGO_EMAIL_PORT`, `DJANGO_EMAIL_HOST_USER`, and `DJANGO_EMAIL_HOST_PASSWORD` if SMTP delivery is enabled.
- `DJANGO_DEFAULT_FROM_EMAIL`: the sender address authorized by the SMTP provider.

The platform must terminate HTTPS and send `X-Forwarded-Proto: https` to the app.
Keep HSTS at the default one-hour lifetime until the production domain and all
subdomains are confirmed to support HTTPS. Do not enable HSTS subdomains or preload
unless that has been verified.

Build and release commands:

```sh
python -m pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
```

Run migrations as a one-off release step before the new web process starts. The
SQLite database and local media directory are for development only; production
records and uploads need persistent services/volumes.
