"""
Configuración de la aplicación Clínica.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Configuración básica de la app Django 'clinica'.
"""

from django.apps import AppConfig


class ClinicaConfig(AppConfig):
    """Configuración de la aplicación Clínica."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'clinica'
    verbose_name = 'Gestión de Clínica'
