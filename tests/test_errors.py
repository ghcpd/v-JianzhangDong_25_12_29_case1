import unittest
from app.errors import AppError, AuthError, ValidationError, RepositoryError


class TestAppError(unittest.TestCase):

    def test_app_error_creation(self):
        """Test that AppError can be created and raised."""
        with self.assertRaises(AppError):
            raise AppError("Test error message")

    def test_app_error_message(self):
        """Test that AppError preserves message."""
        message = "Custom error message"
        try:
            raise AppError(message)
        except AppError as e:
            self.assertEqual(str(e), message)


class TestAuthError(unittest.TestCase):

    def test_auth_error_creation(self):
        """Test that AuthError can be created and raised."""
        with self.assertRaises(AuthError):
            raise AuthError("Authentication failed")

    def test_auth_error_is_app_error(self):
        """Test that AuthError is a subclass of AppError."""
        self.assertTrue(issubclass(AuthError, AppError))

    def test_auth_error_inheritance(self):
        """Test that AuthError can be caught as AppError."""
        with self.assertRaises(AppError):
            raise AuthError("Auth error")


class TestValidationError(unittest.TestCase):

    def test_validation_error_creation(self):
        """Test that ValidationError can be created and raised."""
        with self.assertRaises(ValidationError):
            raise ValidationError("Validation failed")

    def test_validation_error_is_app_error(self):
        """Test that ValidationError is a subclass of AppError."""
        self.assertTrue(issubclass(ValidationError, AppError))


class TestRepositoryError(unittest.TestCase):

    def test_repository_error_creation(self):
        """Test that RepositoryError can be created and raised."""
        with self.assertRaises(RepositoryError):
            raise RepositoryError("Repository error")

    def test_repository_error_is_app_error(self):
        """Test that RepositoryError is a subclass of AppError."""
        self.assertTrue(issubclass(RepositoryError, AppError))


if __name__ == "__main__":
    unittest.main()
