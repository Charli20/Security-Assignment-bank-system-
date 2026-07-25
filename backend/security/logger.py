import logging
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)


# ==========================================
# Access Logger
# ==========================================

access_logger = logging.getLogger("access")

access_handler = logging.FileHandler(
    os.path.join(LOG_DIR, "access.log")
)

access_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s - %(message)s"
    )
)

access_logger.setLevel(logging.INFO)

access_logger.addHandler(access_handler)


# ==========================================
# Security Logger
# ==========================================

security_logger = logging.getLogger("security")

security_handler = logging.FileHandler(
    os.path.join(LOG_DIR, "security.log")
)

security_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s - %(message)s"
    )
)

security_logger.setLevel(logging.INFO)

security_logger.addHandler(security_handler)


def log_request(method, url, ip, status):

    access_logger.info(
        f"{method} | {url} | IP:{ip} | STATUS:{status}"
    )


def log_security(message):

    security_logger.warning(message)