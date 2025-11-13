from django.contrib import admin
from .models import Cliente, Proveedor, Producto, Pedido, DetallePedido, Envio

# ==========================================
# ADMIN: CLIENTE
# ==========================================
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'correo_electronico', 'telefono', 'ciudad', 'fecha_registro')
    search_fields = ('nombre', 'apellido', 'correo_electronico')


# ==========================================
# ADMIN: PROVEEDOR
# ==========================================
@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nombre_empresa', 'contacto', 'correo', 'telefono', 'pais', 'fecha_registro')
    search_fields = ('nombre_empresa', 'contacto', 'correo')


# ==========================================
# ADMIN: PRODUCTO
# ==========================================
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'cliente')
    search_fields = ('nombre', 'categoria')
    filter_horizontal = ('proveedores',)


# ==========================================
# ADMIN: PEDIDO
# ==========================================
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha_pedido', 'metodo_pago', 'estado', 'total')
    search_fields = ('cliente__nombre', 'estado', 'metodo_pago')
    list_filter = ('estado', 'metodo_pago')


# ==========================================
# ADMIN: DETALLE PEDIDO
# ==========================================
@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'producto', 'cantidad', 'precio_unitario', 'subtotal', 'descuento', 'impuesto')
    search_fields = ('pedido__id', 'producto__nombre')


# ==========================================
# ADMIN: ENVÍO
# ==========================================
@admin.register(Envio)
class EnvioAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'direccion_envio', 'ciudad_envio', 'pais_envio', 'fecha_envio', 'estado_envio', 'empresa_envio')
    search_fields = ('pedido__id', 'empresa_envio', 'estado_envio')
    list_filter = ('estado_envio', 'empresa_envio')
