# College Library Management System

A comprehensive web application for managing college library resources, built with Django (Backend), HTML/CSS/JavaScript with Bootstrap (Frontend), and MySQL (Database).

## Features

### Library Management
- 📚 **Book Management**: Add, edit, and manage books with detailed information (ISBN, category, author, etc.)
- 👥 **Student Management**: Manage student profiles and membership status
- 📝 **Book Borrowing**: Track book borrowing with automatic due dates and fine calculation
- 📌 **Book Reservation**: Allow students to reserve books
- 📊 **Dashboard**: Real-time statistics showing total books, available books, active students, etc.
- 🔍 **Search & Filter**: Advanced search and filtering capabilities
- 🎨 **Responsive Design**: Mobile-friendly Bootstrap interface

### Key Functionalities
- Auto-calculate late fees (₹5 per day by default)
- Track borrowing history
- Manage book categories and authors
- Student profile management with pictures
- Book cover image support
- Status tracking (borrowed, returned, overdue)
- Reservation queue management

## Prerequisites

- Python 3.7+
- MySQL 5.7+ or MySQL 8.0+
- pip (Python package manager)
- Git

## Installation & Setup

### 1. **Install MySQL Database**

#### On Windows:
Download and install MySQL from https://dev.mysql.com/downloads/mysql/

During installation:
- Choose "Developer Default" setup type
- Configure MySQL Server (Port: 3306)
- Set MySQL Root password: `root` (or your preferred password)

#### On macOS (using Homebrew):
```bash
brew install mysql
brew services start mysql
mysql -u root -p
```

#### On Linux (Ubuntu/Debian):
```bash
sudo apt-get install mysql-server
sudo mysql_secure_installation
```

### 2. **Create Database**

Open MySQL command line and run:

```sql
CREATE DATABASE college_library;
USE college_library;
```

Or use MySQL Workbench to create the database.

### 3. **Clone and Setup Project**

```bash
cd c:\webcom\backend
```

### 4. **Install Python Dependencies**

```bash
pip install -r requirements.txt
```

### 5. **Configure Environment Variables**

Create a `.env` file in the project root (copy from `.env.example`):

```bash
# .env file
DEBUG=True
DB_NAME=college_library
DB_USER=root
DB_PASSWORD=root  # Change if you set a different password
DB_HOST=localhost
DB_PORT=3306
```

### 6. **Run Migrations**

Create the database tables:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. **Create Superuser (Admin Account)**

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account:
- Username: admin
- Email: admin@college.edu
- Password: (set a secure password)

### 8. **Collect Static Files**

```bash
python manage.py collectstatic --noinput
```

### 9. **Run Development Server**

```bash
python manage.py runserver
```

The application will be available at: `http://localhost:8000`

## Accessing the Application

### Main Website
- **URL**: http://localhost:8000
- Browse books, students, categories
- Search functionality
- View book details

### Admin Panel
- **URL**: http://localhost:8000/admin
- **Login**: Use the superuser credentials created earlier
- Add/edit books, students, categories
- Manage borrowing records
- View all system data

## Project Structure

```
college_library/
│
├── library_management/          # Main project settings
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
│
├── library/                     # Main app
│   ├── models.py               # Database models
│   ├── views.py                # View functions
│   ├── urls.py                 # App URL patterns
│   ├── admin.py                # Admin configuration
│   └── migrations/             # Database migrations
│
├── templates/                   # HTML templates
│   └── library/
│       ├── base.html           # Base template
│       ├── index.html          # Home page
│       ├── books_list.html     # Books listing
│       ├── book_detail.html    # Book details
│       ├── students_list.html  # Students listing
│       ├── student_detail.html # Student profile
│       ├── borrow_book.html    # Borrow form
│       ├── return_book.html    # Return form
│       ├── reserve_book.html   # Reserve form
│       ├── categories.html     # Categories page
│       └── search_results.html # Search results
│
├── static/                      # Static files
│   ├── css/
│   │   └── style.css           # Custom CSS
│   └── js/
│       └── main.js             # Main JavaScript
│
├── media/                       # Uploaded files
│   ├── book_covers/            # Book cover images
│   └── student_profiles/       # Student profile pictures
│
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
└── db.sqlite3                   # SQLite database (not used with MySQL)
```

## Database Models

### Book Model
- Title, Author, ISBN, Category
- Description, publication date
- Total copies and available copies
- Book cover image

### Student Model
- Enrollment ID, Name, Email
- Phone, Date of Birth, Address
- Profile picture, membership status
- Membership date

