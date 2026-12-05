from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from faker import Faker

class Command(BaseCommand):
    help = 'Puebla la base de datos con usuarios aleatorios y campos personalizados'

    def add_arguments(self, parser):
        # Permite definir cuántos usuarios crear desde la terminal
        parser.add_argument('total', type=int, help='Número de usuarios a crear')

    def handle(self, *args, **kwargs):
        total = kwargs['total']
        fake = Faker(['es_ES'])
        User = get_user_model()
        
        usuarios_creados = 0
        self.stdout.write(self.style.NOTICE(f'Generando {total} usuarios...'))

        for _ in range(total):
            username = fake.unique.user_name()
            
            if not User.objects.filter(username=username).exists():
                # create_user manejará los campos nativos y los personalizados que agregaste
                User.objects.create_user(
                    username=username,
                    email=fake.unique.email(),
                    password='PasswordPrueba123',
                    first_name=fake.first_name(),
                    last_name=fake.last_name(),
                    # 👇 Agrega aquí tus campos personalizados con datos de Faker                                
                    rol=fake.random_element(elements=('acudiente', 'docente', 'coordinador', 'estudiante')),  # Ejemplo de campo personalizado
                )
                usuarios_creados += 1

        self.stdout.write(self.style.SUCCESS(f'¡Éxito! Se guardaron {usuarios_creados} usuarios permanentemente.'))
