from django.test import TestCase
from django.contrib.auth import get_user_model
from faker import Faker



User = get_user_model()
class BulkUserTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        fake = Faker(['es_ES'])
        cls.usuarios_creados = []
        
        # Generamos 15 usuarios únicos de golpe
        for _ in range(15):
            username = fake.unique.user_name()  # .unique asegura que no se repitan
            user = User.objects.create_user(
                username=username,
                email=fake.unique.email(),
                password='password_de_prueba',
                first_name=fake.first_name(),
                last_name=fake.last_name()
            )
            cls.usuarios_creados.append(user)

    def test_conteo_usuarios(self):
        # Verifica que los 15 usuarios existan en la base de datos de pruebas
        self.assertEqual(User.objects.count(), 15)

    def test_primer_usuario_tiene_datos(self):
        primer_usuario = self.usuarios_creados[0]
        self.assertTrue(primer_usuario.email)
