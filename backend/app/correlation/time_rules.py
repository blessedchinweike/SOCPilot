from datetime import timedelta

from app.models.alert import Alert
from app.models.timeline import TimelineEvent


def within_time_window(
    alerts: list[Alert],
    minutes: int = 5,
) -> bool:
    """
    Returns True if all alerts occurred within the
    specified time window.
    """

    if len(alerts) < 2:
        return True

    timestamps = sorted(alert.timestamp for alert in alerts)

    return (timestamps[-1] - timestamps[0]) <= timedelta(minutes=minutes)