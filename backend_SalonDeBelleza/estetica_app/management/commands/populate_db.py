
from django.core.management.base import BaseCommand
from estetica_app.models import ClienteEstetica, ProfesionalEstetica, ServicioEstetica, ProductoVenta, VentaProducto, CitaEstetica, DetalleVentaProducto
import random
from datetime import datetime, timedelta, date

class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **kwargs):
        # Clear existing data
        DetalleVentaProducto.objects.all().delete()
        CitaEstetica.objects.all().delete()
        VentaProducto.objects.all().delete()
        ProductoVenta.objects.all().delete()
        ServicioEstetica.objects.all().delete()
        ProfesionalEstetica.objects.all().delete()
        ClienteEstetica.objects.all().delete()

        # Create Clientes
        clientes_list = []
        for i in range(10):
            cliente = ClienteEstetica.objects.create(
                nombre=f'Cliente {i}',
                apellido=f'Apellido {i}',
                email=f'cliente{i}@example.com',
                telefono=f'12345678{i}',
                fecha_registro=date.today(),
                preferencias_servicio='Ninguna',
                fecha_nacimiento=date(1990, 1, 1),
                historial_alergias='Ninguna'
            )
            clientes_list.append(cliente)

        # Create Profesionales
        profesionales_list = []
        profesionales_nombres = ['Ana', 'Maria', 'Sofia']
        for nombre in profesionales_nombres:
            profesional = ProfesionalEstetica.objects.create(
                nombre=nombre,
                apellido='Gomez',
                especialidad='Esteticista',
                email=f'{nombre.lower()}@example.com',
                telefono='1122334455',
                fecha_contratacion=date.today(),
                salario_base=2000.00,
                comision_porcentaje=10.00,
                horario_trabajo='L-V 9-18'
            )
            profesionales_list.append(profesional)

        # Create Servicios
        servicios_list = []
        servicios_data = [
            {'nombre_servicio': 'Manicura', 'descripcion': 'Cuidado de manos y uñas', 'precio': 20.00, 'duracion_minutos': 45},
            {'nombre_servicio': 'Pedicura', 'descripcion': 'Cuidado de pies y uñas', 'precio': 25.00, 'duracion_minutos': 60},
            {'nombre_servicio': 'Peluqueria', 'descripcion': 'Corte y peinado', 'precio': 30.00, 'duracion_minutos': 90},
            {'nombre_servicio': 'Depilacion', 'descripcion': 'Depilación con cera', 'precio': 15.00, 'duracion_minutos': 30}
        ]
        for data in servicios_data:
            servicio = ServicioEstetica.objects.create(**data)
            servicios_list.append(servicio)

        # Create Productos
        productos_list = []
        productos_data = [
            {'nombre_producto': 'Esmalte', 'descripcion': 'Esmalte de uñas', 'precio_venta': 5.00, 'stock': 100, 'id_proveedor': 1, 'marca': 'MarcaA', 'tipo_producto': 'Cosmético', 'fecha_vencimiento': date(2025, 12, 31), 'codigo_barra': '123450'},
            {'nombre_producto': 'Crema', 'descripcion': 'Crema hidratante', 'precio_venta': 10.00, 'stock': 50, 'id_proveedor': 1, 'marca': 'MarcaB', 'tipo_producto': 'Cuidado Piel', 'fecha_vencimiento': date(2025, 12, 31), 'codigo_barra': '678901'},
            {'nombre_producto': 'Shampoo', 'descripcion': 'Shampoo para cabello', 'precio_venta': 12.00, 'stock': 30, 'id_proveedor': 2, 'marca': 'MarcaC', 'tipo_producto': 'Cuidado Cabello', 'fecha_vencimiento': date(2025, 12, 31), 'codigo_barra': '112232'},
            {'nombre_producto': 'Acondicionador', 'descripcion': 'Acondicionador para cabello', 'precio_venta': 12.00, 'stock': 30, 'id_proveedor': 2, 'marca': 'MarcaC', 'tipo_producto': 'Cuidado Cabello', 'fecha_vencimiento': date(2025, 12, 31), 'codigo_barra': '445563'}
        ]
        for data in productos_data:
            producto = ProductoVenta.objects.create(**data)
            productos_list.append(producto)

        # Create Citas
        citas_list = []
        for i in range(20):
            cliente = random.choice(clientes_list)
            servicio = random.choice(servicios_list)
            profesional = random.choice(profesionales_list)
            d = datetime.now() + timedelta(days=random.randint(1, 30))
            cita = CitaEstetica.objects.create(
                id_cliente=cliente,
                id_servicio=servicio,
                id_profesional=profesional,
                fecha_cita=d.date(),
                hora_cita=d.time(),
                estado_cita=random.choice(['agendada', 'completada', 'cancelada']),
                comentarios_cliente='Sin comentarios',
                precio_final_cita=servicio.precio,
                duracion_real_minutos=servicio.duracion_minutos
            )
            citas_list.append(cita)

        # Create Ventas and DetalleVentas
        for i in range(15):
            cliente = random.choice(clientes_list)
            profesional = random.choice(profesionales_list)
            venta = VentaProducto.objects.create(
                id_cliente=cliente,
                id_profesional_asociado=profesional,
                fecha_venta=datetime.now() - timedelta(days=random.randint(0, 30)),
                total_venta=0,  # Se calculará después
                metodo_pago=random.choice(['efectivo', 'tarjeta', 'transferencia']),
                factura_emitida=random.choice([True, False]),
                estado_venta='completada'
            )
            
            total_venta = 0
            num_detalles = random.randint(1, 4)
            for j in range(num_detalles):
                producto = random.choice(productos_list)
                cantidad = random.randint(1, 3)
                subtotal = cantidad * producto.precio_venta
                detalle = DetalleVentaProducto.objects.create(
                    id_venta=venta,
                    id_producto_venta=producto,
                    id_cita_asociada=random.choice(citas_list),
                    cantidad=cantidad,
                    precio_unitario_venta=producto.precio_venta,
                    subtotal=subtotal,
                    iva_aplicado = subtotal * 0.21
                )
                total_venta += subtotal

            venta.total_venta = total_venta
            venta.save()


        self.stdout.write(self.style.SUCCESS('Successfully populated the database with clients, professionals, services, products, appointments, and sales.'))
