"""
Tests para el Sistema de Salud Vital.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Tests unitarios para validar modelos y vistas del sistema.
          Incluye al menos 1 test por modelo principal.
"""

from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from datetime import date

from .models import (
    Especialidad, Aseguradora, Paciente, Medico,
    ConsultaMedica, Tratamiento, Medicamento, RecetaMedica
)


class EspecialidadModelTest(TestCase):
    """Tests para el modelo Especialidad."""
    
    def setUp(self):
        self.especialidad = Especialidad.objects.create(
            nombre="Cardiología",
            descripcion="Especialidad del corazón"
        )
    
    def test_especialidad_creation(self):
        """Test creación de especialidad."""
        self.assertEqual(self.especialidad.nombre, "Cardiología")
        self.assertIsNotNone(self.especialidad.id)
    
    def test_especialidad_str(self):
        """Test método __str__."""
        self.assertEqual(str(self.especialidad), "Cardiología")


class AseguradoraModelTest(TestCase):
    """Tests para el modelo Aseguradora."""
    
    def setUp(self):
        self.aseguradora = Aseguradora.objects.create(
            nombre="FONASA",
            telefono="+56 2 2575 4000",
            direccion="Monjitas 675, Santiago"
        )
    
    def test_aseguradora_creation(self):
        """Test creación de aseguradora."""
        self.assertEqual(self.aseguradora.nombre, "FONASA")
        self.assertIsNotNone(self.aseguradora.id)
    
    def test_aseguradora_str(self):
        """Test método __str__."""
        self.assertEqual(str(self.aseguradora), "FONASA")


class PacienteModelTest(TestCase):
    """Tests para el modelo Paciente."""
    
    def setUp(self):
        self.aseguradora = Aseguradora.objects.create(
            nombre="FONASA",
            telefono="+56 2 2575 4000",
            direccion="Monjitas 675, Santiago"
        )
        self.paciente = Paciente.objects.create(
            nombre="Juan Pérez",
            rut="12345678-9",
            fecha_nacimiento=date(1990, 1, 1),
            telefono="+56 9 1234 5678",
            direccion="Calle Falsa 123",
            aseguradora=self.aseguradora
        )
    
    def test_paciente_creation(self):
        """Test creación de paciente."""
        self.assertEqual(self.paciente.nombre, "Juan Pérez")
        self.assertEqual(self.paciente.rut, "12345678-9")
        self.assertEqual(self.paciente.aseguradora, self.aseguradora)
    
    def test_paciente_str(self):
        """Test método __str__."""
        self.assertEqual(str(self.paciente), "Juan Pérez (12345678-9)")


class MedicoModelTest(TestCase):
    """Tests para el modelo Medico."""
    
    def setUp(self):
        self.especialidad = Especialidad.objects.create(
            nombre="Pediatría",
            descripcion="Especialidad infantil"
        )
        self.medico = Medico.objects.create(
            nombre="Dra. María González",
            rut="98765432-1",
            telefono="+56 9 8765 4321",
            especialidad=self.especialidad,
            tipo_contrato="PLANTILLA"
        )
    
    def test_medico_creation(self):
        """Test creación de médico."""
        self.assertEqual(self.medico.nombre, "Dra. María González")
        self.assertEqual(self.medico.tipo_contrato, "PLANTILLA")
        self.assertEqual(self.medico.especialidad, self.especialidad)
    
    def test_medico_str(self):
        """Test método __str__."""
        self.assertIn("Dra. María González", str(self.medico))
        self.assertIn("Pediatría", str(self.medico))


class ConsultaMedicaModelTest(TestCase):
    """Tests para el modelo ConsultaMedica."""
    
    def setUp(self):
        self.aseguradora = Aseguradora.objects.create(
            nombre="FONASA",
            telefono="+56 2 2575 4000",
            direccion="Monjitas 675"
        )
        self.paciente = Paciente.objects.create(
            nombre="Pedro Sánchez",
            rut="11111111-1",
            fecha_nacimiento=date(1985, 5, 15),
            telefono="+56 9 1111 1111",
            direccion="Calle 1",
            aseguradora=self.aseguradora
        )
        self.especialidad = Especialidad.objects.create(
            nombre="Medicina General",
            descripcion="Atención general"
        )
        self.medico = Medico.objects.create(
            nombre="Dr. Carlos Muñoz",
            rut="22222222-2",
            telefono="+56 9 2222 2222",
            especialidad=self.especialidad,
            tipo_contrato="CONTRATO"
        )
        self.consulta = ConsultaMedica.objects.create(
            paciente=self.paciente,
            medico=self.medico,
            fecha_hora=timezone.now(),
            motivo="Dolor de cabeza",
            diagnostico="Cefalea tensional"
        )
    
    def test_consulta_creation(self):
        """Test creación de consulta médica."""
        self.assertEqual(self.consulta.paciente, self.paciente)
        self.assertEqual(self.consulta.medico, self.medico)
        self.assertEqual(self.consulta.motivo, "Dolor de cabeza")
    
    def test_consulta_str(self):
        """Test método __str__."""
        self.assertIn("Pedro Sánchez", str(self.consulta))


