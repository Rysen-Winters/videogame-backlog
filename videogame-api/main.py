from typing import List

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select

from models.Game import Game
from models.Franchise import Franchise
from models.Status import Status
from database import engine, create_db_and_tables, get_session

app = FastAPI(title="What do we game? - API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Endpoints

@app.get("api/franchises", response_model=List[Franchise])
def get_franchises(session: Session = Depends(get_session)):
    return session.exec(select(Franchise)).all()

@app.post("/api/franchises", response_model=Franchise)
def create_franchise(franchise: Franchise, session: Session = Depends(get_session)):
    session.add(franchise)
    session.commit()
    session.refresh(franchise)
    return franchise

@app.get("/api/games", response_model=List[Game])
def get_games(session: Session = Depends(get_session)):
    return session.exec(select(Game)).all()

@app.get("/api/games", response_model=Game)
def create_game(game: Game, session= Session = Depends(get_session)):
    if game.franchise_id:
        db_franchise = session.get(Franchise, game.franchise_id)
        if not db_franchise:
            raise HTTPException(status_code=404, detail="¡Franquicia no encontrada!")
        
    session.add(game)
    session.commit()
    session.refresh(game)
    return game

@app.put("/api/games/{game_id}/status", response_model=Game)
def update_status(game_id: int, new_status: Status, session: Session = Depends(get_session)):
    game = session.get(Game, game_id)
    if not game:
        raise HTTPException(status_code=404, detail="¡Juego no encontrado!")
    game.status = new_status
    session.add(game)
    session.commit()
    session.refresh(game)
    return game
