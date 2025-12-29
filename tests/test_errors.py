import unittest
from app.errors import AppError, AuthError, ValidationError, RepositoryError


class TestErrors(unittest.TestCase):

    def test_error_hierarchy(self):
        self.assertTrue(issubclass(AuthError, AppError))
        self.assertTrue(issubclass(ValidationError, AppError))
        self.assertTrue(issubclass(RepositoryError, AppError))

    def test_can_raise_and_catch(self):
        with self.assertRaises(AppError):
            raise AuthError("auth failed")
