from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_historias, name='lista_historias'),
    path('<int:historia_id>/', views.detalle_historia, name='detalle_historia'),
]