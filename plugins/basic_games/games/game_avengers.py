from pathlib import Path

from ..basic_features.basic_save_game_info import BasicGameSaveGame
from ..basic_game import BasicGame


class AvengersGame(BasicGame):
    Name = "Marvel's Avengers Support Plugin"
    Author = "zerger324"
    Version = "1.0.0"
    GameName = "Marvel's Avengers"
    GameShortName = "marvelsavengers"
    GameSteamId = 997070
    GameBinary = "Avengers.exe"
    GameDataPath = ""
    GameDocumentsDirectory = "%DOCUMENTS%/Marvel's Avengers"
    GameSavesDirectory = "%GAME_DOCUMENTS%"
    GameSaveExtension = "dat"

    def listSaves(self, folder):
        # Steam separates accounts into subdirectories. Skip profile data.
        return [
            BasicGameSaveGame(path)
            for path in Path(folder.absolutePath()).rglob("save*.dat")
            if path.is_file()
        ]
