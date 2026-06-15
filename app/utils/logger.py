import logging
import os

# =====================================================
# CREATE LOG DIRECTORY
# =====================================================

os.makedirs("logs", exist_ok=True)

# =====================================================
# LOGGER CONFIGURATION
# =====================================================

logger = logging.getLogger("dataops")

logger.setLevel(logging.INFO)

# Prevent duplicate handlers
if not logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    # ---------------- FILE HANDLER ----------------

    file_handler = logging.FileHandler(
        "logs/pipeline.log"
    )

    file_handler.setFormatter(formatter)

    # ---------------- CONSOLE HANDLER ----------------

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    # ---------------- REGISTER ----------------

    logger.addHandler(file_handler)

    logger.addHandler(console_handler)