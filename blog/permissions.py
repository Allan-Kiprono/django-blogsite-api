from rest_framework import permissions

# For Posts
class IsAuthorOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Read-only for everyone
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write allowed only to the author or staff
        return obj.author == request.user or request.user.is_staff

# For Comments
class IsStaffOrAuthor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Staff can edit/delete any comment
        if request.user.is_staff:
            return True
        # Author can edit/delete their own comment
        return obj.author == request.user


# For Categories
class IsAdminUserOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        # Read-only allowed to everyone
        if request.method in permissions.SAFE_METHODS:
            return True
        # Only admin (superuser) can create/update/delete
        return request.user.is_superuser


# For Profiles
class IsOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Only the owner or admin can edit
        return obj.user == request.user or request.user.is_superuser
