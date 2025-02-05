from django import forms
from .models import Quiz

class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ['title', 'description', 'time_limit']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter quiz description'}),
        }

class QuestionForm(forms.Form):
    question_text = forms.CharField(
        label="Question",
        required=True,
        widget=forms.Textarea(attrs={'rows': 2, 'placeholder': 'Enter the question text'})
    )
    answer1 = forms.CharField(
        label="Answer 1",
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Answer 1'})
    )
    answer2 = forms.CharField(
        label="Answer 2",
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Answer 2'})
    )
    answer3 = forms.CharField(
        label="Answer 3",
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Answer 3'})
    )
    answer4 = forms.CharField(
        label="Answer 4",
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Answer 4'})
    )
    correct_answer = forms.ChoiceField(
        label="Mark the Correct Answer",
        choices=[
            ('1', 'Answer 1'),
            ('2', 'Answer 2'),
            ('3', 'Answer 3'),
            ('4', 'Answer 4'),
        ],
        widget=forms.RadioSelect,
        required=True,
    )

