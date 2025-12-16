# tenants/utils.py
from django.db import connection
from .models import Tenant

def get_tenants_map():
    """Get mapping of subdomains to schema names"""
    return dict(Tenant.objects.filter(is_active=True).values_list('subdomain', 'schema_name'))

def hostname_from_request(request):
    """Extract hostname from request"""
    return request.get_host().split(':')[0].lower()

def tenant_schema_from_request(request):
    """Get tenant schema from request hostname"""
    hostname = hostname_from_request(request)
    subdomain = hostname.split('.')[0]
    tenants_map = get_tenants_map()
    return tenants_map.get(subdomain)

def set_tenant_schema_for_request(request):
    """Set PostgreSQL search_path to tenant schema"""
    schema = tenant_schema_from_request(request)
    if schema:
        with connection.cursor() as cursor:
            cursor.execute(f"SET search_path to {schema}")
        return schema
    return None



