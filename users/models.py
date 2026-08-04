from django.db import models
from django.contrib.auth.models import User
from PIL import Image, UnidentifiedImageError

# Profile model to extend the default User model with additional fields like profile picture and bio
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='default.jpg', upload_to='profile_pics')
    bio = models.TextField(max_length=500, blank=True, default='Bio ഇല്ല ബായീ')

    def __str__(self):
        return f'{self.user.username} Profile'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Not every storage backend exposes a local filesystem path.
        if not self.image or not hasattr(self.image, 'path'):
            return

        try:
            with Image.open(self.image.path) as img:
                if img.height > 300 or img.width > 300:
                    img.thumbnail((300, 300))
                    img.save(self.image.path)
        except (FileNotFoundError, UnidentifiedImageError, OSError):
            # ImageField form validation rejects invalid user uploads. Do not
            # turn a missing legacy image into a profile-update failure.
            return
