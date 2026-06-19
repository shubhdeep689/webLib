from django.contrib import admin
from .models import Category, Author, Book, Student, BorrowRecord, Reservation, Librarian

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email')

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'isbn', 'available_copies', 'total_copies')
    list_filter = ('category', 'author', 'created_at')
    search_fields = ('title', 'isbn')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('enrollment_id', 'get_full_name', 'email', 'membership_status')
    list_filter = ('membership_status', 'membership_date')
    search_fields = ('enrollment_id', 'first_name', 'last_name', 'email')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('student', 'book', 'borrow_date', 'due_date', 'status', 'fine_amount')
    list_filter = ('status', 'borrow_date', 'due_date')
    search_fields = ('student__first_name', 'book__title')
    readonly_fields = ('borrow_date',)

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('student', 'book', 'reservation_date', 'status')
    list_filter = ('status', 'reservation_date')
    search_fields = ('student__first_name', 'book__title')

@admin.register(Librarian)
class LibrarianAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'employee_id', 'department', 'is_active')
    list_filter = ('is_active', 'department', 'hire_date')
    search_fields = ('name', 'email', 'employee_id')
