# Green Guard Backend

This repository contains the backend for the **Green Guard** project, a platform designed to monitor and protect crops and plants by detecting diseases early, helping farmers prevent loss and improve productivity.

## Features

- Django-based backend API
- User authentication and authorization
- Plant and crop monitoring endpoints
- Integration ready for AI-based disease detection
- Database migrations and admin interface

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/lavidorenshugaba/green-guard-backend.git
   cd green-guard-backend
2. Create and activate a virtual environment
   python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

3. Install dependencies
   pip install -r requirements.txt

4. Run database migrations
   python manage.py migrate

5. Create a superuser (optional, for admin access)
   python manage.py createsuperuser

6. Run the development server
   python manage.py runserver


Usage

Access the API at: http://127.0.0.1:8000/

Access Django admin at: http://127.0.0.1:8000/admin/

Contributing

Fork the repository

Create a new branch for your feature or bug fix

Submit a pull request
