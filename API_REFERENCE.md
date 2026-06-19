# API & URL Reference Guide

## 🌐 Complete URL Reference

All URLs are relative to `http://localhost:8000`

### Public Pages (No Authentication Required)

#### Home & Dashboard
| URL | Method | Purpose | Template |
|-----|--------|---------|----------|
| `/` | GET | Home page with statistics | index.html |

#### Books
| URL | Method | Purpose | Template |
|-----|--------|---------|----------|
| `/books/` | GET | List all books with filters | books_list.html |
| `/books/?category=1` | GET | Filter by category | books_list.html |
| `/books/?author=1` | GET | Filter by author | books_list.html |
| `/books/?search=django` | GET | Search books | books_list.html |
| `/books/1/` | GET | Book details | book_detail.html |
| `/books/1/borrow/` | GET/POST | Borrow book form | borrow_book.html |
| `/books/1/reserve/` | GET/POST | Reserve book form | reserve_book.html |

#### Students
| URL | Method | Purpose | Template |
|-----|--------|---------|----------|
| `/students/` | GET | List all students | students_list.html |
| `/students/?status=active` | GET | Filter by status | students_list.html |
| `/students/?search=raj` | GET | Search students | students_list.html |
| `/students/1/` | GET | Student profile | student_detail.html |

#### Borrowing Management
| URL | Method | Purpose | Template |
|-----|--------|---------|----------|
| `/borrow/1/return/` | GET/POST | Return book form | return_book.html |

#### Categories
| URL | Method | Purpose | Template |
|-----|--------|---------|----------|
| `/categories/` | GET | List all categories | categories.html |
| `/categories/1/books/` | GET | Books in category | category_books.html |

#### Search
| URL | Method | Purpose | Template |
|-----|--------|---------|----------|
| `/search/?q=python` | GET | Global search | search_results.html |

### Admin Panel
| URL | Method | Purpose |
|-----|--------|---------|
| `/admin/` | GET | Admin home |
| `/admin/login/` | GET/POST | Admin login |
| `/admin/library/` | GET | Library app |
| `/admin/library/book/` | GET | Books list |
| `/admin/library/book/add/` | GET/POST | Add book |
| `/admin/library/book/1/change/` | GET/POST | Edit book |
| `/admin/library/book/1/delete/` | GET/POST | Delete book |
| `/admin/library/student/` | GET | Students list |
| `/admin/library/student/add/` | GET/POST | Add student |
| `/admin/library/student/1/change/` | GET/POST | Edit student |
| `/admin/library/category/` | GET | Categories |
| `/admin/library/author/` | GET | Authors |
| `/admin/library/borrowrecord/` | GET | Borrowing records |
| `/admin/library/reservation/` | GET | Reservations |
| `/admin/library/librarian/` | GET | Librarians |

---

## 🔌 Query Parameters

### Books List Filters
```
/books/?category=1&author=2&search=query
```

**Parameters:**
- `category` (int) - Category ID
- `author` (int) - Author ID  
- `search` (str) - Search by title or ISBN

**Example:**
```
/books/?category=1&search=python
```

### Students List Filters
```
/students/?status=active&search=john
```

**Parameters:**
- `status` (str) - Membership status: `active`, `inactive`, `suspended`
- `search` (str) - Search by name or enrollment ID

**Example:**
```
/students/?status=active&search=STU001
```

### Search
```
/search/?q=search+term
```

**Parameters:**
- `q` (str) - Search query (searches title, ISBN, author, description)

**Example:**
```
/search/?q=database
```

---

## 📝 Form Data (POST Requests)

### Borrow Book Form
**URL:** `/books/<book_id>/borrow/`
**Method:** POST
**CSRF:** Required

```html
<form method="post">
    {% csrf_token %}
    <input type="text" name="student_id" required>
    <button type="submit">Confirm Borrow</button>
</form>
```

**POST Data:**
```
student_id=STU001
```

### Return Book Form
**URL:** `/borrow/<record_id>/return/`
**Method:** POST
**CSRF:** Required

```html
<form method="post">
    {% csrf_token %}
    <button type="submit">Confirm Return</button>
</form>
```

### Reserve Book Form
**URL:** `/books/<book_id>/reserve/`
**Method:** POST
**CSRF:** Required

```html
<form method="post">
    {% csrf_token %}
    <input type="text" name="student_id" required>
    <button type="submit">Confirm Reservation</button>
</form>
```

**POST Data:**
```
student_id=STU001
```

---

## 🔍 View Functions & Logic

### books_list() View
```python
# Filter by category: category_id parameter
# Filter by author: author_id parameter  
# Search: search parameter (title or ISBN)
# Context variables:
# - books: QuerySet of books
# - categories: All categories
# - authors: All authors
# - selected_category: Current filter
# - selected_author: Current filter
# - search_query: Search term
```

### book_detail() View
```python
# URL parameter: pk (book id)
# Context variables:
# - book: Book instance
# - borrow_history: Last 10 borrow records
```

### borrow_book() View
```python
# URL parameter: book_pk
# POST data: student_id (enrollment ID)
# Actions:
# - Create BorrowRecord
# - Decrement available_copies
# - Calculate due_date (14 days from now)
# - Redirect to book_detail on success
```

### return_book() View
```python
# URL parameter: record_pk
# POST data: (none, just confirmation)
# Actions:
# - Update BorrowRecord with return_date
# - Calculate fine_amount
# - Increment available_copies
# - Redirect to student_detail
```

### reserve_book() View
```python
# URL parameter: book_pk
# POST data: student_id
# Actions:
# - Create Reservation
# - Set status to 'pending'
```

