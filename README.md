 Job Application Tracker

A Django web app that helps job seekers keep track of their applications, so closing dates, documents and follow-ups don’t get missed.

 Features

- Sign up and log in, with each user seeing only their own applications
- Add and edit applications (company, role, how to apply, closing date, notes)
- Track status: Planned, Applied, Interview, Offer, Rejected or No response
- Document checklist for each application
- Highlights deadlines that are close or overdue
- Sets a follow-up date 14 days after you mark an application as Applied
- Downloads planned deadlines as a calendar (.ics) file with reminders
- Shows tips for avoiding job scams

 Built with

- Python and Django
- SQLite for local development, PostgreSQL when `DATABASE_URL` is set
- HTML templates

 Getting started

You need Python 3.12 or newer.

bash
git clone https://github.com/Anele200/job-tracker.git
cd job-tracker
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


Then open http://127.0.0.1:8000 and create an account.

 Environment variables (for deployment)

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | A private secret key |
| `DJANGO_DEBUG` | Set to `0` in production |
| `DATABASE_URL` | PostgreSQL connection string |

 Future improvements

- Automated tests
- Email reminders for deadlines
- Search and filter applications

 Author

Anele Mhlanga: [LinkedIn](https://www.linkedin.com/in/anelemhlanga-a9a56929a)
