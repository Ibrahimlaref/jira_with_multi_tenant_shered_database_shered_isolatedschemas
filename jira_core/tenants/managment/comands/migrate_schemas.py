# tenants/management/commands/migrate_schemas.py
from django.core.management.commands.migrate import Command as MigrationCommand
from django.db import connection
from tenants.utils import get_tenants_map

class Command(MigrationCommand):
    help = 'Migrate all tenant schemas'
    
    def handle(self, *args, **options):
        # First migrate the public schema for tenant management
        print("Migrating public schema...")
        super().handle(*args, **options)
        
        # Then migrate each tenant schema
        with connection.cursor() as cursor:
            tenants_map = get_tenants_map()
            
            for subdomain, schema_name in tenants_map.items():
                print(f"\nMigrating schema: {schema_name} (subdomain: {subdomain})")
                
                # Create schema if it doesn't exist
                cursor.execute(f"CREATE SCHEMA IF NOT EXISTS {schema_name}")
                
                # Set search path to tenant schema
                cursor.execute(f"SET search_path to {schema_name}")
                
                # Run migrations for this schema
                super().handle(*args, **options)
        
        print("\nAll schemas migrated successfully!")