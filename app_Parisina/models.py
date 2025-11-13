from django.db import models

# ==========================================
# MODELO: CLIENTE
# ==========================================
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo_electronico = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)
    fecha_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# ==========================================
# MODELO: PROVEEDOR
# ==========================================
class Proveedor(models.Model):
    nombre_empresa = models.CharField(max_length=150)
    contacto = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=200)
    pais = models.CharField(max_length=100)
    fecha_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre_empresa

# ==========================================
# MODELO: PRODUCTO
# ==========================================
class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='productos')
    proveedores = models.ManyToManyField(Proveedor, related_name='productos')

    def __str__(self):
        return self.nombre

# ==========================================
# MODELO: PEDIDO
# ==========================================
class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos')
    fecha_pedido = models.DateField(auto_now_add=True)
    metodo_pago = models.CharField(max_length=50)
    estado = models.CharField(max_length=50, default='Pendiente')
    total = models.DecimalField(max_digits=10, decimal_places=2)
    direccion_entrega = models.CharField(max_length=200)
    notas = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente.nombre} {self.cliente.apellido}"


# ==========================================
# MODELO: DETALLEPEDIDO
# ==========================================
class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='detalles_pedido')
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    descuento = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    impuesto = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)

    def calcular_subtotal(self):
        return (self.precio_unitario * self.cantidad) - self.descuento + self.impuesto

    def __str__(self):
        return f"Detalle de Pedido #{self.pedido.id} - {self.producto.nombre}"


# ==========================================
# MODELO: ENVÍO
# ==========================================
class Envio(models.Model):
    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name='envio')
    direccion_envio = models.CharField(max_length=200)
    ciudad_envio = models.CharField(max_length=100)
    pais_envio = models.CharField(max_length=100)
    fecha_envio = models.DateField()
    estado_envio = models.CharField(max_length=50, default='En preparación')
    costo_envio = models.DecimalField(max_digits=8, decimal_places=2)
    empresa_envio = models.CharField(max_length=100)

    def __str__(self):
        return f"Envío #{self.id} - Pedido {self.pedido.id}"

