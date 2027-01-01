from django.urls import path
from .views import views


urlpatterns = [
    path('' , views.todo_list_create_view, name='todo_list')
]
