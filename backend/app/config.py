from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GENUKA_API_URL: str = "https://api-staging.genuka.com"
    GENUKA_CLIENT_ID: str
    GENUKA_CLIENT_SECRET: str
    GENUKA_REDIRECT_URI: str = "http://localhost:3000/"
    USE_MOCK_GENUKA: bool = False

    # Database
    DATABASE_URL: str = "sqlite:///./smartkyc.db"

    # Security
    SECRET_KEY: str = "your-secret-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()
