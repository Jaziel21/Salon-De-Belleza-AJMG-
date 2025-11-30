from django.urls import path
from . import views

urlpatterns = [
    # URL para el panel de administraciÃ³n principal
    path('', views.panel_admin, name='panel_admin_root'),
    path('panel/', views.panel_admin, name='panel_admin'),

    # URLs para el modelo Cliente
    path('clientes/', views.ver_clientes, name='ver_clientes'),
    path('clientes/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('clientes/actualizar/<int:cliente_id>/', views.actualizar_cliente, name='actualizar_cliente'),
    path('clientes/actualizar/guardar/<int:cliente_id>/', views.realizar_actualizacion_cliente, name='realizar_actualizacion_cliente'),
    path('clientes/borrar/<int:cliente_id>/', views.borrar_cliente, name='borrar_cliente'),

    # URLs para el modelo Servicio
    path('servicios/', views.servicios, name='servicios'),
    path('servicios/agregar/', views.agregar_servicio, name='agregar_servicio'),
    path('servicios/actualizar/<int:servicio_id>/', views.actualizar_servicio, name='actualizar_servicio'),
    path('servicios/actualizar/guardar/<int:servicio_id>/', views.realizar_actualizacion_servicio, name='realizar_actualizacion_servicio'),
    path('servicios/borrar/<int:servicio_id>/', views.borrar_servicio, name='borrar_servicio'),

    # URLs para el modelo Profesional
    path('profesionales/', views.profesionales, name='profesionales'),
    path('profesionales/agregar/', views.agregar_profesional, name='agregar_profesional'),
    path('profesionales/actualizar/<int:profesional_id>/', views.actualizar_profesional, name='actualizar_profesional'),
    path('profesionales/actualizar/guardar/<int:profesional_id>/', views.realizar_actualizacion_profesional, name='realizar_actualizacion_profesional'),
    path('profesionales/borrar/<int:profesional_id>/', views.borrar_profesional, name='borrar_profesional'),

    # URLs para el modelo Cita
    path('citas/', views.citas, name='citas'),
    path('citas/agregar/', views.agregar_cita, name='agregar_cita'),
    path('citas/actualizar/<int:cita_id>/', views.actualizar_cita, name='actualizar_cita'),
    path('citas/actualizar/guardar/<int:cita_id>/', views.realizar_actualizacion_cita, name='realizar_actualizacion_cita'),
    path('citas/borrar/<int:cita_id>/', views.borrar_cita, name='borrar_cita'),

    # URLs para Productos, Ventas y Detalles de Venta
    path('productos/', views.productos, name='productos'),
    path('productos/agregar/', views.agregar_producto, name='agregar_producto'),
    path('productos/actualizar/<int:producto_id>/', views.actualizar_producto, name='actualizar_producto'),
    path('productos/borrar/<int:producto_id>/', views.borrar_producto, name='borrar_producto'),
    path('ventas/', views.ventas, name='ventas'),
    path('ventas/agregar/', views.agregar_venta, name='agregar_venta'),
    path('ventas/actualizar/<int:venta_id>/', views.actualizar_venta, name='actualizar_venta'),
    path('ventas/borrar/<int:venta_id>/', views.borrar_venta, name='borrar_venta'),
    path('detalles_venta/<int:venta_id>/', views.detalles_venta, name='detalles_venta'),

    # API endpoints
    path('api/profesionales_por_servicio/<int:servicio_id>/', views.profesionales_por_servicio, name='profesionales_por_servicio'),
]
