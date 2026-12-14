"""Configurações da aplicação (lidas de variáveis de ambiente)."""
import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "estoque_pit2"),
    "charset": "utf8mb4",
}

SECRET_KEY = os.getenv("SECRET_KEY", "troque-esta-chave-em-producao")
