from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from common.permissions.role_based import IsAdmin

User = get_user_model()


class UserListAPIView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        users = User.objects.all()
        data = [
            {
                "id": user.id,
                "fullname": user.fullname,
                "email": user.email,
                "role": user.role,
                "phone_number": user.phone_number,
                "is_active": user.is_active,
            }
            for user in users
        ]
        return Response(data, status=status.HTTP_200_OK)
