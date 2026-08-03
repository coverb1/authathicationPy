from django.urls import path
from . import views

urlpatterns=[
    path("notes/",views.createNoteList.as_view(), name='note-List'),
    path("notes/delete/<int:pk>",views.Notedelete.as_view(),name="delete-note")
]