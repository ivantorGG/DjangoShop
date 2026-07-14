# Django shop with LMS, raccoons, cats and memes

[![Coverage][pipeline-shield]][pipeline-url]

You can learn with this project, run it or upgrade. Below you can find useful sections about it.
Now it has: projects, tags, categories. Project has many tags and one category. It has many images and one main image as well. You can even add feedback. But I don't promise sbd will read it. When admins change feedback status, StatusLog instance creates.
In the header you can see language change menu. Supported: Russian and English.

Available paths:

* [/](http://127.0.0.1:8000/) - main page
* [/about/](http://127.0.0.1:8000/about/) - about project
* [/admin/](http://127.0.0.1:8000/admin/) - admin panel
* [/catalog/](http://127.0.0.1:8000/catalog/) - catalog of items
* [/echo/](http://127.0.0.1:8000/echo/) - echo, GET only
* [/echo/submit](http://127.0.0.1:8000/echo/submit/) - echo_submit, POST only
* [/feedback/](http://127.0.0.1:8000/feedback/) - feedback
* [/auth/user_list](http://127.0.0.1:8000/auth/user_list) - see all users
* [/auth/user_detail/pk](http://127.0.0.1:8000/auth/user_detail/pk) - see detail info about pk user

Authorisation:

* [/auth/login](http://127.0.0.1:8000/auth/login) - login
* [/auth/logout](http://127.0.0.1:8000/auth/logout) - logout
* [/auth/signup](http://127.0.0.1:8000/auth/signup) - signup with email
* [/auth/activate/USERNAME](http://127.0.0.1:8000/auth/signup) - activate USERNAME
* [/auth/password_change](http://127.0.0.1:8000/auth/password_change) - change password
* [/auth/password_reset](http://127.0.0.1:8000/auth/password_reset) - reset password (if forgot)
* [/auth/profile](http://127.0.0.1:8000/auth/profile) - see and change profile

## Every time you run commands with manage.py, you need to be in the directory with manage.py - `cd lyceum`

## Guide shown for Linux

* [Setup](#setup)

* [Data Base](#data-base)

* [How to apply migrations](#how-to-apply-migrations)

* [How to load fixture](#how-to-load-fixture)

* [How to create superuser](#how-to-create-superuser)

* [How to collect static files](#how-to-collect-static-files)

* [How to run project](#how-to-run-project)

* [ER diagram](#er-diagram)

***

## Setup

### Install python and pip

```bash
sudo apt install python3 python3-pip gettext git
```

### Clone repository

```bash
# SSH 
git clone git@gitlab.crja72.ru:django/2025/autumn/course/students/206126-Ivan2009e-course-1474.git

# HTTPS 
git clone https://gitlab.crja72.ru/django/2025/autumn/course/students/206126-Ivan2009e-course-1474.git

cd 206126-Ivan2009e-course-1474
```

### Configure venv

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install requirements

```bash
# Production:
pip3 install -r requirements/prod.txt

# Development:
pip3 install -r requirements/dev.txt

# Tests:
pip3 install -r requirements/test.txt
```

### Change variables in .env - copy from template

```bash
cp template.env .env
```

***

## Data Base

You can see db with example data in `db_example.sqlite3`

```bash
# Use data in real db
mv db_example.sqlite3 db.sqlite3
```

***

## How to apply migrations

```bash
python3 manage.py migrate
```

***

## How to create superuser

You can go to admin panel on `admin/`

```bash
cd lyceum
python3 manage.py createsuperuser
```

***

## How to load fixture

```bash
python3 manage.py loaddata fixtures/data.json --ignorenonexistent
```

***

## How to collect static files

```bash
python3 manage.py collectstatic --noinput
```

***

## How to run project

```bash
# Compile localisation
django-admin compilemessages
python3 manage.py runserver
```

* [http://127.0.0.1:8000/](http://127.0.0.1:8000/) - main site page
* [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) - admin panel

***

## ER diagram

Current ER diagram state:

![ER diagram](ER.jpg)

<!-- Markdown links -->
[pipeline-url]: https://gitlab.crja72.ru/django/2025/autumn/course/students/206126-Ivan2009e-course-1474/-/commits/main/
[pipeline-shield]: https://gitlab.crja72.ru/django/2025/autumn/course/students/206126-Ivan2009e-course-1474/badges/main/pipeline.svg?key_text=lint%20%26%20tests&key_width=80
