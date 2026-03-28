from celery import shared_task
import time

@shared_task(bind=True, max_retries=3)
def send_welcome_email(self, email_address):
    try:
        print(f"Starting heavy background job for {email_address}...")
        time.sleep(10)
        return f"Welcome email sent to {email_address}"
    except Exception as exc:
        # Exponential backoff: if it fails, retry in 2, 4, 8 minutes...
        raise self.retry(exc=exc, countdown=2 ** self.request.retries)