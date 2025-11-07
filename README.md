FuelProject - Ready Django skeleton (Email+Password auth)

Quick start:
1) Create and activate virtualenv:
   python -m venv venv
   source venv/bin/activate   (Linux/mac) OR venv\Scripts\activate (Windows)
2) Install:
   pip install -r requirements.txt
3) Make migrations and migrate:
   python manage.py makemigrations
   python manage.py migrate
4) Create superuser (optional):
   python manage.py createsuperuser
5) Run server:
   python manage.py runserver
Open http://127.0.0.1:8000/

Notes:
- OTP send is available as console placeholder but signup/login uses email/username+password.
- For production: set SECRET_KEY and DEBUG=False in fuelfinder/settings.py
