from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.urls import reverse
from main_app.models import User


@receiver(post_save, sender=User)
def user_update(sender, instance, *args, **kwargs):
    if not instance.is_verified:
        verification_url = (
            'http://localhost:8000'
            + reverse('verify', kwargs={'uuid': str(instance.verification_uuid)})
        )
        send_mail(
            subject='Verify your account',
            message=f'Follow this link to verify your account: {verification_url}',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[instance.email],
            fail_silently=False,
        )
