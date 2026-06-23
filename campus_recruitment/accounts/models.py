from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    """Extends Django's built-in User with a role (Student / Placement Officer)."""

    ROLE_CHOICES = (
        ('Student', 'Student'),
        ('Placement Officer', 'Placement Officer'),
    )

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='profile'
    )
    role = models.CharField(max_length=32, choices=ROLE_CHOICES, default='Student')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

    @property
    def is_student(self):
        return self.role == 'Student'

    @property
    def is_officer(self):
        return self.role == 'Placement Officer'


@receiver(post_save, sender=User)
def ensure_profile(sender, instance, created, **kwargs):
    """Auto-create a Profile when a User is created (default role: Student)."""
    if created and not hasattr(instance, 'profile'):
        Profile.objects.create(user=instance, role='Student')
