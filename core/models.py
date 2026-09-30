from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.


class Author(models.Model):

    name = models.CharField(max_length=200)
    biography = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name}"


class Book(models.Model):


    categories = [

        ('fiction', 'Fiction'),
        ('non_fiction', 'Non-Fiction'),
        ('romance', 'Romance'),
        ('mystery', 'Mystery'),
        ('thriller', 'Thriller'),
        ('fantasy', 'Fantasy'),
        ('science_fiction', 'Science Fiction'),
        ('horror', 'Horror'),
        ('biography', 'Biography'),
        ('self_help', 'Self-Help'),
        ('history', 'History'),
        ('business', 'Business'),
        ('philosophy', 'Philosophy'),
        ('poetry', 'Poetry'),
        ('adventure', 'Adventure'),
    ]

    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.CharField(max_length=100)
    summary = models.TextField()
    release_year = models.PositiveIntegerField()
    language = models.CharField(max_length=100)
    cover = models.ImageField(upload_to="book_covers/")
    # ratings = models.FloatField(blank=True, null=True)


    def __str__(self):
        return f"{self.title} --> {self.author}"






class Review(models.Model):

    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    review_text = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    rating = models.IntegerField(default=3, validators=[MinValueValidator(1), MaxValueValidator(5)])

    def __str__(self):
        
        return self.review_text

    def create_star(self):
        return range(1, self.rating +1)






