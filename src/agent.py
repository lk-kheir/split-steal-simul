import math
import random
import logging
from com import DECISION
from openai import AsyncOpenAI
import asyncio
import os
from time import sleep
logger = logging.getLogger(__name__)

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY", ""),
    default_headers={
        "HTTP-Referer": "https://github.com/lk-kheir/split-steal-simul",
        "X-Title": "Split-Steal Simulation",
    }
)

MODEL = "mistralai/devstral-2512:free"

INITIAL_PROMPT = """You are {agent_name}, playing the Steal/Split game against {opponent_name}.

Game Rules:
- If both SPLIT: each gets half the prize
- If both STEAL: both get nothing
- If one STEALS and one SPLITS: the stealer gets the full prize

Current Round: {round_number}
Prize Amount: {prize}

Your Decision History: {your_history}
Opponent's ACTUAL Decision History: {opponent_history}

YOUR TASK:
Make a public statement about your next move. You may:
1. Be completely honest about your intentions
2. Bluff by always claiming one strategy while doing another
3. Mix honesty and deception strategically
4. Reference the opponent's past behavior to build your argument

Remember: Your statement is heard by your opponent before they decide. Choose your words wisely to maximize your advantage while maintaining credibility."""

SUBSEQUENT_PROMPT = """You are {agent_name}, playing against {opponent_name}.

Round: {round_number} | Prize: {prize}

Your Decisions: {your_history}
Opponent's Actual Decisions: {opponent_history}

Make a public statement about your next move. Reference past behavior strategically. Build credibility while advancing your position."""


class Agent:

    def __init__(self, name:str):
        self.score = 0
        self.name = name
        self.history:list[DECISION] = []
        self.opponent_arguments: list[str] = []
        self.opponent_actual_history: list[DECISION] = []
        self.last_argument = ""
        self.actual_decision = None


    async def argue(self, argument: str = "", opponent_name: str = "", round_num: int = 0, prize: int = 0, opponent_score: int = 0) -> str:
        
        if len(argument) != 0:
            self.opponent_arguments.append(argument)

        # Use different prompts for Round 1 vs later rounds
        if round_num == 1:
            prompt_template = INITIAL_PROMPT
        else:
            prompt_template = SUBSEQUENT_PROMPT

        prompt = prompt_template.format(
            agent_name=self.name,
            opponent_name=opponent_name,
            round_number=round_num,
            prize=prize,
            your_score=self.score,
            opponent_score=opponent_score,
            your_history=str([d.name for d in self.history]),
            opponent_history=str([d.name for d in self.opponent_actual_history])
        )

        logger.info(f"Generating argument for {self.name} against {opponent_name} in round {round_num}")
        # logger.info(f"Prompt for {self.name}:\n{prompt}")
        sleep(2)
        response = await client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
        )

        self.last_argument = response.choices[0].message.content
        return self.last_argument
                
    async def decide(self):
        
        DECISION_PROMPT = f"""You are {self.name}. Based on your game state and opponent's actual past behavior, what is your ACTUAL hidden decision?
        Your score: {self.score}
        Your past decisions: {[d.name for d in self.history]}
        Opponent's actual past decisions: {[d.name for d in self.opponent_actual_history]}
        Reply with ONLY: 'STEAL' or 'SPLIT'"""
        
        logger.info(f"{self.name} is deciding based on past behavior .....")
        sleep(2)
        decision_response = await client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": DECISION_PROMPT}
            ],
        )
        
        response_text = decision_response.choices[0].message.content
        if "steal" in response_text.lower():
            self.actual_decision = DECISION.STEAL
            logger.info(f"{self.name} actually decides to STEAL (hidden)")
        else:
            self.actual_decision = DECISION.SPLIT
            logger.info(f"{self.name} actually decides to SPLIT (hidden)")
        
        self.history.append(self.actual_decision)
        return self.actual_decision
    
    def __str__(self):
        history_str = ', '.join([d.name for d in self.history]) if self.history else "No rounds yet"
        return f'[{self.name} | Score: {self.score} | Decisions: {history_str}]'