export interface Incident {
    incident_id: number;
    title: string;
    severity: string;
    confidence: number;
    status: string;
    source_ip: string;
    alerts: number;
    mitre_technique: string;
    mitre_name: string;
    mitre_tactic: string;
}