class MedicamentoModelTest(TestCase):
    """Tests para el modelo Medicamento."""
    
    def setUp(self):
        self.medicamento = Medicamento.objects.create(
            nombre="Paracetamol 500mg",
            via_administracion="ORAL",
            stock=100
        )
    
    def test_medicamento_creation(self):
        """Test creación de medicamento."""
        self.assertEqual(self.medicamento.nombre, "Paracetamol 500mg")
        self.assertEqual(self.medicamento.via_administracion, "ORAL")
        self.assertEqual(self.medicamento.stock, 100)
    
    def test_medicamento_str(self):
        """Test método __str__."""
        self.assertIn("Paracetamol", str(self.medicamento))


class TratamientoModelTest(TestCase):
    """Tests para el modelo Tratamiento."""
    
    def setUp(self):
        aseguradora = Aseguradora.objects.create(
            nombre="Test Aseguradora",
            telefono="123",
            direccion="Test"
        )
        paciente = Paciente.objects.create(
            nombre="Test Paciente",
            rut="33333333-3",
            fecha_nacimiento=date(1990, 1, 1),
            telefono="123",
            direccion="Test",
            aseguradora=aseguradora
        )
        especialidad = Especialidad.objects.create(
            nombre="Test Especialidad",
            descripcion="Test"
        )
        medico = Medico.objects.create(
            nombre="Test Medico",
            rut="44444444-4",
            telefono="123",
            especialidad=especialidad,
            tipo_contrato="CONTRATO"
        )
        consulta = ConsultaMedica.objects.create(
            paciente=paciente,
            medico=medico,
            fecha_hora=timezone.now(),
            motivo="Test",
            diagnostico="Test"
        )
        self.tratamiento = Tratamiento.objects.create(
            consulta=consulta,
            descripcion="Reposo absoluto",
            duracion_dias=7
        )
    
    def test_tratamiento_creation(self):
        """Test creación de tratamiento."""
        self.assertEqual(self.tratamiento.descripcion, "Reposo absoluto")
        self.assertEqual(self.tratamiento.duracion_dias, 7)


class RecetaMedicaModelTest(TestCase):
    """Tests para el modelo RecetaMedica."""
    
    def setUp(self):
        aseguradora = Aseguradora.objects.create(
            nombre="Test", telefono="123", direccion="Test"
        )
        paciente = Paciente.objects.create(
            nombre="Test", rut="55555555-5", fecha_nacimiento=date(1990, 1, 1),
            telefono="123", direccion="Test", aseguradora=aseguradora
        )
        especialidad = Especialidad.objects.create(nombre="Test", descripcion="Test")
        medico = Medico.objects.create(
            nombre="Test", rut="66666666-6", telefono="123",
            especialidad=especialidad, tipo_contrato="CONTRATO"
        )
        consulta = ConsultaMedica.objects.create(
            paciente=paciente, medico=medico, fecha_hora=timezone.now(),
            motivo="Test", diagnostico="Test"
        )
        medicamento = Medicamento.objects.create(
            nombre="Ibuprofeno", via_administracion="ORAL", stock=50
        )
        self.receta = RecetaMedica.objects.create(
            consulta=consulta,
            medicamento=medicamento,
            dosis="400mg",
            frecuencia="Cada 8 horas",
            duracion=5
        )
    
    def test_receta_creation(self):
        """Test creación de receta médica."""
        self.assertEqual(self.receta.dosis, "400mg")
        self.assertEqual(self.receta.frecuencia, "Cada 8 horas")
        self.assertEqual(self.receta.duracion, 5)


# ========== Tests de Vistas ==========

class ViewsTestCase(TestCase):
    """Tests para las vistas del sistema."""
    
    def setUp(self):
        self.client = Client()
        self.especialidad = Especialidad.objects.create(
            nombre="Test Especialidad",
            descripcion="Test"
        )
    
    def test_home_view(self):
        """Test vista home."""
        response = self.client.get(reverse('clinica:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'clinica/home.html')
    
    def test_especialidad_list_view(self):
        """Test vista lista de especialidades."""
        response = self.client.get(reverse('clinica:especialidad_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Especialidad")
    
    def test_paciente_list_view(self):
        """Test vista lista de pacientes."""
        response = self.client.get(reverse('clinica:paciente_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_medico_list_view(self):
        """Test vista lista de médicos."""
        response = self.client.get(reverse('clinica:medico_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_consulta_list_view(self):
        """Test vista lista de consultas."""
        response = self.client.get(reverse('clinica:consulta_list'))
        self.assertEqual(response.status_code, 200)
