"""
Django management command to load sample data for testing
Usage: python manage.py shell < load_sample_data.py
"""

from library.models import Category, Author, Book, Student
from datetime import date

# Create Categories
categories_data = [
    {
        'name': 'Fiction',
        'description': 'Fictional novels and stories'
    },
    {
        'name': 'Science',
        'description': 'Science and research books'
    },
    {
        'name': 'History',
        'description': 'Historical and biographical works'
    },
    {
        'name': 'Technology',
        'description': 'Technology and computer science'
    },
    {
        'name': 'Self-Help',
        'description': 'Personal development and self-help books'
    },
]

categories = {}
for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(
        name=cat_data['name'],
        defaults={'description': cat_data['description']}
    )
    categories[cat_data['name']] = cat
    if created:
        print(f"Created category: {cat.name}")
    else:
        print(f"Category already exists: {cat.name}")

# Create Authors
authors_data = [
    {'name': 'J.K. Rowling', 'email': 'jk@example.com', 'bio': 'British author, best known for Harry Potter series'},
    {'name': 'George Orwell', 'email': 'george@example.com', 'bio': 'English author and essayist'},
    {'name': 'Stephen Hawking', 'email': 'stephen@example.com', 'bio': 'Theoretical physicist and cosmologist'},
    {'name': 'Bill Gates', 'email': 'bill@example.com', 'bio': 'Co-founder of Microsoft'},
    {'name': 'Carl Sagan', 'email': 'carl@example.com', 'bio': 'American astronomer and author'},
]

authors = {}
for author_data in authors_data:
    author, created = Author.objects.get_or_create(
        name=author_data['name'],
        defaults={'email': author_data['email'], 'bio': author_data['bio']}
    )
    authors[author_data['name']] = author
    if created:
        print(f"Created author: {author.name}")
    else:
        print(f"Author already exists: {author.name}")

# Create Books
books_data = [
    {
        'title': "Harry Potter and the Philosopher's Stone",
        'author': 'J.K. Rowling',
        'isbn': '9780747532699',
        'category': 'Fiction',
        'description': 'The magical journey of a young wizard begins',
        'total_copies': 5,
        'publication_date': date(1997, 6, 26)
    },
    {
        'title': '1984',
        'author': 'George Orwell',
        'isbn': '9780451524935',
        'category': 'Fiction',
        'description': 'A dystopian novel of totalitarianism and surveillance',
        'total_copies': 3,
        'publication_date': date(1949, 6, 8)
    },
    {
        'title': 'A Brief History of Time',
        'author': 'Stephen Hawking',
        'isbn': '9780553380163',
        'category': 'Science',
        'description': 'From the Big Bang to Black Holes',
        'total_copies': 4,
        'publication_date': date(1988, 4, 1)
    },
    {
        'title': 'How to Invent the Future',
        'author': 'Bill Gates',
        'isbn': '9780062691094',
        'category': 'Technology',
        'description': 'Innovation and technology for global challenges',
        'total_copies': 2,
        'publication_date': date(2022, 5, 3)
    },
    {
        'title': 'Cosmos',
        'author': 'Carl Sagan',
        'isbn': '9780765319166',
        'category': 'Science',
        'description': 'A journey through space and time',
        'total_copies': 3,
        'publication_date': date(1980, 9, 28)
    },
]

for book_data in books_data:
    book_dict = book_data.copy()
    author = authors[book_dict.pop('author')]
    category = categories[book_dict.pop('category')]
    
    book, created = Book.objects.get_or_create(
        isbn=book_data['isbn'],
        defaults={
            **book_dict,
            'author': author,
            'category': category,
            'available_copies': book_dict['total_copies']
        }
    )
    if created:
        print(f"Created book: {book.title}")
    else:
        print(f"Book already exists: {book.title}")

# Create Students
students_data = [
    {
        'enrollment_id': 'STU001',
        'first_name': 'Raj',
        'last_name': 'Kumar',
        'email': 'raj.kumar@college.edu',
        'phone': '9876543210',
        'membership_status': 'active'
    },
    {
        'enrollment_id': 'STU002',
        'first_name': 'Priya',
        'last_name': 'Singh',
        'email': 'priya.singh@college.edu',
        'phone': '9876543211',
        'membership_status': 'active'
    },
    {
        'enrollment_id': 'STU003',
        'first_name': 'Ankit',
        'last_name': 'Patel',
        'email': 'ankit.patel@college.edu',
        'phone': '9876543212',
        'membership_status': 'active'
    },
]

for student_data in students_data:
    student, created = Student.objects.get_or_create(
        enrollment_id=student_data['enrollment_id'],
        defaults=student_data
    )
    if created:
        print(f"Created student: {student.get_full_name()}")
    else:
        print(f"Student already exists: {student.get_full_name()}")

print("\nSample data loaded successfully!")
print(f"Total Categories: {Category.objects.count()}")
print(f"Total Authors: {Author.objects.count()}")
print(f"Total Books: {Book.objects.count()}")
print(f"Total Students: {Student.objects.count()}")
