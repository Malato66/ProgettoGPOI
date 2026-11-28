from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index_app'),
    path("risultato/<int:pk>/", views.risultato_view, name="pagina_risultato"),
]
