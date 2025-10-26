from django.shortcuts import render # Added the necessary import for render

# Django REST Framework Imports
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Local App Imports
from .models import UserRegistration
from .serializer import RegistrationSerializer

# =========================================================
# 1. CREATE (POST) - Register New User
# Corresponds to: POST /api/register/
# =========================================================
@api_view(['POST'])
def register_user(request):
    """Handles the creation of a new user account."""
    serializer = RegistrationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# =========================================================
# 2. READ ALL (GET) - List All Users
# Corresponds to: GET /api/users/
# =========================================================
@api_view(['GET'])
def list_users(request):
    """Returns a list of all registered users."""
    users = UserRegistration.objects.all()
    serializer = RegistrationSerializer(users, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

# =========================================================
# 3. READ, UPDATE, DELETE (GET, PUT, DELETE) - Detail Actions
# Corresponds to: GET, PUT, DELETE /api/users/<int:pk>/
# =========================================================
@api_view(['GET', 'PUT', 'DELETE'])
def user_detail(request, pk):
    """
    Handles retrieval (GET), update (PUT/PATCH), and deletion (DELETE) 
    of a single user record.
    """
    try:
        user = UserRegistration.objects.get(pk=pk)
    except UserRegistration.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    # --- GET (Retrieve) ---
    if request.method == 'GET':
        serializer = RegistrationSerializer(user)
        return Response(serializer.data)

    # --- PUT (Update/Edit) ---
    elif request.method == 'PUT':
        # Pass the existing object and the new data to the serializer
        serializer = RegistrationSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # --- DELETE (Destroy) ---
    elif request.method == 'DELETE':
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)