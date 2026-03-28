from celery import Celery
import os

def make_celery(app):
    celery = Celery(
        app.import_name,
        broker=app.config['CELERY_BROKER_URL'],
        backend=app.config['RESULT_BACKEND']
    )
    celery.conf.update(app.config)

    celery.conf.update(
        result_backend=app.config['RESULT_BACKEND'],
        broker_url=app.config['CELERY_BROKER_URL'],
        task_ignore_result=False, # Ensure results aren't ignored
        task_track_started=True
    )

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery