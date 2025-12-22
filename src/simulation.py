from game import Game
from agent import Agent
import logging
import asyncio
import json
import os
from datetime import datetime

logger = logging.getLogger(__name__)

class Simulation:

    def __init__(self):
        self.number_of_games = 1
        self.games: list[Game] = []
        self.init_simulation_games()

    def init_simulation_games(self):
        logger.info(f"Initializing {self.number_of_games} game(s)")
        for _ in range(self.number_of_games):
            agents =[Agent("Zineddine"), Agent("Khireddine")]
            game = Game(agents=agents, prize=1000, number_of_rounds=3)
            self.games.append(game)
        logger.info(f"All {self.number_of_games} games initialized")

    
    async def run_simulation(self): 
        logger.info(f"\n{'='*60}\nStarting simulation with {len(self.games)} game(s)\n{'='*60}")
        for idx, game in enumerate(self.games, 1):
            logger.info(f"\n>>> Running game {idx}/{len(self.games)}")
            await game.play()
        logger.info(f"\n{'='*60}\nSimulation completed!\n{'='*60}")

    def save_sumlation(self):
        """Save simulation results to simuls/ directory"""
        
        # Create simuls directory if it doesn't exist
        simuls_dir = "simuls"
        if not os.path.exists(simuls_dir):
            os.makedirs(simuls_dir)
            logger.info(f"Created directory: {simuls_dir}")
        
        # Generate timestamp for unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(simuls_dir, f"simulation_{timestamp}.json")
        
        # Compile results
        results = {
            "timestamp": timestamp,
            "total_games": len(self.games),
            "games": []
        }
        
        for game_idx, game in enumerate(self.games, 1):
            agents = game.subscribed_agents
            agent1, agent2 = agents[0], agents[1]
            
            game_data = {
                "game_number": game_idx,
                "prize": game.prize,
                "rounds": game.number_of_rounds,
                "agents": [
                    {
                        "name": agent1.name,
                        "final_score": agent1.score,
                        "decisions": [d.name for d in agent1.history],
                        "opponent_decisions": [d.name for d in agent1.opponent_actual_history],
                        "arguments": agent1.opponent_arguments  # Their opponent's statements they heard
                    },
                    {
                        "name": agent2.name,
                        "final_score": agent2.score,
                        "decisions": [d.name for d in agent2.history],
                        "opponent_decisions": [d.name for d in agent2.opponent_actual_history],
                        "arguments": agent2.opponent_arguments
                    }
                ],
                "winner": agent1.name if agent1.score > agent2.score else (agent2.name if agent2.score > agent1.score else "TIE")
            }
            
            results["games"].append(game_data)
        
        # Write to JSON file
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2)
        
        logger.info(f"Simulation saved to: {filename}")
        self._print_summary(results)
        
        return filename
    
    def _print_summary(self, results):
        """Print a summary of simulation results"""
        logger.info(f"\n{'='*60}\nSIMULATION SUMMARY\n{'='*60}")
        
        for game in results["games"]:
            logger.info(f"\nGame {game['game_number']}:")
            for agent in game["agents"]:
                logger.info(f"  {agent['name']}: {agent['final_score']} points | Decisions: {agent['decisions']}")
            logger.info(f"  Winner: {game['winner']}")