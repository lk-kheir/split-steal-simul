import math
import random
import logging
from com import DECISION

logger = logging.getLogger(__name__)

class Agent:
    def __init__(self, name:str):
        self.score = 0
        self.name = name
        self.history:list[DECISION] = []
        # self.profile = Profiler()

    def decide(self):
        rand = random.random()
        if rand > 0.5:
            logger.info(f"{self.name} decided to SPLIT (rand={rand:.3f})")
            return DECISION.SPLIT
        else:
            logger.info(f"{self.name} decided to STEAL (rand={rand:.3f})")
            return DECISION.STEAL
    
    def __str__(self):
        return f'[AGENT {self.name}]'