from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta
from .models import Book, Category, Author, Student, BorrowRecord, Reservation


def index(request):
    """Home page showing library statistics and featured books"""
    total_books = Book.objects.count()
    available_books = Book.objects.filter(available_copies__gt=0).count()
    total_students = Student.objects.filter(membership_status='active').count()
    active_borrowings = BorrowRecord.objects.filter(status='borrowed').count()
    
    featured_books = Book.objects.filter(available_copies__gt=0)[:6]
    categories = Category.objects.all()
    
    context = {
        'total_books': total_books,
        'available_books': available_books,
        'total_students': total_students,
        'active_borrowings': active_borrowings,
        'featured_books': featured_books,
        'categories': categories,
    }
    return render(request, 'library/index.html', context)


def books_list(request):
    """Display all books with filtering options"""
    books = Book.objects.all()
    categories = Category.objects.all()
    authors = Author.objects.all()
    
    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        books = books.filter(category_id=category_id)
    
    # Filter by author
    author_id = request.GET.get('author')
    if author_id:
        books = books.filter(author_id=author_id)
    
    # Search by title or ISBN
    search_query = request.GET.get('search')
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) | 
            Q(isbn__icontains=search_query)
        )
    
    context = {
        'books': books,
        'categories': categories,
        'authors': authors,
        'selected_category': category_id,
        'selected_author': author_id,
        'search_query': search_query,
    }
    return render(request, 'library/books_list.html', context)


def book_detail(request, pk):
    """Display detailed view of a single book"""
    book = get_object_or_404(Book, pk=pk)
    borrow_history = BorrowRecord.objects.filter(book=book).order_by('-borrow_date')[:10]
    
    context = {
        'book': book,
        'borrow_history': borrow_history,
    }
    return render(request, 'library/book_detail.html', context)


def students_list(request):
    """Display all students"""
    students = Student.objects.all().order_by('enrollment_id')
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        students = students.filter(membership_status=status)
    
    # Search by name or enrollment ID
    search_query = request.GET.get('search')
    if search_query:
        students = students.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(enrollment_id__icontains=search_query)
        )
    
    context = {
        'students': students,
        'selected_status': status,
        'search_query': search_query,
    }
    return render(request, 'library/students_list.html', context)


def student_detail(request, pk):
    """Display student profile and borrowing history"""
    student = get_object_or_404(Student, pk=pk)
    borrow_records = BorrowRecord.objects.filter(student=student).order_by('-borrow_date')
    reservations = Reservation.objects.filter(student=student).order_by('-reservation_date')
    
    # Calculate stats
    active_borrows = borrow_records.filter(status='borrowed').count()
    total_fine = sum([record.calculate_fine() for record in borrow_records])
    
    context = {
        'student': student,
        'borrow_records': borrow_records,
        'reservations': reservations,
        'active_borrows': active_borrows,
        'total_fine': total_fine,
    }
    return render(request, 'library/student_detail.html', context)


def borrow_book(request, book_pk):
    """Borrow a book"""
    book = get_object_or_404(Book, pk=book_pk)
    
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        try:
            student = Student.objects.get(enrollment_id=student_id, membership_status='active')
            
            if book.available_copies > 0:
                # Create borrow record
                due_date = timezone.now().date() + timedelta(days=14)
                borrow_record = BorrowRecord.objects.create(
                    student=student,
                    book=book,
                    due_date=due_date,
                    status='borrowed'
                )
                
                # Update available copies
                book.available_copies -= 1
                book.save()
                
                messages.success(request, f'Book "{book.title}" borrowed successfully! Due date: {due_date}')
                return redirect('book_detail', pk=book.pk)
            else:
                messages.error(request, 'No copies available for this book.')
        except Student.DoesNotExist:
            messages.error(request, 'Student not found or membership is inactive.')
    
    context = {'book': book}
    return render(request, 'library/borrow_book.html', context)


def return_book(request, record_pk):
    """Return a borrowed book"""
    borrow_record = get_object_or_404(BorrowRecord, pk=record_pk, status='borrowed')
    
    if request.method == 'POST':
        # Update borrow record
        borrow_record.return_date = timezone.now().date()
        borrow_record.status = 'returned'
        borrow_record.fine_amount = borrow_record.calculate_fine()
        borrow_record.save()
        
        # Update available copies
        book = borrow_record.book
        book.available_copies += 1
        book.save()
        
        messages.success(request, f'Book "{book.title}" returned successfully!')
        return redirect('student_detail', pk=borrow_record.student.pk)
    
    context = {'borrow_record': borrow_record}
    return render(request, 'library/return_book.html', context)


def reserve_book(request, book_pk):
    """Reserve a book"""
    book = get_object_or_404(Book, pk=book_pk)
    
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        try:
            student = Student.objects.get(enrollment_id=student_id, membership_status='active')
            
            # Check if already reserved
            if Reservation.objects.filter(student=student, book=book, status='pending').exists():
                messages.warning(request, 'You have already reserved this book.')
            else:
                Reservation.objects.create(
                    student=student,
                    book=book,
                    status='pending'
                )
                messages.success(request, f'Book "{book.title}" reserved successfully!')
                return redirect('book_detail', pk=book.pk)
        except Student.DoesNotExist:
            messages.error(request, 'Student not found or membership is inactive.')
    
    context = {'book': book}
    return render(request, 'library/reserve_book.html', context)


def categories(request):
    """Display all categories"""
    all_categories = Category.objects.all()
    context = {'categories': all_categories}
    return render(request, 'library/categories.html', context)


def category_books(request, pk):
    """Display books in a specific category"""
    category = get_object_or_404(Category, pk=pk)
    books = Book.objects.filter(category=category)
    
    search_query = request.GET.get('search')
    if search_query:
        books = books.filter(Q(title__icontains=search_query) | Q(isbn__icontains=search_query))
    
    context = {
        'category': category,
        'books': books,
        'search_query': search_query,
    }
    return render(request, 'library/category_books.html', context)


def search(request):
    """Global search functionality"""
    query = request.GET.get('q', '')
    books = Book.objects.filter(
        Q(title__icontains=query) |
        Q(isbn__icontains=query) |
        Q(author__name__icontains=query) |
        Q(description__icontains=query)
    ) if query else []
    
    context = {
        'query': query,
        'books': books,
    }
    return render(request, 'library/search_results.html', context)
