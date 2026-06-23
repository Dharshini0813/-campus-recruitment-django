from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden

from .models import TestResult
from .data.aptitude_questions import questions as apt_q
from .data.technical_questions import questions as tech_q
from .ml_utils import (
    predict_status,
    predict_confidence,
    recommendation,
    analyze_scores,
    detailed_feedback,
)


# ---------------- HOME ROUTER ----------------
def home_view(request):
    """Send logged-in users to dashboard, others to login."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


# ---------------- DASHBOARD ----------------
@login_required
def dashboard_view(request):
    """Dispatch to student or placement-officer dashboard based on role."""
    role = getattr(request.user.profile, 'role', 'Student')

    if role == 'Student':
        recent = TestResult.objects.filter(student=request.user)[:5]
        return render(
            request,
            'recruitment/student_dashboard.html',
            {'recent_results': recent},
        )

    elif role == 'Placement Officer':
        all_results = TestResult.objects.select_related('student').all()[:50]
        return render(
            request,
            'recruitment/officer_dashboard.html',
            {'results': all_results},
        )

    return HttpResponseForbidden("Unknown role.")


# ---------------- TAKE TEST ----------------
@login_required
def take_test_view(request, test_type):
    """Render an aptitude or technical test for the student."""
    if not request.user.profile.is_student:
        messages.error(request, "Only students can take tests.")
        return redirect('dashboard')

    if test_type == 'aptitude':
        questions = apt_q
        label = 'Aptitude Test'
    elif test_type == 'technical':
        questions = tech_q
        label = 'Technical Test'
    else:
        messages.error(request, "Unknown test type.")
        return redirect('dashboard')

    if request.method == 'POST':
        # Grade the test
        score = 0
        for i, q in enumerate(questions):
            user_ans = request.POST.get(f'q_{i}')
            if user_ans == q['answer']:
                score += 1

        total = len(questions)
        normalized = int((score / total) * 10) if total else 0

        # Create a draft TestResult and stash its ID in session for the
        # prediction step that follows.
        result = TestResult.objects.create(
            student=request.user,
            test_type='Aptitude' if test_type == 'aptitude' else 'Technical',
            score=score,
            total=total,
            normalized_score=normalized,
        )
        request.session['pending_result_id'] = result.id
        return redirect('predict')

    return render(
        request,
        'recruitment/test.html',
        {'questions': questions, 'label': label, 'test_type': test_type},
    )


# ---------------- PREDICT ----------------
@login_required
def predict_view(request):
    """Collect tech/comm sliders, run the model, save & show the result."""
    result_id = request.session.get('pending_result_id')
    if not result_id:
        messages.warning(request, "Please take a test first.")
        return redirect('dashboard')

    try:
        result = TestResult.objects.get(id=result_id, student=request.user)
    except TestResult.DoesNotExist:
        messages.error(request, "Test result not found.")
        return redirect('dashboard')

    if request.method == 'POST':
        try:
            tech = int(request.POST.get('technical', 5))
            comm = int(request.POST.get('communication', 5))
        except ValueError:
            tech, comm = 5, 5

        tech = max(0, min(10, tech))
        comm = max(0, min(10, comm))
        apt = result.normalized_score

        # Run ML pipeline (mirrors the original Streamlit logic)
        prediction = predict_status(apt, tech, comm)
        confidence = predict_confidence(apt, tech, comm)
        performance = analyze_scores(apt, tech, comm)
        suggestion = recommendation(apt, tech, comm)
        feedback = detailed_feedback(apt, tech, comm)

        # Persist on the result row
        result.technical_skill = tech
        result.communication_skill = comm
        result.prediction = prediction
        result.confidence = confidence
        result.performance = performance
        result.recommendation = suggestion
        result.save()

        # Clear pending session pointer
        request.session.pop('pending_result_id', None)

        return render(
            request,
            'recruitment/result.html',
            {
                'result': result,
                'feedback': feedback,
            },
        )

    # GET — show the sliders form along with the score recap
    return render(
        request,
        'recruitment/predict.html',
        {'result': result},
    )


# ---------------- HISTORY ----------------
@login_required
def history_view(request):
    """Student's full test history."""
    results = TestResult.objects.filter(student=request.user)
    return render(request, 'recruitment/history.html', {'results': results})
