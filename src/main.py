from simulation import Simulation
import logging
import asyncio

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',  # Added log level
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("simulation.log", mode="w"),
    ],
)

logger = logging.getLogger(__name__)

def main():
    logger.info("Starting main execution")

    simul = Simulation()
    asyncio.run(simul.run_simulation())
    simul.save_sumlation()

if __name__ == "__main__":
   main()



