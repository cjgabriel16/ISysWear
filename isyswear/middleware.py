from django.shortcuts import redirect
from django.urls import reverse

class LoginRequiredMiddleware:
    """Middleware to require login for all pages except auth-related pages."""
    
    # URL patterns that don't require authentication
    # paths which do not require an authenticated user
    EXEMPT_PATHS = [
        '/users/',
        '/panel/',
        '/admin/',
        '/static/',
        '/orders/',
    ]
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Check if user is authenticated or path is exempt
        if not request.user.is_authenticated:
            # Check if path is exempt
            is_exempt = any(request.path.startswith(path) for path in self.EXEMPT_PATHS)
            
            if not is_exempt:
                # Redirect to role select
                return redirect(f"{reverse('role_select')}?next={request.path}")
        
        response = self.get_response(request)
        return response
