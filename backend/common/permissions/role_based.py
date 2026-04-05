from rest_framework.permissions import BasePermission
from common.enums.user_enums import Roles

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return (request.user.is_authenticated 
                and request.user.is_active and request.user.role == Roles.ADMIN)

class IsStaff(BasePermission):
    def has_permission(self, request, view):
        return (request.user.is_authenticated
                and request.user.is_active and request.user.role == Roles.STAFF)

class IsCustomer(BasePermission):
    def has_permission(self, request, view):
        return (request.user.is_authenticated 
                 and request.user.is_active and request.user.role == Roles.CUSTOMER)

class IsAdminOrStaff(BasePermission):
    def has_permission(self, request, view):
        return (request.user.is_authenticated and
                request.user.is_active and request.user.role in [Roles.ADMIN, Roles.STAFF])