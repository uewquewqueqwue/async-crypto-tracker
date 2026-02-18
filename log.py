import logging


class ColoredFormatter(logging.Formatter):
    """Colored logging formatter"""

    OUTPUT_FORMAT = "\u001b[36m%(asctime)s\u001b[0m {0} %(message)s \u001b[0m"

    FORMATS = {
        logging.DEBUG: OUTPUT_FORMAT.format(""),
        logging.INFO: OUTPUT_FORMAT.format("\u001b[34m"),
        logging.WARNING: OUTPUT_FORMAT.format("\u001b[33m"),
        logging.ERROR: OUTPUT_FORMAT.format("\u001b[31;1m"),
        logging.CRITICAL: OUTPUT_FORMAT.format("\u001b[31m"),
        # logging.SUCCESS: OUTPUT_FORMAT.format("\u001b[32m"),
    }

    def format(self, record):
        log_fmt = self.FORMATS[record.levelno]
        formatter = logging.Formatter(log_fmt, datefmt="%H:%M:%S")
        return formatter.format(record)


logger = logging.getLogger("ATK")
logger.setLevel(logging.DEBUG)

ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

ch.setFormatter(ColoredFormatter())

logger.addHandler(ch)
