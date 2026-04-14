from django.urls import path
from .views import ReviewAnalyzeTaskStatusAPIView

urlpatterns = [
    # [추가] Celery 작업 상태 조회
    path(
        "tasks/<str:task_id>/status/",
        ReviewAnalyzeTaskStatusAPIView.as_view(),
        name="ai-task-status",
    ),
]
