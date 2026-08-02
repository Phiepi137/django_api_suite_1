from django.urls import path
from . import views

urlpatterns = [
    # Ruta general para GET (listar) y POST (crear)
    path("index/", views.DemoRestApi.as_view(), name="demo_rest_api_resources"),
    
    # Ruta individual para PUT, PATCH y DELETE recibiendo el ID por parámetro de URL
    path("<str:id>/", views.DemoRestApiItem.as_view(), name="demo_rest_api_item"),
]