from pydantic import BaseModel

class WordCreate(BaseModel):
    word: str
    meaning: str
    example: str

class WordUpdate(BaseModel) :
    word : str | None = None
    meaning: str | None = None
    example: str | None = None