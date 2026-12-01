
import logging

logger = logging.getLogger("AppLogger")
logger.setLevel(logging.DEBUG)

console = logging.StreamHandler()
file = logging.FileHandler("app.log", mode="w")

console.setLevel(logging.INFO)
file.setLevel(logging.DEBUG)

console.setFormatter(logging.Formatter("%(levelname)s - %(message)s"))
file.setFormatter(logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
))

logger.addHandler(console)
logger.addHandler(file)

logger.debug("This is a DEBUG message")
logger.info("This is an INFO message")
logger.warning("This is a WARNING message")
logger.error("This is an ERROR message")
logger.critical("This is a CRITICAL message")

try:
    result = 10 / 0
except ZeroDivisionError:
    logger.exception("Division failed")
