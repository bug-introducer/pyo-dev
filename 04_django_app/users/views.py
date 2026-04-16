"""
LEARN: DRF API Views
======================
APIView is the simplest DRF view — you define methods (get, post, put, delete)
and DRF handles content negotiation (JSON vs other formats) automatically.

Django request.data is like Flask's request.get_json() — it parses
the incoming JSON body.

Response() is like Flask's jsonify() — it returns a JSON HTTP response.
"""

from django.contrib.auth.hashers import check_password

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User
from .serializers import UserSerializer, UserRegistrationSerializer


class RegisterView(APIView):
    """POST /api/users/register/ — Create a new user account."""

    # AllowAny overrides the default IsAuthenticated — anyone can register
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)

        # TODO 1: Check if the serializer data is valid.
        # If not valid, return 400 with the validation errors.
        # HINT:
        #   if not serializer.is_valid():
        #       return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # YOUR CODE HERE


        # TODO 2: Save the validated data to create a User.
        # serializer.save() calls the create() method you implemented in the serializer.
        # HINT: user = serializer.save()

        # YOUR CODE HERE


        # TODO 3: Return the created user's data with a 201 status code.
        # Use UserSerializer (not UserRegistrationSerializer) for the response
        # so the password is never included.
        # HINT:
        #   return Response(
        #       UserSerializer(user).data,
        #       status=status.HTTP_201_CREATED
        #   )

        # YOUR CODE HERE


class LoginView(APIView):
    """POST /api/users/login/ — Authenticate and return JWT tokens."""

    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        # TODO 4: Validate that both username and password were provided.
        # HINT:
        #   if not username or not password:
        #       return Response(
        #           {"error": "username and password are required"},
        #           status=status.HTTP_400_BAD_REQUEST
        #       )

        # YOUR CODE HERE


        # TODO 5: Find the user by username. Return 404 if not found.
        # HINT:
        #   try:
        #       user = User.objects.get(username=username)
        #   except User.DoesNotExist:
        #       return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

        # YOUR CODE HERE


        # TODO 6: Check the password against the stored hash.
        # check_password(plain_text, hashed) returns True if they match.
        # Return 401 if the password is wrong.
        # HINT:
        #   if not check_password(password, user.password_hash):
        #       return Response({"error": "Invalid password"}, status=status.HTTP_401_UNAUTHORIZED)

        # YOUR CODE HERE


        # TODO 7: Generate JWT tokens and return them.
        # LEARN: simplejwt's RefreshToken.for_user() works with Django's built-in User model.
        # Since we have a custom User model, we generate tokens manually.
        # HINT:
        #   refresh = RefreshToken()
        #   refresh["user_id"] = user.id
        #   refresh["username"] = user.username
        #   return Response({
        #       "access": str(refresh.access_token),
        #       "refresh": str(refresh),
        #   }, status=status.HTTP_200_OK)

        # YOUR CODE HERE
