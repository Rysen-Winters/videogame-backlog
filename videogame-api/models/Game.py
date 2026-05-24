from typing import Optional
from sqlmodel import Field, Relationship, SQLModel
from Status import Status
from Franchise import Franchise

class Game(SQLModel, table=True):
   id: int | None = Field(default=None, primary_key=True)
   title: str = Field(index=True)
   franchise_id: int = Field(default=None, foreign_key="franchise.id")
   franchise: Optional[Franchise] = Relationship(back_populates="games")
   status: Status = Field(default=Status.pending)
   platform: Optional[str] = Field(default=None)
   rating: Optional[float] = Field(default = None, ge=0.1, le=10.0)
   time_played_hours: Optional[float] = Field(default=0.0)