### Author Model
- Name, Email, Bio

### Category Model
- Name, Description

### BorrowRecord Model
- Student, Book references
- Borrow date, Due date, Return date
- Status (borrowed, returned, overdue)
- Fine amount calculation

### Reservation Model
- Student, Book references
- Reservation date, Status
- Pending, Ready for Pickup, Cancelled

## API Endpoints & Views

### Public Views
- `/` - Home/Dashboard
- `/books/` - All books with filters
- `/books/<id>/` - Book details
- `/books/<id>/borrow/` - Borrow book form
- `/books/<id>/reserve/` - Reserve book form
- `/students/` - All students
- `/students/<id>/` - Student profile
- `/categories/` - All categories
- `/categories/<id>/books/` - Books in category
- `/search/` - Search functionality

### Administrative Views
- `/admin/` - Django admin panel

## Usage Examples

### Adding a New Book

1. Go to Admin panel (`/admin/`)
2. Click on "Books"
3. Click "Add Book"
4. Fill in the details:
   - Title, Author, ISBN
   - Category, Description
   - Total copies, Publication date
   - Upload book cover image
5. Save

### Borrowing a Book

1. Go to Books page
2. Click on a book
3. Click "Borrow This Book"
4. Enter your enrollment ID
5. Confirm

### Managing Student Profile

1. Go to Students page
2. Click on a student
3. View borrowing history
4. View outstanding fines
5. Process returns if needed

## Customization

### Changing Fine Amount
Edit `library/models.py` in `BorrowRecord.calculate_fine()`:
```python
def calculate_fine(self):
    if self.status == 'returned':
        return 0
    overdue_days = (timezone.now().date() - self.due_date).days
    if overdue_days > 0:
        return overdue_days * 5  # Change 5 to your desired amount per day
    return 0
```

### Changing Borrowing Period
Edit `library/views.py` in `borrow_book()`:
```python
due_date = timezone.now().date() + timedelta(days=14)  # Change 14 to desired days
```

### Customizing Styling
Edit `static/css/style.css` to modify colors and layout

## Troubleshooting

### MySQL Connection Error
```
Error: "Access denied for user 'root'@'localhost'"
```
**Solution**: 
1. Check MySQL is running
2. Verify username and password in .env file
3. Ensure database exists: `CREATE DATABASE college_library;`

### Port Already in Use
```
Error: "Address already in use"
```
**Solution**: 
```bash
python manage.py runserver 8001  # Use different port
```

### Static Files Not Loading
```bash
python manage.py collectstatic --noinput
```

### Database Migration Errors
```bash
python manage.py makemigrations
python manage.py migrate
```

## Default Admin Credentials

After `python manage.py createsuperuser`, you create custom credentials. Default would be:
- Admin URL: http://localhost:8000/admin
- Username: admin
- Password: (as set during creation)

## Performance Tips

1. **Use Database Indexing**: Add indexes to frequently searched fields
2. **Implement Pagination**: Limit results per page
3. **Cache Results**: Use Django's caching framework
4. **Optimize Images**: Compress book covers before upload

## Security Considerations

1. **Change Secret Key**: In production, use a strong, unique secret key
2. **Set DEBUG=False**: Never use DEBUG=True in production
3. **Use HTTPS**: Enable SSL/TLS in production
4. **Database Credentials**: Store securely, don't commit .env file
5. **User Validation**: Implement proper authentication

## Deployment

For production deployment:

1. Install production server (Gunicorn, uWSGI)
2. Use Nginx as reverse proxy
3. Enable HTTPS with SSL certificates
4. Use environment variables for sensitive data
5. Set up proper logging and monitoring
6. Use PostgreSQL for better scalability

```bash
# Install production dependencies
pip install gunicorn whitenoise

# Run with Gunicorn
gunicorn library_management.wsgi:application --bind 0.0.0.0:8000
```

## Future Enhancements

- [ ] Email notifications for overdue books
- [ ] SMS notifications for reservations
- [ ] Mobile app (React Native/Flutter)
- [ ] Advanced analytics dashboard
- [ ] Barcode scanning system
- [ ] Integration with college management system
- [ ] Online payment system for fines
- [ ] Book recommendation system
- [ ] Multi-branch support
- [ ] Inventory management system

## Support & Contribution

For issues, suggestions, or contributions, please create an issue or pull request.

## License

This project is open-source and available under the MIT License.

## Contact

For questions or support: library@college.edu

---

**Created**: 2024
**Last Updated**: 2024
**Version**: 1.0.0
