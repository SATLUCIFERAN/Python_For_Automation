
import logging
import colorlog
import random

# 1. Set up a colored logger. This is the key step!
# We define what format and colors each log level should have.
handler = colorlog.StreamHandler()
handler.setFormatter(colorlog.ColoredFormatter(
    '%(log_color)s%(asctime)s - %(levelname)s - %(message)s',
    log_colors={
        'DEBUG': 'cyan',
        'INFO': 'green',
        'WARNING': 'yellow',
        'ERROR': 'red',
        'CRITICAL': 'bold_red',
    }
))

# 2. Get the root logger and add our new handler.
logger = logging.getLogger()
logger.addHandler(handler)
logger.setLevel(logging.INFO) # We'll start with INFO level to see messages.

print("Starting the workflow...")

# 3. Simulate a workflow and log at different levels.
logger.info("Bot started successfully. Checking for new tasks.")

# Use a random number to simulate a warning or error.
if random.choice([True, False]):
    logger.warning("No new tasks found. Proceeding with backup routine.")
else:
    logger.info("Found 3 new tasks to process.")
    
# Simulate an error with a 1 in 5 chance.
if random.randint(1, 5) == 1:
    logger.error("Failed to connect to the server! Aborting task.")
else:
    logger.info("Tasks processed successfully. All good.")
    
# Always log the final status.
logger.critical("Critical issue: Disk space is full!")
logger.info("Workflow completed.")