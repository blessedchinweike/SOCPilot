from pydantic import BaseModel


class DashboardStats(BaseModel):
    total_alerts: int
    total_incidents: int
    critical_alerts: int
    high_alerts: int