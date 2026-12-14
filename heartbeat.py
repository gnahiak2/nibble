import os
import threading
import urllib.request
import logging

logger = logging.getLogger(__name__)


def _beat(url: str, interval: int) -> None:
    """Ping the Uppies push URL every `interval` seconds while the bot runs."""
    stop = threading.Event()
    while not stop.wait(interval):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                resp.read()
        except Exception as exc:  # keep the heartbeat alive through transient errors
            logger.warning(f"heartbeat failed: {exc}")


def start_heartbeat(interval: int = 60) -> None:
    url = os.getenv("UPPIES_PUSH_URL")
    if not url:
        logger.info("UPPIES_PUSH_URL not set, heartbeat disabled")
        return
    threading.Thread(target=_beat, args=(url, interval), daemon=True).start()
