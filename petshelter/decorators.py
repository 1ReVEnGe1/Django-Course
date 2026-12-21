import logging
from functools import wraps


logger = logging.getLogger("petshelter")
logger.addHandler(logging.NullHandler())


def log_operation(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
        except Exception as error:
            logger.error("%s | %s", func.__name__, type(error).__name__)
            raise
        else:
            logger.info("%s | OK", func.__name__)
            return result

    return wrapper
