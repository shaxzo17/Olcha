from rest_framework.permissions import BasePermission
from datetime import datetime

class WorkingHoursPermission(BasePermission):
    message = "You can this API see only 9 : 00 AM to 6 : 00 PM"

    def has_permission(self, request, view):
        now = datetime.now().time()
        start = datetime.strptime("09:00", "%H:%M").time()
        end = datetime.strptime("18:00", "%H:%M").time()

        if start <= now <= end:
            return True
        return False
