import uuid

from app.modules.auth.repositories.auth_repository import AuthRepository
from app.modules.auth.services.auth_service import AuthService


def test_get_user_gives_the_user_of_an_id_and_none_for_an_unknown_one(db, make_user):  # U8b2a Step 4
    user = make_user(email="owner@example.com")
    service = AuthService(AuthRepository(db))

    assert service.get_user(user.id) == user
    assert service.get_user(uuid.uuid7()) is None
