from django.urls import path
from . import views

app_name = 'encuesta'

urlpatterns = [
    path('', views.index, name='index'),
    path('formulario/', views.formulario, name='formulario'),
    path('respuesta/', views.respuesta, name='respuesta'),
    path('operaciones/', views.operaciones, name='operaciones'),
    path('resultado-operacion/', views.resultado_operacion, name='resultado_operacion'),
    path('cilindro/', views.cilindro, name='cilindro'),
    path('resultado-cilindro/', views.resultado_cilindro, name='resultado_cilindro'),
]