### students_list() View
```python
# Filter by status: status parameter
# Search: search parameter (name or enrollment_id)
# Context variables:
# - students: QuerySet
# - selected_status: Current filter
# - search_query: Search term
```

### student_detail() View
```python
# URL parameter: pk (student id)
# Context variables:
# - student: Student instance
# - borrow_records: All borrowing records
# - reservations: All reservations
# - active_borrows: Count of borrowed books
# - total_fine: Total outstanding fines
```

### categories() View
```python
# No parameters
# Context variables:
# - categories: All categories
```

### category_books() View
```python
# URL parameter: pk (category id)
# Search: search parameter
# Context variables:
# - category: Category instance
# - books: Books in this category
# - search_query: Search term
```

### search() View
```python
# Search parameter: q
# Searches in:
# - book.title (icontains)
# - book.isbn (icontains)
# - book.author.name (icontains)
# - book.description (icontains)
# Context variables:
# - query: Search term
# - books: Search results
```

---

## 📊 Model Methods

### Book Model
```python
def is_available():
    """Returns True if book has available copies"""
    return self.available_copies > 0
```

### Student Model
```python
def get_full_name():
    """Returns full name of student"""
    return f"{self.first_name} {self.last_name}"
```

### BorrowRecord Model
```python
def is_overdue():
    """Returns True if book is overdue"""
    if self.status == 'returned':
        return False
    return timezone.now().date() > self.due_date

def calculate_fine():
    """Calculate fine amount for overdue books"""
    if self.status == 'returned':
        return 0
    overdue_days = (timezone.now().date() - self.due_date).days
    if overdue_days > 0:
        return overdue_days * 5  # $5 per day
    return 0
```

---

## 🔐 Admin URLs

### Generic Patterns
```
/admin/<app_label>/<model_name>/
/admin/<app_label>/<model_name>/add/
/admin/<app_label>/<model_name>/<id>/change/
/admin/<app_label>/<model_name>/<id>/delete/
```

### Library App Models
```
/admin/library/category/
/admin/library/author/
/admin/library/book/
/admin/library/student/
/admin/library/borrowrecord/
/admin/library/reservation/
/admin/library/librarian/
```

---

## 📱 Response Templates

All responses are HTML rendered through Django templates using Bootstrap 5.3 framework.

### Common Response Elements

#### Success Message
```html
<div class="alert alert-success alert-dismissible fade show">
    Message text
    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
</div>
```

#### Error Message
```html
<div class="alert alert-danger alert-dismissible fade show">
    Error message
    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
</div>
```

#### Card Component
```html
<div class="card h-100 shadow-sm">
    <img src="..." class="card-img-top" alt="...">
    <div class="card-body">
        <h5 class="card-title">Title</h5>
        <p class="card-text">Description</p>
    </div>
</div>
```

#### Table Component
```html
<table class="table table-striped table-hover">
    <thead class="table-dark">
        <tr>
            <th>Column 1</th>
            <th>Column 2</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Data 1</td>
            <td>Data 2</td>
        </tr>
    </tbody>
</table>
```

---

## 🎨 CSS Classes

### Layout
- `.container` - Main container
- `.row` - Bootstrap row
- `.col-md-*` - Column classes
- `.mb-*` - Margin bottom utilities
- `.mt-*` - Margin top utilities

### Typography
- `.display-4` - Large heading
- `.lead` - Lead text
- `.text-muted` - Muted text
- `.text-center` - Center align text

### Components
- `.card` - Card component
- `.badge` - Badge/tag
- `.alert` - Alert message
- `.btn` - Button

### Colors
- `.bg-primary` - Primary color
- `.bg-success` - Success color
- `.bg-danger` - Danger color
- `.bg-warning` - Warning color
- `.bg-info` - Info color
- `.text-white` - White text

---

## 🚀 Example API Usage

### Get All Books
```
GET /books/
```

### Search for a Book
```
GET /books/?search=python
```

### Filter Books by Category
```
GET /books/?category=1
```

### View Book Details
```
GET /books/5/
```

### Borrow a Book
```
POST /books/5/borrow/
Body: student_id=STU001
```

### Return a Book
```
POST /borrow/3/return/
```

### View Student Profile
```
GET /students/2/
```

### Search Books Globally
```
GET /search/?q=javascript
```

---

## 📚 Database Queries (Django ORM)

### Get all books
```python
Book.objects.all()
```

### Get available books
```python
Book.objects.filter(available_copies__gt=0)
```

### Get all active students
```python
Student.objects.filter(membership_status='active')
```

### Get overdue books
```python
BorrowRecord.objects.filter(status='borrowed', due_date__lt=timezone.now().date())
```

### Get student's borrowing history
```python
BorrowRecord.objects.filter(student_id=1)
```

### Get books in a category
```python
Book.objects.filter(category_id=1)
```

---

## 🔄 Status Transitions

### BorrowRecord Status Flow
```
borrowed → returned (normal return)
borrowed → overdue (if past due_date)
borrowed → cancelled (if reservation cancelled)
```

### Reservation Status Flow
```
pending → ready (when book becomes available)
pending → cancelled (if cancelled)
ready → pending (if not picked up)
```

### Student Membership Status
```
active → inactive → active (if reactivated)
active → suspended → active (if unsuspended)
```

---

## 📝 Notes

- All dates use UTC timezone
- Currency amounts are in USD (customizable)
- Default fine is $5 per day (customizable)
- Default borrowing period is 14 days (customizable)
- All user data is case-sensitive for IDs and emails
- Images are stored in `media/` folder
- Static files are in `static/` folder

---

For more information, see [README.md](README.md) and [QUICKSTART.md](QUICKSTART.md)
