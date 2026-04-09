import os
import logging

def get_output_dir():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base_dir, "static", "outputs")
    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def setup_logger():
    logger = logging.getLogger("EmpathyEngine")
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        sh = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        sh.setFormatter(formatter)
        logger.addHandler(sh)
    return logger

logger = setup_logger()
