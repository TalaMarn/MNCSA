# MNCSA

Mon National College Students Association website built with Django.

## Features

- Public homepage, about, activities, announcements, gallery, and contact pages
- Django admin for updating members, activities, announcements, and gallery items
- Existing site branding, palette, and logo carried over from the static template

## Run Locally

1. `python manage.py migrate`
2. `python manage.py createsuperuser`
3. `python manage.py runserver`

Open:

- Website: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Content You Can Manage

- `Members`: committee names, roles, bios, photos, ordering
- `Activities`: new events and activity details
- `Announcements`: public notices and updates
- `Gallery items`: uploaded photos for the gallery page

## Deploy To Render

Recommended setup:

1. Push this repository to GitHub.
2. In Render, create a PostgreSQL database.
3. Create a new Web Service connected to this repo.
4. Use:
   - Build Command: `./build.sh`
   - Start Command: `gunicorn config.wsgi:application`
5. Add environment variables:
   - `PYTHON_VERSION=3.12.13`
   - `SECRET_KEY`
   - `DATABASE_URL` from your Render Postgres database
   - `DEBUG=False`

Important:

- This project now expects production data to live in Postgres on Render.
- If you want uploaded member photos and gallery images to persist on Render, attach a persistent disk and set `MEDIA_ROOT` to that mounted path, or use an external file storage service later.
