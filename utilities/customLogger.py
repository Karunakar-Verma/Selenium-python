import logging
import os

def customlogger():

    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)
    # logger.propagate = False


    log_dir = os.path.join(os.path.dirname(__file__), "../Logs")
    os.makedirs(log_dir, exist_ok=True)


    log_file = os.path.join(log_dir, "login.log")

    filehandler = logging.FileHandler(log_file)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    filehandler.setFormatter(formatter)

    if not logger.hasHandlers():
        logger.addHandler(filehandler)


    return logger