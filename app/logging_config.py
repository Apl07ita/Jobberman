import logging
import logging.config
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,

    'formatters':{
        'standard': {
            'format': ("%(asctime)s | %(levelname)s | %(name)s | %(message)s"),
        },
    },

    'handlers': {
        'console':{
            'class': 'logging.StreamHandler',
            'level': 'INFO',
            'formatter': 'standard',
        },
        'file': {
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': str(LOG_DIR/ 'app.log'),
            'maxBytes': 5_000_000,
            'backupCount': 3,
            'encoding': 'utf-8',
            'level': 'DEBUG',
            'formatter': 'standard',
        },
    },

    'root': {
        'level': 'DEBUG',
        'handlers': ['console', 'file'],

    },
}


def setup_logging():
    logging.config.dictConfig(LOGGING_CONFIG)