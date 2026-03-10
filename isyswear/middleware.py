from django.shortcuts import redirect
from django.urls import reverse

class LoginRequiredMiddleware:
    """Middleware to require login for all pages except auth-related pages."""
    
    # URL patterns that don't require authentication
    # paths which do not require an authenticated user
    EXEMPT_PATHS = [
        '/users/login-register/',
        '/users/login/',
        '/users/register/',
        '/users/password-reset/',
        '/users/verify-email/',
        '/admin/',                # let Django admin handle its own auth
        '/static/',
        '/orders/',              # Allow order pages access
    ]
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Check if user is authenticated or path is exempt
        if not request.user.is_authenticated:
            # Check if path is exempt
            is_exempt = any(request.path.startswith(path) for path in self.EXEMPT_PATHS)
            
            # Also exempt password reset confirmation links (they have tokens)
            if '/users/password-reset/' in request.path:
                is_exempt = True
            
            if not is_exempt and not request.path.startswith('/users/'):
                # Redirect to our combined login/register view.  Admin URLs are now
                # marked exempt above so they won't arrive here.
                return redirect(f"{reverse('login_register')}?next={request.path}")
        
        response = self.get_response(request)
        return response
