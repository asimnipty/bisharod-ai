from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Bisharod AI"
    version: str = "0.1.0"
    description: str = "Agentic advisory marketplace — connecting seekers with expert advisors"
    debug: bool = True
    ollama_url: str = "http://localhost:11434"
    google_api_key: str = ""

    class Config:
        env_file = ".env"

settings = Settings()