from simulation import Simulation
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting main execution")

    simul = Simulation()
    simul.run_simulation()

if __name__ == "__main__":
   main()



