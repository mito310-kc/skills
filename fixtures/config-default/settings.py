"""Runtime flags."""

import os

FEATURE_EXPORT = os.environ.get("FEATURE_EXPORT", "false")


def export_enabled() -> bool:
    return FEATURE_EXPORT == "true"
