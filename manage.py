#!/usr/bin/env python
"""
Django's command-line utility for administrative tasks.

Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Script principal para ejecutar comandos administrativos de Django.
"""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'salud_vital.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
