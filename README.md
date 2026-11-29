# RetroBid

RetroBid is an online auction website for second-hand products, built with Django. Sellers list products for auction, customers place bids, and sellers can send products to a refurbishment service for repair before selling them. An admin approves users and products.

## Features

**Admin**
- Approve or remove customers, sellers and refurbishment services
- Approve or remove products before they go up for auction
- Read feedback from customers and sellers

**Seller**
- Register and manage a profile (needs admin approval)
- Add products for auction and view the bids on them
- Declare the winning bid
- See bid history
- Chat with customers
- Send products for repair, view the bill and pay for the repair

**Customer**
- Register and manage a profile (needs admin approval)
- Browse approved products and place bids
- See their own bids and pay for won auctions
- Chat with sellers
- Send feedback

**Refurbishment service**
- Register and manage a profile (needs admin approval)
- View repair requests from sellers
- Send a bill and see payment history

## Tech stack

- Python 3.9 or newer
- Django 4.2
- SQLite
- HTML templates with Bootstrap, jQuery and other static assets

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Sahanain24/bidout.git
cd bidout
```

### 2. Create and activate a virtual environment

Windows:
```powershell
python -m venv venv
.\venv\Scripts\activate
```

macOS or Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the database

```bash
python manage.py migrate
```

### 5. Create an admin account

```bash
python manage.py createsuperuser
```

The login page sends users to their dashboard based on `user_type`, so the admin account needs `user_type` set to `admin`. Replace `your-admin-username` with the username you just created:

```bash
python manage.py shell -c "from myapp.models import Login; Login.objects.filter(username='your-admin-username').update(user_type='admin')"
```

### 6. Run the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Using the app

1. Sign up as a customer, a seller or a refurbishment service.
2. Log in as the admin and approve the new account.
3. Log in with the approved account to use its dashboard.

Sellers' products also need admin approval before customers can bid on them.

## Configuration

`SECRET_KEY` is read from the `DJANGO_SECRET_KEY` environment variable. If that isn't set, a placeholder key is used, which is fine for local development but not for a live site.

`DEBUG` is set to `True` in `retrobid/settings.py`. Set it to `False` and fill in `ALLOWED_HOSTS` before deploying.

## Project structure

```
retrobid/          Django project settings and URL routes
myapp/             Models, views and migrations
templates/         HTML pages, one folder per user role
static/assets/     CSS, JavaScript, fonts and images
static/media/      Uploaded images (not stored in Git)
manage.py          Django command-line entry point
requirements.txt   Python dependencies
```

