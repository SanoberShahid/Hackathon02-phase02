from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    NEON_DB_URL: str = "postgresql://neondb_owner:npg_u1VNC0HQoFbz@ep-patient-butterfly-a7ca6qnu-pooler.ap-southeast-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    BETTER_AUTH_SECRET: str = "E9szQiUOkKTjnKg8MhDqbGYcbhCYuCqq"
    BETTER_AUTH_URL: str = "http://localhost:3000/"
    SECRET_KEY: str = "E9szQiUOkKTjnKg8MhDqbGYcbhCYuCqq"  # In production, use a strong secret
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"

    @property
    def DATABASE_URL(self) -> str:
        return self.NEON_DB_URL


settings = Settings()