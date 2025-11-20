import os
import django
from django.contrib.auth import get_user_model
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'green_guard_project.settings')
django.setup()

# 1. Apply migrations
print("Applying migrations...")
call_command('makemigrations')
call_command('migrate')

# 2. Create media folder
media_path = os.path.join(os.getcwd(), 'media')
if not os.path.exists(media_path):
    print("Creating media folder...")
    os.makedirs(media_path)

# 3. Create superuser if not exists
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    print("Creating superuser...")
    User.objects.create_superuser(username='greenguard', email='lavidorenshugaba@gmail.com', password='admin123')
else:
    print("Superuser already exists.")
    
print("Setup complete! ✅")
print("You can now run the server: python manage.py runserver")
