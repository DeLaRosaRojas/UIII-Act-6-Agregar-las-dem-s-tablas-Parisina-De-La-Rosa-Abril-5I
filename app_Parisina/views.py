# ==========================================
# views.py — Proyecto Parisina
# ==========================================

from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Proveedor, Producto, Pedido, DetallePedido, Envio

# ==========================================
# INICIO
# ==========================================
def inicio_parisina(request):
    return render(request, 'inicio.html')

# ==========================================
# CRUD CLIENTE
# ==========================================
def agregar_cliente(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellido = request.POST['apellido']
        correo = request.POST['correo_electronico']
        telefono = request.POST['telefono']
        direccion = request.POST['direccion']
        ciudad = request.POST['ciudad']

        Cliente.objects.create(
            nombre=nombre,
            apellido=apellido,
            correo_electronico=correo,
            telefono=telefono,
            direccion=direccion,
            ciudad=ciudad
        )
        return redirect('ver_cliente')

    return render(request, 'cliente/agregar_cliente.html')


def ver_cliente(request):
    clientes = Cliente.objects.all()
    return render(request, 'cliente/ver_cliente.html', {'clientes': clientes})


def actualizar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    return render(request, 'cliente/actualizar_cliente.html', {'cliente': cliente})


def realizar_actualizacion_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        cliente.nombre = request.POST['nombre']
        cliente.apellido = request.POST['apellido']
        cliente.correo_electronico = request.POST['correo_electronico']
        cliente.telefono = request.POST['telefono']
        cliente.direccion = request.POST['direccion']
        cliente.ciudad = request.POST['ciudad']
        cliente.save()
        return redirect('ver_cliente')


def borrar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    cliente.delete()
    return redirect('ver_cliente')

# ==========================================
# CRUD PROVEEDOR
# ==========================================
def agregar_proveedor(request):
    if request.method == 'POST':
        nombre_empresa = request.POST['nombre_empresa']
        contacto = request.POST['contacto']
        correo = request.POST['correo']
        telefono = request.POST['telefono']
        direccion = request.POST['direccion']
        pais = request.POST['pais']

        Proveedor.objects.create(
            nombre_empresa=nombre_empresa,
            contacto=contacto,
            correo=correo,
            telefono=telefono,
            direccion=direccion,
            pais=pais
        )
        return redirect('ver_proveedor')

    return render(request, 'proveedor/agregar_proveedor.html')


def ver_proveedor(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'proveedor/ver_proveedor.html', {'proveedores': proveedores})


def actualizar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    return render(request, 'proveedor/actualizar_proveedor.html', {'proveedor': proveedor})


def realizar_actualizacion_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    if request.method == 'POST':
        proveedor.nombre_empresa = request.POST['nombre_empresa']
        proveedor.contacto = request.POST['contacto']
        proveedor.correo = request.POST['correo']
        proveedor.telefono = request.POST['telefono']
        proveedor.direccion = request.POST['direccion']
        proveedor.pais = request.POST['pais']
        proveedor.save()
        return redirect('ver_proveedor')


def borrar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    proveedor.delete()
    return redirect('ver_proveedor')

# ==========================================
# CRUD PRODUCTO
# ==========================================
def agregar_producto(request):
    clientes = Cliente.objects.all()
    proveedores = Proveedor.objects.all()

    if request.method == 'POST':
        nombre = request.POST['nombre']
        descripcion = request.POST['descripcion']
        categoria = request.POST['categoria']
        precio = request.POST['precio']
        stock = request.POST['stock']
        cliente_id = request.POST['cliente']
        proveedor_ids = request.POST.getlist('proveedores')

        cliente = Cliente.objects.get(id=cliente_id)
        producto = Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            categoria=categoria,
            precio=precio,
            stock=stock,
            cliente=cliente
        )

        for pid in proveedor_ids:
            producto.proveedores.add(pid)

        return redirect('ver_producto')

    return render(request, 'producto/agregar_producto.html', {
        'clientes': clientes,
        'proveedores': proveedores
    })


def ver_producto(request):
    productos = Producto.objects.all()
    return render(request, 'producto/ver_producto.html', {'productos': productos})


def actualizar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    clientes = Cliente.objects.all()
    proveedores = Proveedor.objects.all()
    return render(request, 'producto/actualizar_producto.html', {
        'producto': producto,
        'clientes': clientes,
        'proveedores': proveedores
    })


def realizar_actualizacion_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        producto.descripcion = request.POST['descripcion']
        producto.categoria = request.POST['categoria']
        producto.precio = request.POST['precio']
        producto.stock = request.POST['stock']
        producto.cliente_id = request.POST['cliente']
        producto.save()
        producto.proveedores.set(request.POST.getlist('proveedores'))
        return redirect('ver_producto')


def borrar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    return redirect('ver_producto')

# ==========================================
# CRUD PEDIDO
# ==========================================
def agregar_pedido(request):
    clientes = Cliente.objects.all()
    if request.method == 'POST':
        cliente_id = request.POST['cliente']
        metodo_pago = request.POST['metodo_pago']
        estado = request.POST['estado']
        total = request.POST['total']
        direccion_entrega = request.POST['direccion_entrega']
        notas = request.POST['notas']

        cliente = Cliente.objects.get(id=cliente_id)
        Pedido.objects.create(
            cliente=cliente,
            metodo_pago=metodo_pago,
            estado=estado,
            total=total,
            direccion_entrega=direccion_entrega,
            notas=notas
        )
        return redirect('ver_pedido')

    return render(request, 'pedido/agregar_pedido.html', {'clientes': clientes})


