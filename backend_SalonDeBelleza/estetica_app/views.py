from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import (
    ClienteEstetica, 
    ProfesionalEstetica, 
    ServicioEstetica, 
    CitaEstetica, 
    ProductoVenta, 
    VentaProducto, 
    DetalleVentaProducto
)
from django.utils import timezone
from .forms import CitaEsteticaForm, ProductoVentaForm, VentaForm
from django.db.models import Sum

# ==========================================
# VISTA DEL PANEL PRINCIPAL
# ==========================================

def panel_admin(request):
    num_clientes = ClienteEstetica.objects.count()
    today = timezone.now().date()
    citas_hoy_count = CitaEstetica.objects.filter(fecha_cita=today).count()
    
    ingresos_mes_query = VentaProducto.objects.filter(fecha_venta__year=today.year, fecha_venta__month=today.month).aggregate(total=Sum('total_venta'))
    ingresos_mes = ingresos_mes_query['total'] or 0

    proximas_citas = CitaEstetica.objects.filter(fecha_cita__gte=today).order_by('fecha_cita', 'hora_cita')[:5]

    context = {
        'num_clientes': num_clientes,
        'citas_hoy_count': citas_hoy_count,
        'ingresos_mes': ingresos_mes,
        'proximas_citas': proximas_citas,
    }
    return render(request, 'admin/panel.html', context)

# ==========================================
# VISTAS PARA MODELO CLIENTE
# ==========================================

def ver_clientes(request):
    clientes = ClienteEstetica.objects.all()
    return render(request, 'admin/cliente/ver_clientes.html', {'clientes': clientes})

