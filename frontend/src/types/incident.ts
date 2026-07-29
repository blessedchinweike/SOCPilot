export interface Incident {
    incident_id: number;

    title: string;

    severity: string;

    status: string;

    alerts: number;

    confidence: number;

    source_ip: string;

    hostname: string;

    username: string;

    mitre_technique: string;

    first_seen: string;

    last_seen: string;
}