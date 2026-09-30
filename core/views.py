from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from core.models import Author, Book, Review
from django.http import Http404

# Create your views here.

def homepage(request):

    all_books = Book.objects.all()
    book_genres = Book.categories

    context = {

        'books': all_books,
        'book_genres': book_genres
    }

    return render(request, 'homepage.html', context)


def books(request):

    search = request.GET.get('search')

    if search:
        all_books = Book.objects.filter(title__icontains = search)
    else:
        all_books = Book.objects.all()

    book_genres = Book.categories

    context = {
        'books': all_books,
        'book_genres': book_genres
    }
    
    return render(request, 'books.html', context)


def sign_in(request):
    
    if request.user.is_authenticated:
        messages.warning(request, "you are already logged..redirect to the homepage")
        return redirect(reverse_lazy('homepage'))

    
    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:

            messages.error(request, "All the fields must be filled completely")
            return redirect(reverse_lazy('sign_in'))

        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request, user)
            messages.success(request, "you are sucessfully login")
            return redirect(reverse_lazy('homepage'))
        else:
            messages.error(request, "invalid information")
            return redirect(reverse_lazy('sign_in'))
        
    return render(request, 'sign_in.html')


def register(request):

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not all([first_name, last_name, username, password, confirm_password]):
            messages.error(request, 'All fields are required')
            return redirect(reverse_lazy('register'))

        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect(reverse_lazy('register'))

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect(reverse_lazy('register'))

        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )

        login(request, user)
        messages.success(request, 'Account created successfully')
        return redirect(reverse_lazy('homepage'))

    return render(request, 'register.html')

 
@login_required
def add_book(request):

    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        category = request.POST.get('category')
        summary = request.POST.get('summary')
        release_year = request.POST.get('release_year')
        language = request.POST.get('language')
        cover = request.POST.get('cover')
        ratings = request.POST.get('ratings')


    if not all ([title, author, category, summary, release_year, language, cover, ratings]):

        messages.error(request, "The approprate fields must be filled")
        return redirect(reverse_lazy('add_book'))

    try:
        Book.objects.create(title=title, author=author, category=category, summary=summary, release_year=release_year, language=language, cover=cover, ratings =ratings)
        messages.success(request, "The book has been added sucessfully")
    except:
        messages.error(request, "The book is not added, fill the approprate field")
        return redirect(reverse_lazy("add_book"))


    return render(request, 'add_book.html')


@login_required
def add_author(request):

    if request.method == "POST":
        name = request.POST.get('name')
        summary = request.POST.get('summary')

        if not name:
            messages.error(request, "Author name is required")
            return redirect(reverse_lazy('add_author'))

        Author.objects.create(name=name, summary=summary)
        messages.sucess(request, 'author added sucessfully')
        return redirect(reverse_lazy("add_author"))

    return render(request, 'add_author.html')


@login_required
def my_review(request):

    reviews = Review.objects.filter(user= request.user)

    context = {
        'my_review': reviews
    }
    return render(request, 'my_review.html', context)



@login_required
def delete_review(request, id):

    if request.method == "POST":
        review = Review.objects.filter(user = request.user, id = id)
        try:
            review.delete()
            messages.success(request, "Your review was deleted successfully")
        except:
            messages.error(request, 'You do not have any review with this ID.')

        return redirect(reverse_lazy('my_review'))

    review = get_object_or_404(Review, user= request.user, id = id)

    context = {
        'review': review
    }
    
    return render(request, 'delete_review.html', context)


def book_details(request, id, title):

    book = get_object_or_404(Book, id=id, title=title)

    if request.method == "POST":
        if not request.user.is_authenticated:
            messages.error(request, "You need to login before leaving a review")
            return redirect('book_details', id=book.id, title=book.title)

        review_text = request.POST.get('review_text', '').strip()
        rating = request.POST.get('rating')

        if not review_text or not rating:
            messages.error(request, "Please provide both a rating and a review.")
            return redirect('book_details', id=book.id, title=book.title)

        Review.objects.create(
            book=book,
            user=request.user,
            review_text=review_text,
            rating=int(rating),
        )
        messages.success(request, "Your review was submitted successfully.")
        return redirect('book_details', id=book.id, title=book.title)

    reviews = Review.objects.filter(book=book).order_by('-date_created')

    context = {
        'book': book,
        'reviews': reviews,
    }

    return render(request, 'book_details.html', context)



@login_required
def edit_review(request, id):
    review = get_object_or_404(Review, id=id, user=request.user)

    if request.method == "POST":
        review_text = request.POST.get('review_text', '').strip()
        rating = request.POST.get('rating')

        if not review_text or not rating:
            messages.error(request, "Please provide both a rating and a review.")
            return redirect('edit_review', id=review.id)

        review.review_text = review_text
        review.rating = int(rating)
        review.save()

        messages.success(request, "Your review was updated successfully.")
        return redirect('book_details', id=review.book.id, title=review.book.title)

    context = {
        'review': review
    }
    return render(request, "edit_review.html", context)


@login_required
def delete_review(request, id):
    review = get_object_or_404(Review, id=id, user=request.user)

    if request.method == "POST":
        book = review.book
        review.delete()
        messages.success(request, "Your review was deleted successfully.")
        return redirect("book_details", id=book.id, title=book.title)

    return render(request, "delete_review.html", {"review": review})


def sign_out(request):

    logout(request)
    messages.success(request, "You are logged out successfully")
    return redirect(reverse_lazy('homepage'))