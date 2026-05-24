from enum import Enum

class Status(str, Enum):
    pending = "Pendiente"
    playing = "Jugando"
    finished = "Terminado"
    abandoned = "Abandonado"