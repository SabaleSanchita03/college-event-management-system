from functools import wraps
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required

def role_required(*allowed_roles):
    def decorator(view_function):
        @login_required
        @wraps(view_function)
        def wrapper(request, *args, **kwargs):

            if request.user.profile.role in allowed_roles:
                return view_function(request, *args, **kwargs)

            return HttpResponseForbidden(
                "You do not have permission to access this page."
            )

        return wrapper
    return decorator
