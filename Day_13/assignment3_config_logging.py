import logging
import os
import re
from dotenv import load_dotenv
load_dotenv()
level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(level=level, format="%(levelname)s: %(message)s")
log = logging.getLogger("toolkit")
pattern = re.compile(r"^T-\d{4}$")
def is_valid_id(value): return pattern.match(value) is not None
def find_ids(text): return re.findall(r"T-\\d{4}", text)
def hide_ids(text): return re.sub(r"T-\\d{4}", "T-****", text)
log.info("Valid: %s", is_valid_id("T-1234"))
log.info("Found: %s", find_ids("T-1234 and T-5678"))
log.info("Hidden: %s", hide_ids("T-1234 passed"))
try:
    int("abc")
except ValueError:
    log.exception("Conversion failed")
log.info("Program finished")
