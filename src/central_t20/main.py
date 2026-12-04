import asyncio
import logging
import sys

import discord
from discord import app_commands
from sqlalchemy import text
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from central_t20.bot.personagem import Personagem
from central_t20.config import Settings

log = logging.getLogger(__name__)


class CentralBot(discord.Client):
    def __init__(self, settings: Settings):
        super().__init__(intents=discord.Intents.default())
        self.settings = settings
        self.engine = create_async_engine(settings.database_url, pool_pre_ping=True)
        self.sessions = async_sessionmaker(self.engine, expire_on_commit=False)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=self.settings.discord_test_guild_id)
        self.tree.add_command(Personagem(self.sessions), guild=guild)

        @self.tree.command(name="status", description="Estado do bot e do banco", guild=guild)
        async def status(interaction: discord.Interaction):
            await interaction.response.defer(ephemeral=True)
            try:
                async with asyncio.timeout(5):
                    async with self.engine.connect() as conn:
                        await conn.execute(text("SELECT 1"))
                db = "ok"
            except Exception:
                log.exception("Banco indisponível")
                db = "indisponível"
            await interaction.followup.send(f"Bot: ok\nBanco: {db}", ephemeral=True)

        await self.tree.sync(guild=guild)

    async def close(self):
        await super().close()
        await self.engine.dispose()


def main():
    settings = Settings()
    if not settings.discord_bot_token:
        sys.exit("Preencha DISCORD_BOT_TOKEN no arquivo .env")
    # O psycopg assíncrono não funciona com o loop padrão do Windows.
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    CentralBot(settings).run(settings.discord_bot_token, root_logger=True)


if __name__ == "__main__":
    main()
