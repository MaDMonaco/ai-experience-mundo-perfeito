# Modelo de configuracao da OpenAI.
# Copie este arquivo para "config.py" e preencha com suas chaves.
# O arquivo config.py esta no .gitignore e NAO deve ser versionado.
import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sua-chave-aqui")
OPENAI_ORGANIZATION = os.getenv("OPENAI_ORGANIZATION", "")
