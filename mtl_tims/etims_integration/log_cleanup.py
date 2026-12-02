"""Remove log files older than LOG_RETENTION_DAYS from the bench and site log folders.

Rotated copies (etims.log.1, frappe.log.7 ...) are deleted. Live files (etims.log,
worker.log ...) are emptied instead of deleted, because running processes keep them
open: deleting them would lose new log lines and not free disk space until a restart.
"""

import os
import re
import time

import frappe
from frappe.utils import get_bench_path

LOG_RETENTION_DAYS = 2
ROTATED_LOG = re.compile(r".+\.log\.\d+$")


def clean_old_logs(days: int = LOG_RETENTION_DAYS) -> None:
    cutoff = time.time() - days * 86400
    folders = {
        os.path.join(get_bench_path(), "logs"),
        os.path.abspath(frappe.get_site_path("logs")),
    }

    deleted = emptied = 0
    for folder in folders:
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            path = os.path.join(folder, name)
            try:
                if not os.path.isfile(path) or os.path.getmtime(path) >= cutoff:
                    continue
                if ROTATED_LOG.match(name):
                    os.remove(path)
                    deleted += 1
                elif name.endswith(".log") and os.path.getsize(path):
                    os.truncate(path, 0)
                    emptied += 1
            except OSError:
                # another process rotated or removed it meanwhile; try again next run
                continue

    frappe.logger("etims", allow_site=True).info(
        f"Log cleanup: deleted {deleted} rotated files, emptied {emptied} stale files "
        f"older than {days} days"
    )
