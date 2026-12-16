import logging


def log_config(name, level=logging.DEBUG, log_file='sever.log' ):
    # Create a custom logger
    logger = logging.getLogger(name)
    # Configure the custom logger
    logger.setLevel(logging.DEBUG)
    file_handler = logging.FileHandler(log_file)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    return logger