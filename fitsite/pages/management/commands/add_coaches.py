from django.core.management.base import BaseCommand
from pages.models import Coach

class Command(BaseCommand):
    help = 'Add the four coaches to the database'
    
    def handle(self, *args, **options):
        coaches_data = [
            {
                'name': 'Ammad Mir',
                'specialization': 'Strength Training & Bodybuilding',
                'bio': 'Ammad is a certified strength and conditioning specialist with over 8 years of experience in bodybuilding and powerlifting. He specializes in helping clients build muscle mass and increase overall strength.',
                'experience_years': 8,
                'image': 'coaches/ammad_mir.jpg'
            },
            {
                'name': 'Azka Saeed',
                'specialization': 'Yoga & Flexibility Training',
                'bio': 'Azka is a certified yoga instructor with expertise in Hatha and Vinyasa yoga. She focuses on improving flexibility, balance, and mental wellness through mindful movement practices.',
                'experience_years': 6,
                'image': 'coaches/azka_saeed.jpg'
            },
            {
                'name': 'Maryam Saeed',
                'specialization': 'Cardio & Weight Loss',
                'bio': 'Maryam specializes in high-intensity interval training (HIIT) and cardiovascular fitness. She has helped hundreds of clients achieve their weight loss goals through effective cardio programs.',
                'experience_years': 5,
                'image': 'coaches/maryam_saeed.jpg'
            },
            {
                'name': 'Ali Khan',
                'specialization': 'Functional Training & Sports Performance',
                'bio': 'Ali is a former athlete turned fitness coach who specializes in functional movement and sports-specific training. He works with athletes and fitness enthusiasts to improve performance and prevent injuries.',
                'experience_years': 10,
                'image': 'coaches/ali_khan.jpg'
            }
        ]
        
        for coach_data in coaches_data:
            coach, created = Coach.objects.get_or_create(
                name=coach_data['name'],
                defaults=coach_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully added coach: {coach.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Coach {coach.name} already exists')
                )
        
        self.stdout.write(
            self.style.SUCCESS('Finished adding coaches to the database')
        )