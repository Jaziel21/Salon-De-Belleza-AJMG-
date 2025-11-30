from django import forms
from .models import (
    CitaEstetica, 
    ClienteEstetica, 
    ProfesionalEstetica, 
    ServicioEstetica,
    ProductoVenta,
    VentaProducto
)

class CitaEsteticaForm(forms.ModelForm):
    id_cliente = forms.ModelChoiceField(
        queryset=ClienteEstetica.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'})
    )
    id_profesional = forms.ModelChoiceField(
        queryset=ProfesionalEstetica.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'})
    )
    id_servicio = forms.ModelChoiceField(
        queryset=ServicioEstetica.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'})
    )
    fecha_cita = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'})
    )
    hora_cita = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'})
    )

    class Meta:
        model = CitaEstetica
        fields = ['id_cliente', 'id_profesional', 'id_servicio', 'fecha_cita', 'hora_cita', 'estado_cita', 'comentarios_cliente', 'precio_final_cita', 'duracion_real_minutos']
        widgets = {
            'estado_cita': forms.Select(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'comentarios_cliente': forms.Textarea(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'precio_final_cita': forms.NumberInput(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'duracion_real_minutos': forms.NumberInput(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
        }

class ProductoVentaForm(forms.ModelForm):
    class Meta:
        model = ProductoVenta
        fields = '__all__'
        widgets = {
            'nombre_producto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del Producto', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'DescripciÃ³n', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'precio_venta': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Precio de Venta', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Stock', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'id_proveedor': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'ID Proveedor', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Marca', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'tipo_producto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tipo de Producto', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'fecha_vencimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'codigo_barra': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'CÃ³digo de Barra', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
        }

class VentaForm(forms.ModelForm):
    class Meta:
        model = VentaProducto
        fields = ['id_cliente', 'fecha_venta', 'total_venta', 'metodo_pago', 'factura_emitida', 'id_profesional_asociado']
        widgets = {
            'id_cliente': forms.Select(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'fecha_venta': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'total_venta': forms.NumberInput(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'metodo_pago': forms.Select(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
            'factura_emitida': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'id_profesional_asociado': forms.Select(attrs={'class': 'form-control', 'style': 'background-color: #2c2c2c; color: #e0e0e0; border-color: #444;'}),
        }
