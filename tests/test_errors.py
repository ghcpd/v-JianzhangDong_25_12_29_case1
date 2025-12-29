import unittest
from app.errors import AppError, AuthError, ValidationError, RepositoryError

class TestErrors(unittest.TestCase):

    def test_app_error(self):
        with self.assertRaises(AppError):
            raise AppError("test")

    def test_auth_error(self):
        with self.assertRaises(AuthError):
            raise AuthError("test")

    def test_validation_error(self):
        with self.assertRaises(ValidationError):
            raise ValidationError("test")

    def test_repository_error(self):
        with self.assertRaises(RepositoryError):
            raise RepositoryError("test")