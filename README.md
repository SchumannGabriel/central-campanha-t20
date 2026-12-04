# Central de Campanha Tormenta20

Bot de Discord para a mesa de Tormenta20 de um grupo de amigos.
Veja o motivo e o planejamento em [docs/PROJETO.md](docs/PROJETO.md).

Sprint 0: `/status`, `/personagem registrar` e `/personagem meus`.

## 1. Discord
1. Em https://discord.com/developers/applications crie uma aplicação.
2. Na aba **Bot**, gere o token (não compartilhe nem envie ao Git).
3. Em **OAuth2 > URL Generator**, marque `bot` e `applications.commands`, abra a URL
   e convide o bot para um servidor de teste.
4. No Discord, ative o Modo desenvolvedor e copie o ID do servidor.

## 2. Rodar (Python 3.11+ e Docker)
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
cp .env.example .env             # preencha o token e o ID do servidor
docker compose up -d --wait
alembic upgrade head
python -m central_t20.main
```

## 3. Testes
Com o banco no ar e as migrações aplicadas: `pytest`

No Windows, rode os testes pelo WSL: o psycopg assíncrono não usa o loop padrão do Windows.
