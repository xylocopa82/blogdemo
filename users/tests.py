from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from .forms import ProfileUpdateForm


class ProfileTests(TestCase):
    def test_new_users_receive_a_profile(self):
        user = User.objects.create_user(username="member", password="safe-password-123")
        self.assertEqual(user.profile.user, user)

    def test_profile_image_has_a_size_limit(self):
        image = SimpleUploadedFile("large.jpg", b"x" * (5 * 1024 * 1024 + 1), content_type="image/jpeg")
        form = ProfileUpdateForm(data={}, files={"image": image})
        self.assertFalse(form.is_valid())
