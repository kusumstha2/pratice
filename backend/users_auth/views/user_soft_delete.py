from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from common.permissions.role_based import IsAdmin

User = get_user_model()

class UserSoftDeleteAPIView(APIView):
    permission_classes = [IsAdmin]

    def patch(self, request, pk):
        try:
            user = User.objects.get(pk=pk)

            if not user.is_active:
                return Response(
                    {"message": f"{user.email} is already deactivated."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            user.is_active = False
            user.save()
            return Response(
                {"message": f"{user.email} has been deactivated successfully."},
                status=status.HTTP_200_OK
            )

        except User.DoesNotExist:
            return Response(
                {"error": "We could not find the user you are looking for."},
                status=status.HTTP_404_NOT_FOUND
            )