from alembic import context
from sqlalchemy import create_engine

from central_t20.config import Settings
from central_t20.models import Base

engine = create_engine(Settings().database_url)
with engine.connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
