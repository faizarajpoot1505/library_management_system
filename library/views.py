from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import IssueForm
from .models import Book, IssueRecord
from django.utils import timezone

# Create your views here.
def home(request):
    return render(request, 'home.html')


@login_required
def issue_book(request):
    if request.method == 'POST':
        form = IssueForm(request.POST)
        if form.is_valid():
            book = form.cleaned_data['book']

            if book.available_copies > 0:
                record = form.save(commit=False)
                record.user = request.user
                record.save()

                book.available_copies -= 1
                book.save()
                return redirect('issue_success')
    else:
        form = IssueForm()
    return render(request, 'issue_book.html', {'form': form})


def issue_success(request):
    return render(request, 'issue_success.html')

@login_required
def return_book(request, record_id):
    record = get_object_or_404(IssueRecord, id=record_id, user=request.user)

    if record.return_date is None:
        record.return_date = timezone.now()
        record.save()

        book = record.book
        book.available_copies += 1
        book.save()

    return redirect('my_books')

@login_required
def my_books(request):
    records = IssueRecord.objects.select_related('book', 'user').filter(
        user=request.user,
        return_date__isnull=True
    )

    return render(request, 'my_books.html', {'records': records})
