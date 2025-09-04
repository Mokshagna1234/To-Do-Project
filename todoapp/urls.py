from django.urls import path
from .views import *

app_name='todoapp'

urlpatterns = [
    path('',task_list,name='task_list'),
    path('create/',task_create,name='task_create'),
    path('update/<int:pk>/',task_update,name='task_update'),
    path('delete/<int:pk>/',task_delete,name='task_delete'),
    path('detail/<int:pk>/',task_detail,name='task_detail'),
]