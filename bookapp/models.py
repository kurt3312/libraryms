from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class BookRecord(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=20, unique=True)  # unique constraint
    published_date = models.DateField()
    genre = models.CharField(max_length=100)
    date_added = models.DateTimeField(default=timezone.now)

    def clean(self):
        # model-level validation: ensure required fields not empty
        required_fields = {
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'published_date': self.published_date,
            'genre': self.genre,
        }
        errors = {}
        for field, value in required_fields.items():
            if value in (None, ''):
                errors[field] = f"{field} is required."

        # Example extra ISBN check: ensure no whitespace-only ISBN
        if self.isbn and not self.isbn.strip():
            errors['isbn'] = "ISBN cannot be blank."

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        # call full_clean to enforce model validation on save
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} by {self.author} ({self.isbn})"
