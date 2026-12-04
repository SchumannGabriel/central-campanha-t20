import logging

import discord
from discord import app_commands

from central_t20.services.characters import (
    ValidationError,
    list_characters,
    register_character,
)

log = logging.getLogger(__name__)


class RegisterModal(discord.ui.Modal, title="Novo personagem"):
    nome = discord.ui.TextInput(label="Nome", min_length=2, max_length=60)
    raca = discord.ui.TextInput(label="Raça", min_length=2, max_length=60)
    classe = discord.ui.TextInput(label="Classe", min_length=2, max_length=60)
    ficha = discord.ui.TextInput(label="Link da ficha (opcional)", required=False, max_length=300)

    def __init__(self, sessions):
        super().__init__()
        self.sessions = sessions

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        try:
            character = await register_character(
                self.sessions,
                discord_id=interaction.user.id,
                display_name=interaction.user.display_name,
                name=self.nome.value,
                ancestry=self.raca.value,
                class_name=self.classe.value,
                sheet_url=self.ficha.value,
            )
        except ValidationError as error:
            await interaction.followup.send(str(error), ephemeral=True)
            return
        await interaction.followup.send(
            f"Personagem **{discord.utils.escape_markdown(character.name)}** registrado.",
            ephemeral=True,
        )

    async def on_error(self, interaction: discord.Interaction, error: Exception):
        log.exception("Falha no cadastro", exc_info=error)
        message = "Não consegui salvar agora. Tente novamente em instantes."
        if interaction.response.is_done():
            await interaction.followup.send(message, ephemeral=True)
        else:
            await interaction.response.send_message(message, ephemeral=True)


class Personagem(app_commands.Group):
    def __init__(self, sessions):
        super().__init__(name="personagem", description="Seus personagens")
        self.sessions = sessions

    @app_commands.command(description="Registrar um novo personagem")
    async def registrar(self, interaction: discord.Interaction):
        await interaction.response.send_modal(RegisterModal(self.sessions))

    @app_commands.command(description="Listar seus personagens")
    async def meus(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        characters = await list_characters(self.sessions, interaction.user.id)
        if not characters:
            await interaction.followup.send(
                "Você ainda não tem personagens. Use /personagem registrar.", ephemeral=True
            )
            return
        esc = discord.utils.escape_markdown
        lines = [
            f"**{esc(c.name)}**: {esc(c.ancestry)}, {esc(c.class_name)}, nível {c.level} ({c.status})"
            + (f"\n<{c.sheet_url}>" if c.sheet_url else "")
            for c in characters
        ]
        # O Discord limita cada mensagem a 2000 caracteres.
        block = ""
        for line in lines:
            if block and len(block) + len(line) + 1 > 2000:
                await interaction.followup.send(block, ephemeral=True)
                block = ""
            block = f"{block}\n{line}" if block else line
        await interaction.followup.send(block, ephemeral=True)
