from django.shortcuts import render  # Django ya incluye esta función por defecto

def index(request):
    # En lugar de HttpResponse(...), usamos render()
    return render(request, 'homepage/index.html')