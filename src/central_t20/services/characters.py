from urllib.parse import urlparse

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from central_t20.models import Character, User


class ValidationError(Exception):
    """Erro com mensagem que pode ser mostrada ao jogador."""


def _required(value: str, field: str) -> str:
    value = " ".join(value.split())
    if not 2 <= len(value) <= 60:
        raise ValidationError(f"{field} deve ter entre 2 e 60 caracteres.")
    return value


def _sheet_url(value: str) -> str | None:
    value = value.strip()
    if not value:
        return None
    parsed = urlparse(value)
    if parsed.scheme not in ("http", "https") or not parsed.netloc or " " in value:
        raise ValidationError("O link da ficha deve começar com http:// ou https://.")
    return value


async def register_character(
    sessions: async_sessionmaker[AsyncSession],
    *,
    discord_id: int,
    display_name: str,
    name: str,
    ancestry: str,
    class_name: str,
    sheet_url: str = "",
) -> Character:
    data = dict(
        name=_required(name, "Nome"),
        ancestry=_required(ancestry, "Raça"),
        class_name=_required(class_name, "Classe"),
        sheet_url=_sheet_url(sheet_url),
    )
    async with sessions.begin() as session:
        stmt = insert(User).values(discord_id=str(discord_id), display_name=display_name)
        stmt = stmt.on_conflict_do_update(
            index_elements=[User.discord_id], set_={"display_name": display_name}
        ).returning(User.id)
        user_id = (await session.execute(stmt)).scalar_one()
        character = Character(owner_user_id=user_id, **data)
        session.add(character)
    return character


async def list_characters(
    sessions: async_sessionmaker[AsyncSession], discord_id: int
) -> list[Character]:
    async with sessions() as session:
        stmt = (
            select(Character)
            .join(User, User.id == Character.owner_user_id)
            .where(User.discord_id == str(discord_id))
            .order_by(Character.created_at)
        )
        return list(await session.scalars(stmt))
