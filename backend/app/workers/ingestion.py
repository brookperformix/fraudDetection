from __future__ import annotations

import logging
import time

from app.core.config import settings
from app.core.orchestration import IngestionWorkerOrchestration

logger = logging.getLogger("app.workers.ingestion")


def run_forever() -> None:
    orchestrator = IngestionWorkerOrchestration()
    poll_interval = max(settings.ingestion_poll_interval_seconds, 1)

    logger.info("Ingestion worker started (poll interval=%ss)", poll_interval)
    while True:
        try:
            processed = orchestrator.process_next_job()
            if not processed:
                time.sleep(poll_interval)
        except Exception:  # noqa: BLE001
            logger.exception("Ingestion worker loop failed; sleeping before retry.")
            time.sleep(poll_interval)


if __name__ == "__main__":
    run_forever()
