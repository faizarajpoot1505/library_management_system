from django.contrib import admin
from .models import Book, IssueRecord

# Register your models here.
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'available_copies')


@admin.register(IssueRecord)
class IssueRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'issue_date', 'return_date', 'fine')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('user', 'book')
    
