from collections.abc import Generator

from services.models import app_flask

def get_db_context() -> Generator[None, None, None]:
    with app_flask.app_context():
        yield
