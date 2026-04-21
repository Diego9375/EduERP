# landing/registry.py
class ERPRegistry:
    _apps = []

    @classmethod
    def register_app(cls, app_config):
        """Permite que rrhh, contabilidad, etc., se inscriban."""
        cls._apps.append(app_config)

    @classmethod
    def get_registered_apps(cls):
        return cls._apps