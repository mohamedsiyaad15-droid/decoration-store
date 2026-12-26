from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.inventory.models import Branch, Warehouse
from apps.products.models import Category

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed initial data for the ERP system'

    def handle(self, *args, **options):
        # Create superuser
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123',
                first_name='Super',
                last_name='Admin',
                role='super_admin'
            )
            self.stdout.write(
                self.style.SUCCESS(f'Created superuser: {admin.username}')
            )
        else:
            self.stdout.write(
                self.style.WARNING('Superuser already exists')
            )

        # Create branches
        branches_data = [
            {
                'name': 'Main Branch',
                'code': 'BR001',
                'address': '123 Main Street',
                'city': 'New York',
                'country': 'USA',
                'phone': '+1-555-0100',
                'email': 'main@example.com',
                'manager_username': 'admin',
                'opened_date': '2024-01-01'
            },
            {
                'name': 'Downtown Branch',
                'code': 'BR002',
                'address': '456 Downtown Ave',
                'city': 'New York',
                'country': 'USA',
                'phone': '+1-555-0200',
                'email': 'downtown@example.com',
                'manager_username': 'admin',
                'opened_date': '2024-02-01'
            }
        ]

        for branch_data in branches_data:
            branch, created = Branch.objects.get_or_create(
                code=branch_data['code'],
                defaults=branch_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created branch: {branch.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Branch already exists: {branch.name}')
                )

        # Create warehouses
        main_branch = Branch.objects.get(code='BR001')
        downtown_branch = Branch.objects.get(code='BR002')

        warehouses_data = [
            {
                'name': 'Main Warehouse',
                'code': 'WH001',
                'branch': main_branch,
                'address': 'Warehouse District A',
                'capacity': 10000,
                'manager_username': 'admin'
            },
            {
                'name': 'Downtown Warehouse',
                'code': 'WH002',
                'branch': downtown_branch,
                'address': 'Warehouse District B',
                'capacity': 5000,
                'manager_username': 'admin'
            }
        ]

        for warehouse_data in warehouses_data:
            warehouse, created = Warehouse.objects.get_or_create(
                code=warehouse_data['code'],
                defaults=warehouse_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created warehouse: {warehouse.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Warehouse already exists: {warehouse.name}')
                )

        # Seed product categories
        from apps.products.management.commands.seed_categories import Command as SeedCategoriesCommand
        seed_categories = SeedCategoriesCommand()
        seed_categories.handle()

        self.stdout.write(
            self.style.SUCCESS('\nSuccessfully seeded initial data')
        )
