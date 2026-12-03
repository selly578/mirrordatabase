class DBRouter:
    def db_for_read(self,model,**kwrgs):
        if model._meta.managed is False:
            return "backup"
        return "default"
    def db_for_write(self,model,**kwrgs):
        if model._meta.managed is False:
            return None
        return "default"

    def allow_migrate(self, db, app_label, model_name=None, **hints):

        # Jangan pernah migrate database backup
        if db == "backup":
            return False

        # Model unmanaged tidak boleh dibuat
        if hints.get("model") is not None:
            if hints["model"]._meta.managed is False:
                return False

        return db == "default"