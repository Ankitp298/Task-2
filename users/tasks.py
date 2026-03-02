from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from .models import User


import logging

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=2)
def send_welcome_email(self, user_id, token):
    try:
        logger.info(f"Sending email to user {user_id}")
        logger.info(f"Token is {token}")
    except Exception as e:
        logger.error("Error sending welcome email", exc_info=True)
        self.retry(exc=e)

@shared_task
def deactivate_inactive_users():
    threshold = timezone.now() - timedelta(days=30)

    users = User.objects.filter(
        last_login__lt=threshold,
        is_active=True
    )

    count = users.update(is_active=False)

    logger.info(f"{count} users deactivated")

    return count