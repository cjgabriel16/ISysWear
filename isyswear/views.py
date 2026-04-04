from django.shortcuts import render
from products.models import Uniform

def home(request):
# Get existing uniforms from DB (fallback to empty list)
    featured_uniforms = list(Uniform.objects.filter(name__icontains='Uniform')[:4])
    if not featured_uniforms:
        # Fallback to first available or empty
        featured_uniforms = list(Uniform.objects.all()[:4])
    
    return render(request, 'pages/home.html', {'featured_uniforms': featured_uniforms})

