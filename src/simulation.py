
from game import Game
from agent import Agent
import logging

logger = logging.getLogger(__name__)

class Simulation:

    def __init__(self):
        self.number_of_games = 100
        self.games: list[Game] = []
        self.init_simulation_games()

    def init_simulation_games(self):
        logger.info(f"Initializing {self.number_of_games} games")
        for _ in range(self.number_of_games):
            agents =[Agent("Zineddine"), Agent("Khireddine")]
            game = Game(agents, 1_000_000)
            self.games.append(game)
        logger.info(f"All {self.number_of_games} games initialized")

    
    def run_simulation(self):
        logger.info(f"\n{'='*60}\nStarting simulation with {len(self.games)} games\n{'='*60}")
        for idx, game in enumerate(self.games, 1):
            logger.info(f"\n>>> Running game {idx}/{len(self.games)}")
            game.play()
        logger.info(f"\n{'='*60}\nSimulation completed!\n{'='*60}")