import pytest
from app.errors import AppError, AuthError, ValidationError, RepositoryError


def test_error_classes_inherit_from_app_error():
    assert issubclass(AuthError, AppError)
    assert issubclass(ValidationError, AppError)
    assert issubclass(RepositoryError, AppError)


def test_can_raise_and_catch_validation_error():
    with pytest.raises(ValidationError):
        raise ValidationError('bad input')
