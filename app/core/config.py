from pydantic import Field
from pydantic_settings import BaseSettings
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """
    database_url: str = Field(
        default="postgresql://postgres:password@localhost:5432/mydb",
        description="Database connection URL"
    )
    postgres_user: str = Field(
        default="postgres",
        description="PostgreSQL username"
    )
    postgres_password: str = Field(
        default="password",
        description="PostgreSQL password"
    )
    postgres_db: str = Field(
        default="mydb",
        description="PostgreSQL database name"
    )
    postgres_port: int = Field(
        default=5432,
        description="PostgreSQL port"
    )
    app_host: str = Field(
        default="0.0.0.0",
        description="FastAPI application host"
    )
    app_port: int = Field(
        default=8000,
        description="FastAPI application port"
    )
    debug: bool = Field(
        default=False,
        description="Enable debug mode"
    )
    openai_api_key: str = Field(
        default="",
        description="OpenAI API key for LLM operations"
    )

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """
    Dependency injection function for FastAPI.
    Returns the global settings instance.
    """
    return settings


def get_database_engine():
    """
    Create and return a SQLAlchemy database engine.
    """
    engine = create_engine(
        settings.database_url,
        pool_size=10,
        pool_pre_ping=True,
        echo=settings.debug
    )
    return engine


if __name__ == '__main__':
    # Display configuration on startup
    print(f"App Configuration:")
    print(f"  Database URL: {settings.database_url}")
    print(f"  PostgreSQL User: {settings.postgres_user}")
    print(f"  PostgreSQL DB: {settings.postgres_db}")
    print(f"  App Host: {settings.app_host}")
    print(f"  App Port: {settings.app_port}")
    print(f"  Debug Mode: {settings.debug}")
    print(f"  OpenAI API Key: {'✓ Set' if settings.openai_api_key else '✗ Not set'}")