import pytest
from app import errors


def test_error_hierarchy_and_instantiation():
    assert issubclass(errors.AuthError, errors.AppError)
    assert issubclass(errors.ValidationError, errors.AppError)
    assert issubclass(errors.RepositoryError, errors.AppError)

    with pytest.raises(errors.AuthError):
        raise errors.AuthError("auth failed")

    with pytest.raises(errors.ValidationError):
        raise errors.ValidationError("invalid")

    with pytest.raises(errors.RepositoryError):
        raise errors.RepositoryError("repo")
