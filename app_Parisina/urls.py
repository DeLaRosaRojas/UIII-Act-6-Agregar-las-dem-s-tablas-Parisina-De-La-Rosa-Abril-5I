from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio_parisina, name="inicio_parisina"),
    path("cliente/agregar/", views.agregar_cliente, name="agregar_cliente"),
    path("cliente/ver/", views.ver_cliente, name="ver_cliente"),
    path("cliente/actualizar/<int:pk>/", views.actualizar_cliente, name="actualizar_cliente"),
    path("cliente/realizar_actualizacion/<int:pk>/", views.realizar_actualizacion_cliente, name="realizar_actualizacion_cliente"),
    path("cliente/borrar/<int:pk>/", views.borrar_cliente, name="borrar_cliente"),

     # ---------- RUTAS PROVEEDOR ----------
    path("proveedor/agregar/", views.agregar_proveedor, name="agregar_proveedor"),
    path("proveedor/ver/", views.ver_proveedor, name="ver_proveedor"),
    path("proveedor/actualizar/<int:pk>/", views.actualizar_proveedor, name="actualizar_proveedor"),
    path("proveedor/realizar_actualizacion/<int:pk>/", views.realizar_actualizacion_proveedor, name="realizar_actualizacion_proveedor"),
    path("proveedor/borrar/<int:pk>/", views.borrar_proveedor, name="borrar_proveedor"),

     # Producto CRUD
    path("producto/agregar/", views.agregar_producto, name="agregar_producto"),
    path("producto/ver/", views.ver_producto, name="ver_producto"),
    path("producto/actualizar/<int:pk>/", views.actualizar_producto, name="actualizar_producto"),
    path("producto/realizar_actualizacion/<int:pk>/", views.realizar_actualizacion_producto, name="realizar_actualizacion_producto"),
    path("producto/borrar/<int:pk>/", views.borrar_producto, name="borrar_producto"),

     # PEDIDO
    path('pedido/agregar/', views.agregar_pedido, name='agregar_pedido'),
    path('pedido/ver/', views.ver_pedido, name='ver_pedido'),
    path('pedido/actualizar/<int:id>/', views.actualizar_pedido, name='actualizar_pedido'),
    path('pedido/borrar/<int:id>/', views.borrar_pedido, name='borrar_pedido'),

    # DETALLEPEDIDO
    path('detallepedido/agregar/', views.agregar_detallepedido, name='agregar_detallepedido'),
    path('detallepedido/ver/', views.ver_detallepedido, name='ver_detallepedido'),
    path('detallepedido/actualizar/<int:id>/', views.actualizar_detallepedido, name='actualizar_detallepedido'),
    path('detallepedido/borrar/<int:id>/', views.borrar_detallepedido, name='borrar_detallepedido'),

    # ENVIO
    path('envio/agregar/', views.agregar_envio, name='agregar_envio'),
    path('envio/ver/', views.ver_envio, name='ver_envio'),
    path('envio/actualizar/<int:id>/', views.actualizar_envio, name='actualizar_envio'),
    path('envio/borrar/<int:id>/', views.borrar_envio, name='borrar_envio'),
]
