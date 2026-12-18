# 🌍 Mundo Perfeito — AI Experience Técnico

Projeto desenvolvido para o **AI Experience Técnico** (1EMFB / zHOPz): uma aplicação **Flask + OpenAI** que transforma a descrição de um "mundo perfeito" em uma **imagem fotorrealista** (DALL·E 3) e em um **áudio personalizado** com o nome do visitante (TTS). Também inclui as páginas da narrativa **"Bella and the Book"**, versão anterior do projeto.

## ✨ Funcionalidades

### Fluxo "Mundo Perfeito" (front-end)
1. `index.html` — tela de boas-vindas do gerador de mundos perfeitos.
2. `pergunta_nome.html` — toca o áudio fixo *"Qual é o seu nome?"* e pede o nome do usuário.
3. `mundo_perfeito.html` — toca o áudio personalizado com o nome e recebe a descrição do mundo perfeito.
4. `resultado.html` — exibe a visão digitada e a imagem gerada pela IA.

### Back-end Flask (`app.py`)
| Rota | Método | Descrição |
| ---- | ------ | --------- |
| `/` | GET | Serve `index_copy.html` |
| `/pg2.html` … `/pg7.html`, `/final.html` | GET | Páginas da narrativa "Bella and the Book" |
| `/imagem/<filename>` | GET | Serve um arquivo de `imagens/` |
| `/audio/<filename>` | GET | Serve um arquivo de `audios/` |
| `/audio_pergunta` | GET | Serve o áudio fixo `audios/audio_pergunta_nome.mp3` |
| `/audio_personalizado/<nome>` | GET | Gera (se ainda não existir) e serve o áudio TTS `"Olá, {nome}, como você imagina o mundo perfeito?"` (OpenAI `tts-1`, voz `alloy`) |
| `/imagens` | GET | Lista as imagens `.png` salvas em `imagens/` |
| `/gerar` | POST | Recebe `{ "nome": "...", "pg3": "..." }`, enriquece o prompt com `gpt-4o-mini`, gera a imagem com `dall-e-3` (1024×1024, `b64_json`), salva em `imagens/<uuid>.png` e retorna `{ nome, pg3, imagem_url }` |

### Script auxiliar
- `gerar_audio_personalizado.py` — script de linha de comando que pergunta um nome e salva o áudio TTS correspondente em `audios/`.

## 🛠️ Tecnologias

- Python 3 + Flask + Flask-CORS
- SDK oficial da OpenAI (`openai`): modelos `gpt-4o-mini` (texto), `dall-e-3` (imagem) e `tts-1` (áudio)
- HTML5, CSS3 e JavaScript (Fetch API, `URLSearchParams`, `<audio>`)

## 📁 Estrutura

```text
app.py                          # Aplicação Flask e rotas da API
config.py                       # NÃO versionado — suas chaves da OpenAI (veja abaixo)
config.example.py               # Modelo de configuração (copie para config.py)
gerar_audio_personalizado.py    # Script CLI para gerar áudio personalizado
requirements.txt                # Dependências Python do projeto
index.html                      # Início do fluxo "Mundo Perfeito"
pergunta_nome.html              # Pergunta o nome (com áudio fixo)
mundo_perfeito.html             # Descrição do mundo perfeito + chamada POST /gerar
resultado.html                  # Resultado com imagem e áudio
index_copy.html, pg2..pg7.html, final.html, style.css   # Páginas da narrativa "Bella and the Book"
audios/                         # Áudios fixos e gerados
imagens/                        # Imagens geradas
```

## 🔐 Configuração das chaves da OpenAI

As chaves **não são versionadas**. Crie o seu arquivo de configuração local:

```bash
copy config.example.py config.py     # Windows
cp config.example.py config.py       # Linux / macOS
```

Depois edite `config.py` com a sua chave:

```python
import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sua-chave-aqui")
OPENAI_ORGANIZATION = os.getenv("OPENAI_ORGANIZATION", "")
```

> ⚠️ **Importante:** a chave que estava na pasta original do OneDrive ficou exposta em texto puro. Gere uma nova chave no painel da OpenAI, revogue a antiga e nunca faça commit do arquivo `config.py`.

## ▶️ Como executar

Pré-requisitos: Python 3 instalado e uma chave válida da OpenAI.

```bash
# criar e ativar o ambiente virtual
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux / macOS

# instalar dependências
pip install -r requirements.txt

# configurar a chave (config.py)
copy config.example.py config.py

# executar
python app.py
```

Acesse em: <http://127.0.0.1:5000>

## 📝 Observações conhecidas

- O `app.py` serve `index_copy.html` na rota `/`, enquanto o fluxo mais recente do front-end começa em `index.html`; não há rotas explícitas para `/pergunta_nome.html`, `/mundo_perfeito.html` e `/resultado.html`.
- A rota `/gerar` lê o campo `pg3` do JSON, mas `mundo_perfeito.html` envia o campo `mundo_perfeito`. Para integrar os dois lados, ajuste um deles (por exemplo, aceitar `data.get("mundo_perfeito") or data.get("pg3")` no back-end) ou sirva as páginas estáticas por outro servidor.
- O código foi mantido como no original, exceto pela remoção das chaves de API (`config.py` substituído por `config.example.py`), inclusão de `requirements.txt`/`.gitignore` e exclusão de artefatos locais (`.venv/`, `.git/` aninhado, `__pycache__/`, pastas duplicadas).