def agregar_cliente(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono')
        fecha_nacimiento = request.POST.get('fecha_nacimiento')
        preferencias_servicio = request.POST.get('preferencias_servicio')
        historial_alergias = request.POST.get('historial_alergias')

        ClienteEstetica.objects.create(
            nombre=nombre,
            apellido=apellido,
            email=email,
            telefono=telefono,
            fecha_registro=timezone.now(),
            fecha_nacimiento=fecha_nacimiento,
            preferencias_servicio=preferencias_servicio,
            historial_alergias=historial_alergias
        )
        return redirect('ver_clientes')

    return render(request, 'admin/cliente/agregar_cliente.html')


def actualizar_cliente(request, cliente_id):
    cliente = get_object_or_404(ClienteEstetica, id_cliente=cliente_id)
    return render(request, 'admin/cliente/actualizar_cliente.html', {'cliente': cliente})

def realizar_actualizacion_cliente(request, cliente_id):
    cliente = get_object_or_404(ClienteEstetica, id_cliente=cliente_id)
    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.apellido = request.POST.get('apellido')
        cliente.email = request.POST.get('email')
        cliente.telefono = request.POST.get('telefono')
        cliente.fecha_nacimiento = request.POST.get('fecha_nacimiento')
        cliente.preferencias_servicio = request.POST.get('preferencias_servicio')
        cliente.historial_alergias = request.POST.get('historial_alergias')
        cliente.save()
        return redirect('ver_clientes')
    return redirect('actualizar_cliente', cliente_id=cliente_id)

def borrar_cliente(request, cliente_id):
    cliente = get_object_or_404(ClienteEstetica, id_cliente=cliente_id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('ver_clientes')
    return render(request, 'admin/cliente/borrar_cliente.html', {'cliente': cliente})

# ==========================================
# VISTAS PARA MODELO SERVICIO
# ==========================================

def servicios(request):
    servicios = ServicioEstetica.objects.all()
    return render(request, 'admin/servicio/ver_servicios.html', {'servicios': servicios})

def agregar_servicio(request):
    if request.method == 'POST':
        nombre_servicio = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        duracion_minutos = request.POST.get('duracion_estimada')
        precio = request.POST.get('precio')
        categoria_servicio = request.POST.get('categoria_servicio')
        productos_usados = request.POST.get('productos_usados')
        requiere_cita_previa = request.POST.get('requiere_cita_previa') == 'on'
        profesionales_ids = request.POST.getlist('profesionales')

        nuevo_servicio = ServicioEstetica.objects.create(
            nombre_servicio=nombre_servicio,
            descripcion=descripcion,
            duracion_minutos=duracion_minutos,
            precio=precio,
            categoria_servicio=categoria_servicio,
            productos_usados=productos_usados,
            requiere_cita_previa=requiere_cita_previa
        )
        nuevo_servicio.profesionales.set(profesionales_ids)
        return redirect('servicios')

    profesionales = ProfesionalEstetica.objects.all()
    return render(request, 'admin/servicio/agregar_servicio.html', {'profesionales': profesionales})

def actualizar_servicio(request, servicio_id):
    servicio = get_object_or_404(ServicioEstetica, id_servicio=servicio_id)
    profesionales = ProfesionalEstetica.objects.all()
    return render(request, 'admin/servicio/actualizar_servicio.html', {'servicio': servicio, 'profesionales': profesionales})

def realizar_actualizacion_servicio(request, servicio_id):
    servicio = get_object_or_404(ServicioEstetica, id_servicio=servicio_id)
    if request.method == 'POST':
        servicio.nombre_servicio = request.POST.get('nombre')
        servicio.descripcion = request.POST.get('descripcion')
        servicio.duracion_minutos = request.POST.get('duracion_estimada')
        servicio.precio = request.POST.get('precio')
        servicio.categoria_servicio = request.POST.get('categoria_servicio')
        servicio.productos_usados = request.POST.get('productos_usados')
        servicio.requiere_cita_previa = request.POST.get('requiere_cita_previa') == 'on'
        profesionales_ids = request.POST.getlist('profesionales')
        
        servicio.save()
        servicio.profesionales.set(profesionales_ids)
        return redirect('servicios')
    return redirect('actualizar_servicio', servicio_id=servicio_id)

def borrar_servicio(request, servicio_id):
    servicio = get_object_or_404(ServicioEstetica, id_servicio=servicio_id)
    if request.method == 'POST':
        servicio.delete()
        return redirect('servicios')
    return render(request, 'admin/servicio/borrar_servicio.html', {'servicio': servicio})

# ==========================================
# VISTAS PARA MODELO PROFESIONAL
# ==========================================

def ver_profesionales(request):
    profesionales = ProfesionalEstetica.objects.all()
    return render(request, 'admin/profesional/ver_profesionales.html', {'profesionales': profesionales})

def profesionales(request):
    return ver_profesionales(request)

def agregar_profesional(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        especialidad = request.POST.get('especialidad')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono')
        fecha_contratacion = request.POST.get('fecha_contratacion')
        salario_base = request.POST.get('salario_base')
        comision_porcentaje = request.POST.get('comision_porcentaje')
        horario_trabajo = request.POST.get('horario_trabajo')

        ProfesionalEstetica.objects.create(
            nombre=nombre,
            apellido=apellido,
            especialidad=especialidad,
            email=email,
            telefono=telefono,
            fecha_contratacion=fecha_contratacion,
            salario_base=salario_base,
            comision_porcentaje=comision_porcentaje,
            horario_trabajo=horario_trabajo
        )
        return redirect('profesionales')

    return render(request, 'admin/profesional/agregar_profesional.html')

def actualizar_profesional(request, profesional_id):
    profesional = get_object_or_404(ProfesionalEstetica, id_profesional=profesional_id)
    return render(request, 'admin/profesional/actualizar_profesional.html', {'profesional': profesional})

def realizar_actualizacion_profesional(request, profesional_id):
    profesional = get_object_or_404(ProfesionalEstetica, id_profesional=profesional_id)
    if request.method == 'POST':
        profesional.nombre = request.POST.get('nombre')
        profesional.apellido = request.POST.get('apellido')
        profesional.especialidad = request.POST.get('especialidad')
        profesional.email = request.POST.get('email')
        profesional.telefono = request.POST.get('telefono')
        profesional.fecha_contratacion = request.POST.get('fecha_contratacion')
        profesional.salario_base = request.POST.get('salario_base')
        profesional.comision_porcentaje = request.POST.get('comision_porcentaje')
        profesional.horario_trabajo = request.POST.get('horario_trabajo')
        profesional.save()
        return redirect('profesionales')
    return redirect('actualizar_profesional', profesional_id=profesional_id)

def borrar_profesional(request, profesional_id):
    profesional = get_object_or_404(ProfesionalEstetica, id_profesional=profesional_id)
    if request.method == 'POST':
        profesional.delete()
        return redirect('profesionales')
    return render(request, 'admin/profesional/borrar_profesional.html', {'profesional': profesional})

# ==========================================
# VISTAS PARA MODELO CITA
# ==========================================

def ver_citas(request):
    citas = CitaEstetica.objects.all()
    return render(request, 'admin/cita/ver_citas.html', {'citas': citas})

def citas(request):
    return ver_citas(request)

def agregar_cita(request):
    if request.method == 'POST':
        form = CitaEsteticaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('citas')
    else:
        form = CitaEsteticaForm()
    return render(request, 'admin/cita/agregar_cita.html', {'form': form})

def actualizar_cita(request, cita_id):
    cita = get_object_or_404(CitaEstetica, id_cita=cita_id)
    form = CitaEsteticaForm(instance=cita)
    return render(request, 'admin/cita/actualizar_cita.html', {'form': form, 'cita': cita})

def realizar_actualizacion_cita(request, cita_id):
    cita = get_object_or_404(CitaEstetica, id_cita=cita_id)
    if request.method == 'POST':
        form = CitaEsteticaForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            return redirect('citas')
    return redirect('actualizar_cita', cita_id=cita_id)

def borrar_cita(request, cita_id):
    cita = get_object_or_404(CitaEstetica, id_cita=cita_id)
    if request.method == 'POST':
        cita.delete()
        return redirect('citas')
    return render(request, 'admin/cita/borrar_cita.html', {'cita': cita})

# ==========================================
# VISTAS PARA PRODUCTOS
# ==========================================

def productos(request):
    productos = ProductoVenta.objects.all()
    return render(request, 'admin/productos.html', {'productos': productos})

def agregar_producto(request):
    if request.method == 'POST':
        form = ProductoVentaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('productos')
    else:
        form = ProductoVentaForm()
    return render(request, 'admin/agregar_producto.html', {'form': form})

def actualizar_producto(request, producto_id):
    producto = get_object_or_404(ProductoVenta, id_producto_venta=producto_id)
    if request.method == 'POST':
        form = ProductoVentaForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('productos')
    else:
        form = ProductoVentaForm(instance=producto)
    return render(request, 'admin/actualizar_producto.html', {'form': form, 'producto': producto})

def borrar_producto(request, producto_id):
    producto = get_object_or_404(ProductoVenta, id_producto_venta=producto_id)
    if request.method == 'POST':
        producto.delete()
        return redirect('productos')
    return render(request, 'admin/borrar_producto.html', {'producto': producto})

# ==========================================
# VISTAS PARA VENTAS
# ==========================================

def ventas(request):
    ventas = VentaProducto.objects.all()
    return render(request, 'admin/ventas.html', {'ventas': ventas})

def detalles_venta(request, venta_id):
    venta = get_object_or_404(VentaProducto, id_venta=venta_id)
    detalles = DetalleVentaProducto.objects.filter(id_venta=venta)
    return render(request, 'admin/detalles_venta.html', {'venta': venta, 'detalles': detalles})

def agregar_venta(request):
    if request.method == 'POST':
        form = VentaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ventas')
    else:
        form = VentaForm()
    metodo_pago_choices = VentaProducto.METODO_PAGO_CHOICES
    return render(request, 'admin/agregar_venta.html', {'form': form, 'metodo_pago_choices': metodo_pago_choices})

def actualizar_venta(request, venta_id):
    venta = get_object_or_404(VentaProducto, id_venta=venta_id)
    if request.method == 'POST':
        form = VentaForm(request.POST, instance=venta)
        if form.is_valid():
            form.save()
            return redirect('ventas')
    else:
        form = VentaForm(instance=venta)
    metodo_pago_choices = VentaProducto.METODO_PAGO_CHOICES
    return render(request, 'admin/actualizar_venta.html', {'form': form, 'venta': venta, 'metodo_pago_choices': metodo_pago_choices})

def borrar_venta(request, venta_id):
    venta = get_object_or_404(VentaProducto, id_venta=venta_id)
    if request.method == 'POST':
        venta.delete()
        return redirect('ventas')
    return render(request, 'admin/borrar_venta.html', {'venta': venta})

# ==========================================
# API ENDPOINTS
# ==========================================

def profesionales_por_servicio(request, servicio_id):
    servicio = get_object_or_404(ServicioEstetica, id_servicio=servicio_id)
    profesionales = servicio.profesionales.all()
    data = [{
        'id': p.id_profesional, 
        'nombre': f'{p.nombre} {p.apellido}'
    } for p in profesionales]
    return JsonResponse(data, safe=False)
