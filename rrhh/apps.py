# rrhh/apps.py
from django.apps import AppConfig

class RrhhConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'rrhh'
    verbose_name = 'Recursos Humanos'

    def ready(self):
        from landing.registry import ERPRegistry
        ERPRegistry.register_app({
            'name': self.verbose_name,
            'icon': 'users-icon.png',
            'url_name': 'rrhh:index',
            'order': 1
        })
