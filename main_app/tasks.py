from django.template import Template, Context
from django.urls import reverse
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth import get_user_model
from celery import shared_task


@shared_task
def send_verification_email(user_id):
    UserModel = get_user_model()
    try:
        user = UserModel.objects.get(pk=user_id)
        verify_url = 'http://localhost:8000%s' % reverse(
            'verify', kwargs={'uuid': str(user.verification_uuid)}
        )
        send_mail(
            subject='Verify your account',
            message='Follow this link to verify your account: ' + verify_url,
            from_email=settings.EMAIL_HOST_USER or 'noreply@example.com',
            recipient_list=[user.email],
            fail_silently=False,
        )
    except UserModel.DoesNotExist:
        print("Tried to send verification email to non-existing user '%s'" % user_id)
