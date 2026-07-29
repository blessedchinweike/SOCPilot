export interface DashboardData {

    total_alerts: number;

    total_incidents: number;

    critical_alerts: number;

    high_alerts: number;

    top_source_ips: {
        ip: string;
        alerts: number;
    }[];

    mitre: {
        technique: string;
        count: number;
    }[];

    severity: {
        critical: number;
        high: number;
        medium: number;
        low: number;
    };

    timeline: {
        time: string;
        alerts: number;
    }[];
}