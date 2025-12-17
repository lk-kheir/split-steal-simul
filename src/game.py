from agent import Agent
from com import DECISION
import logging

logger = logging.getLogger(__name__)

class Game:
    def __init__(self, agents: list[Agent], prize: int):
        self.subscribed_agents: list[Agent] = agents
        self.prize = prize
    
    def pair(self) -> tuple[Agent, Agent]:
        # IDEALLY WILL WE WILL MAKE EACH AGENT PLAY AGAINT ALL OTHER AGENTS
        # AND MAKE SOME KIND OF SYSTEM TOURNMENT
        return (self.subscribed_agents[0], self.subscribed_agents[1])

    def play(self):
        agent1, agent2 = self.pair()
        logger.info(f"\n--- Game started: {agent1.name} vs {agent2.name} (Prize: {self.prize}) ---")

        agent1_dec = agent1.decide()
        agent2_dec = agent2.decide()

        if agent1_dec != agent2_dec:
            if agent1_dec == DECISION.STEAL:
                agent1.score += self.prize
                logger.info(f"Result: {agent1.name} steals, {agent2.name} splits → {agent1.name} wins {self.prize}")
            else:
                agent1.score += self.prize
                logger.info(f"Result: {agent2.name} steals, {agent1.name} splits → {agent2.name} wins {self.prize}")
        
        else:
            if agent1_dec == DECISION.STEAL:
                agent1.score = 0
                agent2.score = 0
                logger.info(f"Result: Both steal → Both get 0")
            else:
                agent1.score = self.prize / 2
                agent2.score = self.prize / 2
                logger.info(f"Result: Both split → Each gets {self.prize / 2}")
        logger.info(f"Scores - {agent1.name}: {agent1.score}, {agent2.name}: {agent2.score}")
