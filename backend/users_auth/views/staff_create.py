from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from common.permissions.role_based import IsAdmin
from users_auth.serializers import StaffRegisterSerializer


class StaffRegisterAPIView(APIView):
    permission_classes = [IsAdmin]  

    def post(self, request):
        serializer = StaffRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Staff account created successfully."},
            status=status.HTTP_201_CREATED
        )