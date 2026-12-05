"""
URL routing for Guided Projects and Milestones.
"""
from django.urls import path

from .apis.views import (
    MilestoneVerificationDetailAPI,
    MilestoneVerifyAPI,
    ProjectDetailAPI,
    ProjectListAPI,
    ProjectStartAPI,
)

urlpatterns = [
    path('', ProjectListAPI.as_view(), name='project-list'),
    path('verifications/<int:verification_id>/', MilestoneVerificationDetailAPI.as_view(), name='milestone-verification-detail'),
    path('<slug:slug>/', ProjectDetailAPI.as_view(), name='project-detail'),
    path('<slug:slug>/start/', ProjectStartAPI.as_view(), name='project-start'),
    path('<slug:slug>/milestones/<int:milestone_id>/verify/', MilestoneVerifyAPI.as_view(), name='milestone-verify'),
]

