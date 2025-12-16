# tenants/middleware.py
from django.db import connection
from .utils import set_tenant_schema_for_request

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        schema = set_tenant_schema_for_request(request)
        
        # Store schema in request for later use
        request.tenant_schema = schema
        
        response = self.get_response(request)
        
        # Reset to public schema after request
        with connection.cursor() as cursor:
            cursor.execute("SET search_path to public")
        
        return response