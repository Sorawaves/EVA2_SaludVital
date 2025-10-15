"""
Modelos de datos para el Sistema de Salud Vital.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi
Sección: AP-172-N4
Fecha: Octubre 2025
Propósito: Define los modelos de base de datos para gestión de clínica:
          - Especialidad: Especialidades médicas
          - Aseguradora: Aseguradoras de salud (mejora: tabla adicional)
          - Paciente: Información de pacientes
          - Medico: Información de médicos con especialidad
          - ConsultaMedica: Consultas realizadas
          - Tratamiento: Tratamientos asociados a consultas
          - Medicamento: Catálogo de medicamentos
          - RecetaMedica: Prescripciones médicas

Mejoras implementadas:
1. Uso de CHOICES en campos: tipo_contrato (Medico), via_administracion (Medicamento)
2. Tabla adicional: Aseguradora (relacionada con Paciente)
"""

from django.db import models
from django.core.validators import MinValueValidator
from django.urls import reverse


class Especialidad(models.Model):
    """
    Modelo para las especialidades médicas.
    
    Atributos:
        nombre: Nombre único de la especialidad
        descripcion: Descripción detallada de la especialidad
    """
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre")
    descripcion = models.TextField(verbose_name="Descripción")
    
    class Meta:
        verbose_name = "Especialidad"
        verbose_name_plural = "Especialidades"
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre
    
    def get_absolute_url(self):
        return reverse('clinica:especialidad_detail', kwargs={'pk': self.pk})


class Aseguradora(models.Model):
    """
    Modelo para aseguradoras de salud (MEJORA: tabla adicional).
    
    Atributos:
        nombre: Nombre de la aseguradora
        telefono: Teléfono de contacto
        direccion: Dirección física
    """
    nombre = models.CharField(max_length=150, unique=True, verbose_name="Nombre")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    direccion = models.CharField(max_length=200, verbose_name="Dirección")
    
    class Meta:
        verbose_name = "Aseguradora"
        verbose_name_plural = "Aseguradoras"
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre
    
    def get_absolute_url(self):
        return reverse('clinica:aseguradora_detail', kwargs={'pk': self.pk})


class Paciente(models.Model):
    """
    Modelo para pacientes de la clínica.
    
    Atributos:
        nombre: Nombre completo del paciente
        rut: RUT único del paciente
        fecha_nacimiento: Fecha de nacimiento
        telefono: Teléfono de contacto
        direccion: Dirección del paciente
        aseguradora: Relación FK con Aseguradora
    """
    nombre = models.CharField(max_length=150, verbose_name="Nombre Completo")
    rut = models.CharField(max_length=12, unique=True, verbose_name="RUT")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    direccion = models.CharField(max_length=200, verbose_name="Dirección")
    aseguradora = models.ForeignKey(
        Aseguradora,
        on_delete=models.PROTECT,
        related_name='pacientes',
        verbose_name="Aseguradora"
    )
    
    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.rut})"
    
    def get_absolute_url(self):
        return reverse('clinica:paciente_detail', kwargs={'pk': self.pk})


class Medico(models.Model):
    """
    Modelo para médicos de la clínica.
    
    Atributos:
        nombre: Nombre completo del médico
        rut: RUT único del médico
        telefono: Teléfono de contacto
        especialidad: Relación FK con Especialidad
        tipo_contrato: Tipo de contrato (MEJORA: uso de CHOICES)
    """
    TIPO_CONTRATO_CHOICES = [
        ('PLANTILLA', 'Planta'),
        ('CONTRATO', 'Contrato'),
        ('PART_TIME', 'Part-Time'),
        ('HONORARIOS', 'Honorarios'),
    ]
    
    nombre = models.CharField(max_length=150, verbose_name="Nombre Completo")
    rut = models.CharField(max_length=12, unique=True, verbose_name="RUT")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    especialidad = models.ForeignKey(
        Especialidad,
        on_delete=models.PROTECT,
        related_name='medicos',
        verbose_name="Especialidad"
    )
    tipo_contrato = models.CharField(
        max_length=20,
        choices=TIPO_CONTRATO_CHOICES,
        default='CONTRATO',
        verbose_name="Tipo de Contrato"
    )
    
    class Meta:
        verbose_name = "Médico"
        verbose_name_plural = "Médicos"
        ordering = ['nombre']
    
    def __str__(self):
        return f"Dr(a). {self.nombre} - {self.especialidad}"
    
    def get_absolute_url(self):
        return reverse('clinica:medico_detail', kwargs={'pk': self.pk})


