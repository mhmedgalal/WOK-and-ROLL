from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """Create or update Profile whenever a User is saved.

    Using get_or_create makes this idempotent and safe if migrations or
    prior database state missed creating the profile.
    """
    if created:
        Profile.objects.get_or_create(user=instance)
    else:
        # Ensure profile exists and save it (avoid DoesNotExist)
        profile, _ = Profile.objects.get_or_create(user=instance)
        profile.save()
