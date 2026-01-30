from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database settings
    database_url: str = Field(default=..., alias="DATABASE_URL")
    db_echo: bool = Field(default=False, alias="DB_ECHO")

    # JWT Configuration (from Spec 1)
    better_auth_secret: str = Field(default=..., alias="BETTER_AUTH_SECRET")
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(default=15, alias="ACCESS_TOKEN_EXPIRE_MINUTES")

    # Environment
    environment: str = Field(default="development", alias="ENVIRONMENT")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        populate_by_name = True

# Create a singleton instance
settings = Settings()

# Validate settings on import
def validate_required_vars():
    """Validate that required environment variables are set"""
    if not settings.database_url:
        raise ValueError("DATABASE_URL must be set in environment variables")

    if not settings.better_auth_secret or settings.better_auth_secret == "":
        raise ValueError("BETTER_AUTH_SECRET must be set in environment variables")

    # Ensure the secret key is sufficiently long for security
    if len(settings.better_auth_secret) < 32:
        print("WARNING: BETTER_AUTH_SECRET should be at least 32 characters long for security")

try:
    validate_required_vars()
except ValueError as e:
    print(f"Configuration Error: {e}")
    raise