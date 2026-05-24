from typing import List
from sqlmodel import Field, Relationship, SQLModel
from models.Game import Game

class Franchise(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    games: List["Game"] = Relationship(back_populates="franchise")