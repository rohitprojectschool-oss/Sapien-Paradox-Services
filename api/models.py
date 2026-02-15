from django.db import models


class Lead(models.Model):
    full_name = models.CharField("Full name", max_length=120)
    email = models.EmailField("Email address")
    book_id = models.CharField("Selected book ID", max_length=120, blank=True)
    book_title = models.CharField("Selected book title", max_length=200, blank=True)
    pace = models.CharField("Reading pace", max_length=30)
    notes = models.TextField("Intent or notes", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} · {self.email}"