class ConsultaMedica(models.Model):
    """
    Modelo para consultas médicas.
    
    Atributos:
        paciente: Relación FK con Paciente
        medico: Relación FK con Medico
        fecha_hora: Fecha y hora de la consulta
        motivo: Motivo de la consulta
        diagnostico: Diagnóstico realizado (puede estar en blanco)
    """
    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.CASCADE,
        related_name='consultas',
        verbose_name="Paciente"
    )
    medico = models.ForeignKey(
        Medico,
        on_delete=models.PROTECT,
        related_name='consultas',
        verbose_name="Médico"
    )
    fecha_hora = models.DateTimeField(verbose_name="Fecha y Hora")
    motivo = models.TextField(verbose_name="Motivo de Consulta")
    diagnostico = models.TextField(blank=True, verbose_name="Diagnóstico")
    
    class Meta:
        verbose_name = "Consulta Médica"
        verbose_name_plural = "Consultas Médicas"
        ordering = ['-fecha_hora']
    
    def __str__(self):
        return f"Consulta {self.paciente.nombre} - {self.fecha_hora.strftime('%d/%m/%Y')}"
    
    def get_absolute_url(self):
        return reverse('clinica:consulta_detail', kwargs={'pk': self.pk})


class Tratamiento(models.Model):
    """
    Modelo para tratamientos asociados a consultas.
    
    Atributos:
        consulta: Relación FK con ConsultaMedica
        descripcion: Descripción del tratamiento
        duracion_dias: Duración en días del tratamiento
    """
    consulta = models.ForeignKey(
        ConsultaMedica,
        on_delete=models.CASCADE,
        related_name='tratamientos',
        verbose_name="Consulta"
    )
    descripcion = models.TextField(verbose_name="Descripción del Tratamiento")
    duracion_dias = models.IntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="Duración (días)"
    )
    
    class Meta:
        verbose_name = "Tratamiento"
        verbose_name_plural = "Tratamientos"
        ordering = ['consulta']
    
    def __str__(self):
        return f"Tratamiento - {self.consulta.paciente.nombre}"
    
    def get_absolute_url(self):
        return reverse('clinica:tratamiento_detail', kwargs={'pk': self.pk})


class Medicamento(models.Model):
    """
    Modelo para medicamentos disponibles.
    
    Atributos:
        nombre: Nombre del medicamento
        via_administracion: Vía de administración (MEJORA: uso de CHOICES)
        stock: Stock disponible
    """
    VIA_ADMINISTRACION_CHOICES = [
        ('ORAL', 'Oral'),
        ('TOPICA', 'Tópica'),
        ('IV', 'Intravenosa'),
        ('IM', 'Intramuscular'),
        ('SC', 'Subcutánea'),
        ('INHALADA', 'Inhalada'),
    ]
    
    nombre = models.CharField(max_length=150, unique=True, verbose_name="Nombre")
    via_administracion = models.CharField(
        max_length=20,
        choices=VIA_ADMINISTRACION_CHOICES,
        verbose_name="Vía de Administración"
    )
    stock = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name="Stock"
    )
    
    class Meta:
        verbose_name = "Medicamento"
        verbose_name_plural = "Medicamentos"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.get_via_administracion_display()})"
    
    def get_absolute_url(self):
        return reverse('clinica:medicamento_detail', kwargs={'pk': self.pk})


class RecetaMedica(models.Model):
    """
    Modelo para recetas médicas.
    
    Atributos:
        consulta: Relación FK con ConsultaMedica
        medicamento: Relación FK con Medicamento
        dosis: Dosis prescrita
        frecuencia: Frecuencia de administración
        duracion: Duración en días
    """
    consulta = models.ForeignKey(
        ConsultaMedica,
        on_delete=models.CASCADE,
        related_name='recetas',
        verbose_name="Consulta"
    )
    medicamento = models.ForeignKey(
        Medicamento,
        on_delete=models.PROTECT,
        related_name='recetas',
        verbose_name="Medicamento"
    )
    dosis = models.CharField(max_length=100, verbose_name="Dosis")
    frecuencia = models.CharField(max_length=100, verbose_name="Frecuencia")
    duracion = models.IntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="Duración (días)"
    )
    
    class Meta:
        verbose_name = "Receta Médica"
        verbose_name_plural = "Recetas Médicas"
        ordering = ['consulta']
    
    def __str__(self):
        return f"Receta {self.medicamento.nombre} - {self.consulta.paciente.nombre}"
    
    def get_absolute_url(self):
        return reverse('clinica:receta_detail', kwargs={'pk': self.pk})
