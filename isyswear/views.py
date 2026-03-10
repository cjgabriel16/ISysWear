from django.shortcuts import render
from products.models import Uniform

def home(request):
    # Get DMMMSU Uniform Top and DMMMSU Lanyard specifically
    featured_uniforms = list(Uniform.objects.filter(
        name__in=['DMMMSU Uniform Top', 'DMMMSU Lanyard']
    ))
    
    return render(request, 'pages/home.html', {'featured_uniforms': featured_uniforms})

