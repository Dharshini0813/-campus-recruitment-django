from django.db import models
from django.contrib.auth.models import User


class TestResult(models.Model):
    """Stores each test attempt and ML-prediction outcome for a student."""

    TEST_TYPE_CHOICES = (
        ('Aptitude', 'Aptitude Test'),
        ('Technical', 'Technical Test'),
    )

    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='test_results'
    )
    test_type = models.CharField(max_length=16, choices=TEST_TYPE_CHOICES)
    score = models.IntegerField(help_text="Raw correct count")
    total = models.IntegerField(help_text="Total questions")
    normalized_score = models.IntegerField(help_text="Score on a 0-10 scale")
    technical_skill = models.IntegerField(default=5)
    communication_skill = models.IntegerField(default=5)

    # Prediction outputs
    prediction = models.CharField(max_length=64, blank=True)
    confidence = models.FloatField(default=0.0)
    performance = models.CharField(max_length=64, blank=True)
    recommendation = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.student.username} - {self.test_type} ({self.score}/{self.total})"
