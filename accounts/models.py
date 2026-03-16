from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15 , blank=True)
    image = models.ImageField(upload_to='profile_images', blank=True, null=True)
    reset_password_token = models.CharField(max_length=50, blank=True, null=True, default="")
    reset_password_expires = models.DateTimeField(blank=True, null=True)
    # favorites: store user's favorite menu items (sandwiches)
    favorites = models.ManyToManyField('menu.Menu', blank=True, related_name='favorited_by')


    def __str__(self):
        return self.user.username
    
    def get_profile_image(self):
        """Return profile image URL or default image path."""
        if self.image:
            return self.image.url
        return '/static/img/user/default-avatar.png'

    def is_favorite(self, menu_item):
        """Return True if given Menu instance is in user's favorites."""
        if not menu_item:
            return False
        return self.favorites.filter(pk=getattr(menu_item, 'pk', menu_item)).exists()

    def toggle_favorite(self, menu_item):
        """Toggle favorite for given Menu instance. Returns True if now favorited, False if removed."""
        # accept either Menu instance or id
        menu_pk = getattr(menu_item, 'pk', menu_item)
        if self.favorites.filter(pk=menu_pk).exists():
            self.favorites.remove(menu_pk)
            return False
        else:
            self.favorites.add(menu_pk)
            return True
    

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        instance.profile.save()


def get_profile_image(self):
    if self.image:
        return self.image.url
    return '/static/img/user/default-avatar.png'
