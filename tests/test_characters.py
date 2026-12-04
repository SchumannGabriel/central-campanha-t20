import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from central_t20.config import Settings
from central_t20.services.characters import (
    ValidationError,
    list_characters,
    register_character,
)

# Os testes usam um discord_id reservado e apagam só os próprios registros.
TEST_ID = -1


@pytest.fixture
async def sessions():
    engine = create_async_engine(Settings().database_url)
    maker = async_sessionmaker(engine, expire_on_commit=False)
    yield maker
    async with maker.begin() as s:
        await s.execute(text(
            "DELETE FROM characters WHERE owner_user_id IN "
            "(SELECT id FROM users WHERE discord_id = '-1')"
        ))
        await s.execute(text("DELETE FROM users WHERE discord_id = '-1'"))
    await engine.dispose()


async def register(sessions, **changes):
    data = dict(discord_id=TEST_ID, display_name="Teste", name="Arton",
                ancestry="Humano", class_name="Guerreiro")
    return await register_character(sessions, **(data | changes))


async def test_registra_e_lista(sessions):
    await register(sessions)
    await register(sessions, name="Segundo", sheet_url="https://exemplo.com/ficha")
    assert [c.name for c in await list_characters(sessions, TEST_ID)] == ["Arton", "Segundo"]


@pytest.mark.parametrize("changes", [{"name": "   "}, {"sheet_url": "javascript:alert(1)"}])
async def test_rejeita_dados_invalidos(sessions, changes):
    with pytest.raises(ValidationError):
        await register(sessions, **changes)
    assert await list_characters(sessions, TEST_ID) == []
