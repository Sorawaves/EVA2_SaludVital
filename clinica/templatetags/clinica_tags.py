"""
Template tags personalizados para la aplicación Clínica.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Definir filtros personalizados para templates, especialmente
          para obtener atributos dinámicamente en templates genéricos.
"""

from django import template

register = template.Library()


@register.filter(name='getattr')
def get_attribute(obj, attr_name):
    """
    Obtiene un atributo de un objeto dinámicamente.
    
    Uso en template:
    {{ object|getattr:"nombre_campo" }}
    
    Args:
        obj: Objeto del cual obtener el atributo
        attr_name: Nombre del atributo (string)
    
    Returns:
        Valor del atributo o None si no existe
    """
    try:
        # Intentar obtener el atributo
        value = getattr(obj, attr_name, None)
        
        # Si es un método, llamarlo
        if callable(value):
            return value()
        
        return value
    except (AttributeError, TypeError):
        return None


@register.filter(name='get_field_value')
def get_field_value(obj, field_name):
    """
    Obtiene el valor de un campo de un modelo.
    Útil para templates genéricos que manejan diferentes modelos.
    
    Args:
        obj: Instancia del modelo
        field_name: Nombre del campo
    
    Returns:
        Valor del campo formateado
    """
    if not obj or not field_name:
        return '-'
    
    try:
        value = getattr(obj, field_name)
        
        # Si es None o cadena vacía
        if value is None or value == '':
            return '-'
        
        # Si es un objeto relacionado (FK), obtener su representación
        if hasattr(value, '__str__'):
            return str(value)
        
        return value
    except AttributeError:
        return '-'


@register.filter(name='verbose_name')
def get_verbose_name(obj, field_name):
    """
    Obtiene el verbose_name de un campo del modelo.
    
    Args:
        obj: Instancia del modelo
        field_name: Nombre del campo
    
    Returns:
        Verbose name del campo
    """
    try:
        field = obj._meta.get_field(field_name)
        return field.verbose_name.title()
    except:
        return field_name.replace('_', ' ').title()
