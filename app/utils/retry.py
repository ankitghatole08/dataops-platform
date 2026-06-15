import time
import logging

logger = logging.getLogger(__name__)

def retry(func, retries=3, delay=2, backoff=2):
    """
    Generic retry utility for API calls or DB operations
    """

    current_delay = delay

    for attempt in range(1, retries + 1):
        try:
            logger.info(f"Attempt {attempt} for function {func.__name__}")
            return func()

        except Exception as e:
            logger.warning(f"Attempt {attempt} failed: {str(e)}")

            if attempt == retries:
                logger.error("Max retries reached. Failing operation.")
                raise

            time.sleep(current_delay)
            current_delay *= backoff