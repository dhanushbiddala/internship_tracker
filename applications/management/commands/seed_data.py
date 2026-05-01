import random
from django.core.management.base import BaseCommand
from django.db import transaction
from applications.models import Company, Position, Location, Season, Status, WorkMode, Application

class Command(BaseCommand):
    help = 'Randomly generate 50 applications as seed data'

    @transaction.atomic
    def handle(self, *args, **kwargs):
        Application.objects.all().delete()
        Company.objects.all().delete()
        Position.objects.all().delete()
        Location.objects.all().delete()
        Season.objects.all().delete()
        Status.objects.all().delete()
        WorkMode.objects.all().delete()

        company_opts = ['Meta', 'Google', 'Apple', 'Amazon', 'Netflix', 'Nvidia', 'Oracle', 'LinkedIn', 'Microsoft', 'Tesla']
        position_opts = ['Software Engineer', 'Machine Learning Engineer', 'Data Engineer', 'Data Scientist', 'Project Manager']
        location_opts = [('San Francisco', 'CA'), ('Seattle', 'WA'), ('Austin', 'TX'), ('New York', 'NY'), ('Indianapolis', 'IN'), ('Chicago', 'IL'), ('Atlanta', 'GA'), ('Remote', 'Remote')]
        season_opts = ['Fall 2025', 'Spring 2026', 'Summer 2026']
        status_opts = ['Applied', 'OA', 'First Round', 'Second Round', 'Team Matching', 'Accepted', 'Rejected']
        work_mode_opts = ['On-site', 'Hybrid', 'Remote']

        companies = {}
        for opt in company_opts:
            companies[opt] = Company.objects.get_or_create(name = opt)[0]

        positions = {}
        for opt in position_opts:
            positions[opt] = Position.objects.get_or_create(position = opt)[0]

        locations = {}
        for city, state in location_opts:
            locations[(city, state)] = Location.objects.get_or_create(city = city, state = state)[0]

        seasons = {}
        for opt in season_opts:
            seasons[opt] = Season.objects.get_or_create(season = opt)[0]

        statuses = {}
        for opt in status_opts:
            statuses[opt] = Status.objects.get_or_create(status = opt)[0]

        work_modes = {}
        for opt in work_mode_opts:
            work_modes[opt] = WorkMode.objects.get_or_create(mode = opt)[0]

        for i in range(50):
            work_mode = random.choice(work_mode_opts)
            if work_mode == 'Remote':
                location = ('Remote', 'Remote')
            else:
                location = random.choice(location_opts[:-1])

            Application.objects.create(
                company=companies[random.choice(company_opts)],
                position=positions[random.choice(position_opts)],
                location=locations[location],
                season=seasons[random.choice(season_opts)],
                status=statuses[random.choice(status_opts)],
                mode=work_modes[work_mode]
            )

        self.stdout.write(self.style.SUCCESS('Seed data loaded'))
