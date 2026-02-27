from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("requests/new/", views.new_request, name="new_request"),
    path("requests/mine/", views.my_requests, name="my_requests"),
    path("requests/<int:request_id>/", views.request_detail, name="request_detail"),
    path("review/queue/", views.review_queue, name="review_queue"),
    path("review/<int:request_id>/approve/", views.approve_request, name="approve_request"),
    path("requests/<int:request_id>/edit/", views.edit_request, name="edit_request"),
    path("requests/<int:request_id>/resubmit/", views.resubmit_request, name="resubmit_request"),
    path("review/<int:request_id>/reject/", views.reject_request, name="reject_request"),
    path("review/<int:request_id>/return/", views.return_for_revision, name="return_for_revision"),
]
