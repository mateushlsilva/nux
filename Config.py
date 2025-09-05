from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MAX_TOKENS: int = 500
    TEMPERATURE: float = 0.7
    STOP: str = "<|endoftext|>"
    N_CTX: int = 512
    MODEL: str = "./models/Phi-3-mini-128k-instruct.Q4_K_S.gguf"
    
    class Config:
        env_file = ".env"

settings = Settings()