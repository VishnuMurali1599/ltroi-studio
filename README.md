conda activate D:\2\ltroi-studio\backend\.venv
python -m app.db.test_connection


python -m pip install --force-reinstall --no-deps --no-binary sqlalchemy sqlalchemy
python -m alembic.config --version

python -m alembic.config init alembic


python -m uvicorn app.main:app --reload

python -m tests.test_channel_yoy_service