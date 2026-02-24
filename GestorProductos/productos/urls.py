from django.urls import path
from .views import (lista_productos, crear_producto,
                    editar_producto, eliminar_producto)

urlpatterns = [
    path('', lista_productos, name='lista_productos'),
    path('nuevo/', crear_producto, name='crear_producto'),
    path('editar/<int:pk>/', editar_producto, name='editar_producto'),
    path('eliminar/<int:pk>/', eliminar_producto, name='eliminar_producto'),
]