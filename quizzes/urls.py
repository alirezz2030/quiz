from django.urls import path
from .views import *
app_name = "quizzes"

urlpatterns = [
    path("", QuizListView.as_view(), name="quiz_list"),
    path("create/", QuizCreateWithQuestionsView.as_view(), name="quiz_create"),
    path("<int:pk>/", QuizDetailView.as_view(), name="quiz_detail"),
    # New URL for starting the quiz
    path("take/<int:pk>/", QuizStartView.as_view(), name="quiz_start"),

    path("<int:pk>/attempt/", QuizAttemptView.as_view(), name="quiz_attempt"),
    path("result/<int:pk>/", QuizResultView.as_view(), name="quiz_result"),
    path("dashboard/<int:pk>/", QuizDashboardView.as_view(), name="quiz_dashboard"),
    path("my-dashboard/", QuizDashboardListView.as_view(), name="quiz_dashboard_list"),
    path("edit/<int:pk>/", QuizUpdateView.as_view(), name="quiz_edit"),
    path("delete/<int:pk>/", QuizDeleteView.as_view(), name="quiz_delete"),
]