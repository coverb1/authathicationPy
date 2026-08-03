from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from .serialisas import userSerializer, NoteSerializer

from rest_framework.permissions import IsAuthenticated,AllowAny
from .models import Note
# Create your views here.


class createNoteList(generics.ListCreateAPIView):
    serializer_class=NoteSerializer
    permission_classes=[IsAuthenticated]

#"When a user asks for notes, give only their own notes
    def get_queryset(self):
        user=self.request.user #This gets the current logged-in user.
        return  Note.objects.filter(author=user) #Give me only notes where the author is this user.

#serializer contains the data that the user sent.
#perform_create is a Django REST Framework function.
    
    def perform_create(self, serializer):

        #  "Is the data correct?"
        # It saves the note in the database.
         if serializer.is_valid():
            #  Make the logged-in user the owner of this note."
             serializer.save(author=self.request.user)
         else:
             print(serializer.error)


class Notedelete(generics.DestroyAPIView):
    queryset=Note.objects.all()
    serializer_class=NoteSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
            user=self.request.user #This gets the current logged-in user.
            return  Note.objects.filter(author=user) #Give me only notes where the author is this user.
    

#inshoter ==========================================
# def perform_create(self, serializer):
#     serializer.save(author=self.request.user)

 
class createUserView(generics.CreateAPIView):
    queryset=User.objects.all() #"Get all users."
    serializer_class=userSerializer #"This view works with the User table."
    permission_classes=[AllowAny]

#     Model = describes your database table.
# Serializer = converts data between Python objects and JSON.
# View = controls what happens when someone sends a request.