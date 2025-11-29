from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse

from .models import Course, Question, Choice, Submission

def extract_answers(request):
    submitted_answers = []
    for key, value in request.POST.items():
        if key.startswith("choice_"):
            submitted_answers.append(int(value))
    return submitted_answers

def index(request):
    courses = Course.objects.all()
    return render(request, "index.html", {"courses": courses})

def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, "course_details_bootstrap.html", {"course": course})

def submit(request, course_id):
    user = request.user
    course = get_object_or_404(Course, pk=course_id)

    submission = Submission.objects.create(
        exam=course,
        user=user
    )

    choice_ids = extract_answers(request)
    submission.choices.set(choice_ids)

    return HttpResponseRedirect(
        reverse('onlinecourse:exam_result', args=(course_id, submission.id))
    )

def exam(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    questions = course.question_set.all()
    return render(request, "exam_bootstrap.html", {
        "course": course,
        "questions": questions
    })


def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)

    selected_choices = submission.choices.all()

    total_score = 0
    questions = course.question_set.all()

    for question in questions:
        correct_choices = question.choice_set.filter(is_correct=True)
        selected_for_question = selected_choices.filter(question=question)

        if set(correct_choices) == set(selected_for_question):
            total_score += question.grade

    context = {
        "course": course,
        "submission": submission,
        "choices": selected_choices,
        "grade": total_score,
    }

    return render(request, "exam_result_bootstrap.html", context)
