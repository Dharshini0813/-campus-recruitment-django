from django.contrib import admin
from .models import TestResult


@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = (
        'student', 'test_type', 'score', 'total',
        'normalized_score', 'prediction', 'confidence', 'created_at',
    )
    list_filter = ('test_type', 'prediction', 'created_at')
    search_fields = ('student__username',)
    readonly_fields = ('created_at',)
