from app.types.timeline import TimelineEvent


def get_timeline(incident_id: int):

    return [
        TimelineEvent(
            time="10:14:02",
            event="SSH login failed",
        ),
        TimelineEvent(
            time="10:14:07",
            event="SSH login failed",
        ),
        TimelineEvent(
            time="10:14:12",
            event="SSH login failed",
        ),
        TimelineEvent(
            time="10:14:18",
            event="Correlation Engine grouped alerts",
        ),
        TimelineEvent(
            time="10:14:22",
            event="AI Investigation started",
        ),
        TimelineEvent(
            time="10:14:25",
            event="Incident created",
        ),
    ]