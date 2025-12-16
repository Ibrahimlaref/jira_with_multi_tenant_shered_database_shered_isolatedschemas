# tenant_context_manage.py
#!/usr/bin/env python
import os
import sys
from django.db import connection

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "jira_mvp.settings")
    
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed?"
        ) from exc
    
    args = sys.argv
    schema = args[1]
    
    # Set the schema before running command
    with connection.cursor() as cursor:
        cursor.execute(f"SET search_path to {schema}")
    
    # Remove schema argument and run command
    del args[1]
    execute_from_command_line(args)