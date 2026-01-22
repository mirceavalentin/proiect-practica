from django.urls import path
from .views import (
    ResourceListView,
    ResourceCreateView,
    ResourceUpdateView,
    ResourceDeleteView
)

urlpatterns = [
    path('', ResourceListView.as_view(), name='resource-list'),
    path('resource/new/', ResourceCreateView.as_view(), name='resource-create'),
    path('resource/<int:pk>/edit/', ResourceUpdateView.as_view(), name='resource-update'),
    path('resource/<int:pk>/delete/', ResourceDeleteView.as_view(), name='resource-delete'),
]
