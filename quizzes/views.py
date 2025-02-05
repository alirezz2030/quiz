
from django.views.generic import ListView, DetailView, TemplateView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django import forms
from django.views.generic import DetailView
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.forms import formset_factory
from django.views.generic.edit import UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Quiz, Question, Choice
from .forms import QuizForm, QuestionForm
from .models import Quiz, QuizSubmission, Question, Choice, Answer
from django.shortcuts import get_object_or_404, redirect
from django.views.generic.edit import FormView
from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils import timezone
from datetime import timedelta
from django.contrib import messages
from .models import Quiz, Choice, QuizSubmission, Answer




class QuizDashboardListView(LoginRequiredMixin, ListView):
    model = Quiz
    template_name = "quizzes/quiz_dashboard_list.html"
    context_object_name = "quizzes"

    def get_queryset(self):
        # Only return quizzes created by the logged-in user
        return Quiz.objects.filter(created_by=self.request.user)
class QuizListView(ListView):
    model = Quiz
    template_name = "quizzes/quiz_list.html"
    context_object_name = "quizzes"
class QuizDetailView(DetailView):
    model = Quiz
    template_name = "quizzes/quiz_detail.html"
    context_object_name = "quiz"
class QuizResultView(LoginRequiredMixin, DetailView):
    model = QuizSubmission
    template_name = "quizzes/quiz_result.html"
    context_object_name = "submission"
class QuizDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = "quizzes/quiz_dashboard.html"

    def test_func(self):
        # Only allow the creator of the quiz to view its dashboard
        quiz = get_object_or_404(Quiz, pk=self.kwargs.get('pk'))
        return quiz.created_by == self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        quiz = get_object_or_404(Quiz, pk=self.kwargs.get('pk'))
        context['quiz'] = quiz
        context['submissions'] = quiz.submissions.all()
        return context
class QuizCreateWithQuestionsView(LoginRequiredMixin, View):
    template_name = "quizzes/quiz_create_with_questions.html"
    QuestionFormSet = formset_factory(QuestionForm, extra=1)

    def get(self, request, *args, **kwargs):
        quiz_form = QuizForm()
        formset = self.QuestionFormSet()
        return render(request, self.template_name, {
            'quiz_form': quiz_form,
            'formset': formset
        })

    def post(self, request, *args, **kwargs):
        quiz_form = QuizForm(request.POST)
        formset = self.QuestionFormSet(request.POST)
        if quiz_form.is_valid() and formset.is_valid():
            # Create the Quiz instance
            quiz = quiz_form.save(commit=False)
            quiz.created_by = request.user
            quiz.save()
            # Process each question in the formset
            for form in formset:
                question_text = form.cleaned_data.get('question_text')
                # Skip empty forms
                if not question_text:
                    continue
                question = Question.objects.create(quiz=quiz, text=question_text)
                answers = [
                    form.cleaned_data.get('answer1'),
                    form.cleaned_data.get('answer2'),
                    form.cleaned_data.get('answer3'),
                    form.cleaned_data.get('answer4')
                ]
                correct_answer = int(form.cleaned_data.get('correct_answer'))
                for index, answer_text in enumerate(answers, start=1):
                    Choice.objects.create(
                        question=question,
                        text=answer_text,
                        is_correct=(index == correct_answer)
                    )
            messages.success(request, "Quiz created successfully!")
            return redirect('quizzes:quiz_detail', pk=quiz.pk)
        else:
            # If invalid, re-render the page with errors.
            return render(request, self.template_name, {
                'quiz_form': quiz_form,
                'formset': formset
            })
class QuizStartView(LoginRequiredMixin, DetailView):
    model = Quiz
    template_name = "quizzes/quiz_start.html"
    context_object_name = "quiz"
class QuizUpdateView(LoginRequiredMixin, UpdateView):
    model = Quiz
    form_class = QuizForm
    template_name = "quizzes/quiz_edit.html"

    def get_success_url(self):
        return reverse_lazy('quizzes:quiz_dashboard', kwargs={'pk': self.object.pk})
class QuizDeleteView(LoginRequiredMixin, DeleteView):
    model = Quiz
    template_name = "quizzes/quiz_delete.html"
    success_url = reverse_lazy('quizzes:quiz_dashboard_list')

class QuizAttemptView(LoginRequiredMixin, FormView):
    template_name = "quizzes/quiz_attempt.html"


    def dispatch(self, request, *args, **kwargs):
        # Load the quiz.
        quiz = get_object_or_404(Quiz, pk=self.kwargs.get('pk'))
        self.quiz = quiz
        # If a submission already exists for this user and quiz, redirect to the result.
        existing_submission = QuizSubmission.objects.filter(quiz=quiz, user=request.user).first()
        if existing_submission:
            return redirect('quizzes:quiz_result', pk=existing_submission.pk)
        return super().dispatch(request, *args, **kwargs)

    def get_form(self, form_class=None):
        # Bind form with POST data if available.
        if self.request.method == 'POST':
            form = forms.Form(self.request.POST)
        else:
            form = forms.Form()
        # Dynamically create a field for each question.
        for question in self.quiz.questions.all():
            choices = [(choice.pk, choice.text) for choice in question.choices.all()]
            field_name = f"question_{question.pk}"
            form.fields[field_name] = forms.ChoiceField(
                label=question.text,
                choices=choices,
                widget=forms.RadioSelect,
                required=True
            )
        return form

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['quiz'] = self.quiz
        # Pass the time limit (in minutes) to the template.
        context['time_limit'] = self.quiz.time_limit
        return context

    def form_valid(self, form):
        # Create the submission and record answers.
        submission = QuizSubmission.objects.create(
            quiz=self.quiz,
            user=self.request.user,
        )
        score = 0
        for question in self.quiz.questions.all():
            field_name = f"question_{question.pk}"
            selected_choice_id = form.cleaned_data.get(field_name)
            selected_choice = get_object_or_404(Choice, pk=selected_choice_id)
            Answer.objects.create(
                submission=submission,
                question=question,
                selected_choice=selected_choice
            )
            if selected_choice.is_correct:
                score += 1
        submission.score = score
        submission.save()
        return redirect('quizzes:quiz_result', pk=submission.pk)

    def form_invalid(self, form):
        # Print debug info (or log it) if the form is invalid.
        print("Submitted POST data:", self.request.POST.dict())
        print("Form errors:", form.errors)
        return self.render_to_response(self.get_context_data(form=form))


