class GameError(Exception):
    pass

class InvalidGamePhaseError(GameError):
    pass

class GameSessionNotFoundError(GameError):
    pass