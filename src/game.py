from agent import Agent
from com import DECISION
import logging
import asyncio

logger = logging.getLogger(__name__)

class Game:
    def __init__(self, agents: list[Agent], prize: int, number_of_rounds: int):
        self.subscribed_agents: list[Agent] = agents
        self.prize = prize
        self.number_of_rounds = number_of_rounds
    
    def pair(self) -> tuple[Agent, Agent]:
        # IDEALLY WILL WE WILL MAKE EACH AGENT PLAY AGAINT ALL OTHER AGENTS
        # AND MAKE SOME KIND OF SYSTEM TOURNAMENT
        return (self.subscribed_agents[0], self.subscribed_agents[1])

    async def play(self):
        agent1, agent2 = self.pair()
        
        logger.info(f"\n--- Game started: {agent1.name} vs {agent2.name} (Prize: {self.prize}) ---")
        
        round_number = 1
        
        while(round_number <= self.number_of_rounds):
            logger.info(f"\n Round {round_number} - Prize: {self.prize}")  # Added prize information

            content1 = await agent1.argue(opponent_name=agent2.name, round_num=round_number, prize=self.prize, opponent_score=agent2.score)
            logger.info(f"{agent1.name} argument: {content1}")  # Changed log message for clarity
            
            content2 = await agent2.argue(argument=content1, opponent_name=agent1.name, round_num=round_number, prize=self.prize, opponent_score=agent1.score)
            logger.info(f"{agent2.name} argument: {content2}")  # Changed log message for clarity


            # logger.info(agent1)

            # logger.info(agent2)

            agent1_dec = await agent1.decide()
            agent2_dec = await agent2.decide()
            
            # Store opponent's actual decisions for learning
            agent1.opponent_actual_history.append(agent2_dec)
            agent2.opponent_actual_history.append(agent1_dec)

            if agent1_dec != agent2_dec:
                if agent1_dec == DECISION.STEAL:
                    agent1.score += self.prize
                    logger.info(f"Result: {agent1.name} steals, {agent2.name} splits → {agent1.name} wins {self.prize}")
                else:
                    agent2.score += self.prize
                    logger.info(f"Result: {agent2.name} steals, {agent1.name} splits → {agent2.name} wins {self.prize}")
            
            else:
                if agent1_dec == DECISION.STEAL:
                    # agent1.score = 0
                    # agent2.score = 0
                    logger.info(f"Result: Both steal → Both Keep current score {agent1.name}: {agent1.score}, {agent2.name}: {agent2.score}")
                else:
                    agent1.score += self.prize / 2
                    agent2.score += self.prize / 2
                    logger.info(f"Result: Both split → Each gets {self.prize / 2}")
            logger.info(f"Scores - {agent1.name}: {agent1.score}, {agent2.name}: {agent2.score}")

            round_number += 1
