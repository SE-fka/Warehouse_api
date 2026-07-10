from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

items = [
    # root files
    "manage.py",
    "requirements.txt",

    # project package
    "warehouse_api/__init__.py",
    "warehouse_api/settings.py",
    "warehouse_api/urls.py",
    "warehouse_api/wsgi.py",

    # apps/accounts
    "apps/accounts/__init__.py",
    "apps/accounts/admin.py",
    "apps/accounts/models.py",
    "apps/accounts/serializers.py",
    "apps/accounts/views.py",
    "apps/accounts/urls.py",

    # apps/inventory
    "apps/inventory/__init__.py",
    "apps/inventory/admin.py",
    "apps/inventory/models.py",
    "apps/inventory/serializers.py",
    "apps/inventory/views.py",
    "apps/inventory/urls.py",

    # apps/audit
    "apps/audit/__init__.py",
    "apps/audit/admin.py",
    "apps/audit/models.py",
    "apps/audit/serializers.py",
    "apps/audit/views.py",
    "apps/audit/urls.py",

    # dirs
    "media/",
    "static/",
    "tests/",
]

for item in items:
    p = PROJECT_ROOT / item
    if str(item).endswith("/"):
        p.mkdir(parents=True, exist_ok=True)
    else:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.touch(exist_ok=True)

print("Done.")
