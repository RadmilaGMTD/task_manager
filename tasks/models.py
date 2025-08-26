from django.db import models
import uuid

class Task(models.Model):
    STATUSES_CHOICES = [('CREATED', 'Создано'), ("IN_PROGRESS", 'В работе'),("COMPLETED", 'Завершено')]
    uuid = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    status = models.CharField(
        max_length=20,
        choices=STATUSES_CHOICES,
        default="CREATED"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата изменения")

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f"{self.title} ({self.status})"
