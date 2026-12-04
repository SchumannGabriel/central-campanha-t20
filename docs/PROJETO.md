# Central de Campanha Tormenta20

## Por que este projeto existe
Este é um projeto pessoal, feito para o servidor de Discord de um grupo de amigos que joga
Tormenta20. A ideia é reunir num só lugar o que costuma se perder entre conversas:
quem são os personagens, quanto XP cada um tem, quais missões vão acontecer, quem morreu
e o que já aconteceu no mundo.

O universo é compartilhado: mestres e grupos diferentes podem mudar o mesmo mundo.

## O que queremos fazer
- Cadastro de personagens, com link para a ficha digital
- XP concedido pelos mestres, com histórico
- Missões criadas pelos mestres e inscrição dos jogadores
- Cemitério com os personagens que morreram
- Anúncio de missões pronto para enviar no grupo de WhatsApp
- Biblioteca de lore com os acontecimentos de cada missão
- Um agente de IA que ajude a resumir relatórios e responder sobre a lore

## O que já funciona
| Comando | O que faz |
|---|---|
| `/status` | Mostra se o bot e o banco estão no ar |
| `/personagem registrar` | Abre o formulário de cadastro |
| `/personagem meus` | Lista os seus personagens |

## Próximas etapas
| Etapa | Entrega |
|---|---|
| 1 | Papéis, missões, inscrições e anúncio para WhatsApp |
| 2 | Finalização de missão, XP, mortes e cemitério |
| 3 | Lore, cronologia, permissões e busca |
| 4 | Agente de IA com aprovação do mestre |

## Combinados
- Mestres e administradores decidem o que é oficial no mundo.
- A IA ajuda, mas não dá XP, não mata personagem e não publica lore sem aprovação.
- Segredos de mestre não aparecem para jogadores.
- O envio ao WhatsApp é manual: a API oficial de grupos aceita no máximo 8 participantes
  e exige conta comercial oficial.
- A ficha continua no site externo; o bot guarda só o link.

## Como é feito
Python, discord.py e PostgreSQL. As instruções para rodar estão no [README](../README.md).

## Aviso
Projeto de fãs, sem fins comerciais e sem vínculo oficial com os detentores de Tormenta20.