def ver_pedido(request):
    pedidos = Pedido.objects.all()
    return render(request, 'pedido/ver_pedido.html', {'pedidos': pedidos})


def actualizar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    clientes = Cliente.objects.all()
    return render(request, 'pedido/actualizar_pedido.html', {
        'pedido': pedido,
        'clientes': clientes
    })


def realizar_actualizacion_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    if request.method == 'POST':
        pedido.cliente_id = request.POST['cliente']
        pedido.metodo_pago = request.POST['metodo_pago']
        pedido.estado = request.POST['estado']
        pedido.total = request.POST['total']
        pedido.direccion_entrega = request.POST['direccion_entrega']
        pedido.notas = request.POST['notas']
        pedido.save()
        return redirect('ver_pedido')


def borrar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    pedido.delete()
    return redirect('ver_pedido')

# ==========================================
# CRUD DETALLEPEDIDO
# ==========================================
def agregar_detallepedido(request):
    pedidos = Pedido.objects.all()
    productos = Producto.objects.all()
    if request.method == 'POST':
        pedido_id = request.POST['pedido']
        producto_id = request.POST['producto']
        cantidad = int(request.POST['cantidad'])
        precio_unitario = float(request.POST['precio_unitario'])
        descuento = float(request.POST['descuento'])
        impuesto = float(request.POST['impuesto'])
        subtotal = (precio_unitario * cantidad) - descuento + impuesto

        pedido = Pedido.objects.get(id=pedido_id)
        producto = Producto.objects.get(id=producto_id)

        DetallePedido.objects.create(
            pedido=pedido,
            producto=producto,
            cantidad=cantidad,
            precio_unitario=precio_unitario,
            descuento=descuento,
            impuesto=impuesto,
            subtotal=subtotal
        )
        return redirect('ver_detallepedido')

    return render(request, 'detallepedido/agregar_detallepedido.html', {
        'pedidos': pedidos,
        'productos': productos
    })


def ver_detallepedido(request):
    detalles = DetallePedido.objects.all()
    return render(request, 'detallepedido/ver_detallepedido.html', {'detalles': detalles})


def actualizar_detallepedido(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    pedidos = Pedido.objects.all()
    productos = Producto.objects.all()
    return render(request, 'detallepedido/actualizar_detallepedido.html', {
        'detalle': detalle,
        'pedidos': pedidos,
        'productos': productos
    })


def realizar_actualizacion_detallepedido(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    if request.method == 'POST':
        detalle.pedido_id = request.POST['pedido']
        detalle.producto_id = request.POST['producto']
        detalle.cantidad = int(request.POST['cantidad'])
        detalle.precio_unitario = float(request.POST['precio_unitario'])
        detalle.descuento = float(request.POST['descuento'])
        detalle.impuesto = float(request.POST['impuesto'])
        detalle.subtotal = (detalle.precio_unitario * detalle.cantidad) - detalle.descuento + detalle.impuesto
        detalle.save()
        return redirect('ver_detallepedido')


def borrar_detallepedido(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    detalle.delete()
    return redirect('ver_detallepedido')

# ==========================================
# CRUD ENVÍO
# ==========================================
def agregar_envio(request):
    pedidos = Pedido.objects.all()
    if request.method == 'POST':
        pedido_id = request.POST['pedido']
        direccion_envio = request.POST['direccion_envio']
        ciudad_envio = request.POST['ciudad_envio']
        pais_envio = request.POST['pais_envio']
        fecha_envio = request.POST['fecha_envio']
        estado_envio = request.POST['estado_envio']
        costo_envio = request.POST['costo_envio']
        empresa_envio = request.POST['empresa_envio']

        pedido = Pedido.objects.get(id=pedido_id)
        Envio.objects.create(
            pedido=pedido,
            direccion_envio=direccion_envio,
            ciudad_envio=ciudad_envio,
            pais_envio=pais_envio,
            fecha_envio=fecha_envio,
            estado_envio=estado_envio,
            costo_envio=costo_envio,
            empresa_envio=empresa_envio
        )
        return redirect('ver_envio')

    return render(request, 'envio/agregar_envio.html', {'pedidos': pedidos})


def ver_envio(request):
    envios = Envio.objects.all()
    return render(request, 'envio/ver_envio.html', {'envios': envios})


def actualizar_envio(request, id):
    envio = get_object_or_404(Envio, id=id)
    pedidos = Pedido.objects.all()
    return render(request, 'envio/actualizar_envio.html', {
        'envio': envio,
        'pedidos': pedidos
    })


def realizar_actualizacion_envio(request, id):
    envio = get_object_or_404(Envio, id=id)
    if request.method == 'POST':
        envio.pedido_id = request.POST['pedido']
        envio.direccion_envio = request.POST['direccion_envio']
        envio.ciudad_envio = request.POST['ciudad_envio']
        envio.pais_envio = request.POST['pais_envio']
        envio.fecha_envio = request.POST['fecha_envio']
        envio.estado_envio = request.POST['estado_envio']
        envio.costo_envio = request.POST['costo_envio']
        envio.empresa_envio = request.POST['empresa_envio']
        envio.save()
        return redirect('ver_envio')


def borrar_envio(request, id):
    envio = get_object_or_404(Envio, id=id)
    envio.delete()
    return redirect('ver_envio')
