# Quick Start Guide - College Library Management System

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Python 3.7+
- MySQL Server running
- Git

### Step 1: Database Setup
```bash
# Open MySQL command line
mysql -u root -p

# Create database
CREATE DATABASE college_library;
CREATE USER 'library_user'@'localhost' IDENTIFIED BY 'library_password';
GRANT ALL PRIVILEGES ON college_library.* TO 'library_user'@'localhost';
FLUSH PRIVILEGES;
exit
```

### Step 2: Project Setup (Windows)
```bash
cd c:\webcom\backend
setup.bat
```

### Step 3: Project Setup (Linux/Mac)
```bash
cd /path/to/backend
chmod +x setup.sh
./setup.sh
```

### Step 4: Manual Setup (if scripts don't work)
```bash
# Install dependencies
pip install -r requirements.txt

# Create migrations
python manage.py makemigrations

# Run migrations
python manage.py migrate

# Create admin account
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Load sample data (optional)
python manage.py shell < load_sample_data.py

# Run server
python manage.py runserver
```

## 📱 Access the Application

### Main Website
- **URL**: http://localhost:8000
- Browse and search books
- View student profiles
- Manage borrowings

### Admin Panel
- **URL**: http://localhost:8000/admin
- **Username**: (your created admin username)
- **Password**: (your created password)

## 📚 Main Features

### For Librarians
1. **Dashboard** - View statistics and summary
2. **Books Management** - Add, edit, delete books
3. **Student Management** - Manage student profiles
4. **Borrowing Records** - Track all borrowing transactions
5. **Fine Management** - Monitor overdue books and fines

### For Students
1. **Browse Books** - View all available books
2. **Search** - Find books by title, ISBN, or author
3. **Book Details** - View complete book information
4. **Borrow Books** - Borrow available books
5. **Reserve Books** - Reserve unavailable books
6. **View History** - Check borrowing history and fines

## 🔧 Configuration

### Change Fine Amount
Edit `library/models.py`:
```python
# In BorrowRecord.calculate_fine() method
return overdue_days * 5  # Change 5 to desired amount
```

### Change Borrowing Period
Edit `library/views.py`:
```python
# In borrow_book() function
due_date = timezone.now().date() + timedelta(days=14)  # Change 14
```

### Change Database Credentials
Edit `library_management/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_library',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

## 🐛 Troubleshooting

### Issue: "Access denied for user 'root'@'localhost'"
**Solution**:
1. Verify MySQL is running
2. Check username and password in settings.py
3. Create the database: `CREATE DATABASE college_library;`

### Issue: "Port 8000 already in use"
**Solution**:
```bash
python manage.py runserver 8001  # Use different port
```

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**:
```bash
pip install -r requirements.txt
```

### Issue: "Table doesn't exist"
**Solution**:
```bash
python manage.py migrate
```

## 📦 Project Structure

```
backend/
├── library_management/      # Main project
├── library/                 # Main app
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # URL patterns
│   └── admin.py            # Admin panel config
├── templates/              # HTML templates
├── static/                 # CSS, JS files
├── manage.py               # Django management
├── requirements.txt        # Dependencies
└── README.md              # Full documentation
```

## 📖 Key Files to Modify

1. **Settings** → `library_management/settings.py`
2. **Database Models** → `library/models.py`
3. **Views/Logic** → `library/views.py`
4. **Frontend Styling** → `static/css/style.css`
5. **HTML Templates** → `templates/library/`

## 🎨 Customization Examples

### Change App Title
In `templates/library/base.html`:
```html
<a class="navbar-brand" href="...">Your Library Name</a>
```

### Change Colors
In `static/css/style.css`:
```css
:root {
    --primary-color: #your-color;
}
```

### Add Custom Fields
1. Edit `library/models.py`
2. Add new field to model
3. Run: `python manage.py makemigrations`
4. Run: `python manage.py migrate`

## 📞 Support

For help or issues:
1. Check README.md for detailed documentation
2. Review error messages carefully
3. Check Django logs for debugging
4. Visit Django documentation: https://docs.djangoproject.com/

## 🔒 Security Notes

- **Never commit .env file** to git
- **Change SECRET_KEY** for production
- **Set DEBUG=False** for production
- **Use HTTPS** for production
- **Never hardcode passwords** in code

## 📊 Sample Data

The system comes with sample data loaded by `load_sample_data.py`:
- 5 Book Categories
- 5 Authors
- 5 Sample Books
- 3 Sample Students

To load sample data:
```bash
python manage.py shell < load_sample_data.py
```

## 🚀 Next Steps

1. ✅ Setup complete
2. 📚 Add more books
3. 👥 Add more students
4. 🎨 Customize styling
5. 📱 Deploy to server

## 📝 Notes

- Default admin URL: http://localhost:8000/admin
- Default front page: http://localhost:8000/
- All dates use timezone: UTC
- Currency is in USD (adjust in code if needed)
- Images uploaded to: `media/` folder

---

Enjoy using College Library Management System!
