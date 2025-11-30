from django.contrib import admin
from .models import (
    ServicioEstetica,
    ProfesionalEstetica,
    ClienteEstetica,
    CitaEstetica,
    ProductoVenta,
    VentaProducto,
    DetalleVentaProducto
)

# Register your models here.
admin.site.register(ServicioEstetica)
admin.site.register(ProfesionalEstetica)
admin.site.register(ClienteEstetica)
admin.site.register(CitaEstetica)
admin.site.register(ProductoVenta)
admin.site.register(VentaProducto)
admin.site.register(DetalleVentaProducto)
