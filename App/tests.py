from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User


class AuthTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_signup_success(self):
        resp = self.client.post(reverse('login'), {
            'action': 'signup',
            'username': 'newuser',
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com',
            'password1': 'strong-password-123',
            'password2': 'strong-password-123'
        }, follow=True)
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(User.objects.filter(username='newuser').exists())
        # should be redirected to profile and show profile info
        self.assertContains(resp, 'Test User')
        self.assertContains(resp, 'test@example.com')

    def test_signup_password_mismatch(self):
        resp = self.client.post(reverse('login'), {
            'action': 'signup',
            'username': 'user2',
            'password1': 'pw1',
            'password2': 'pw2'
        })
        self.assertEqual(resp.status_code, 200)
        # user should not be created and form should contain password error
        self.assertFalse(User.objects.filter(username='user2').exists())
        self.assertContains(resp, 'The two password fields didn')
