export interface Investigation {
    incident: {
        incident_id: number;
        title: string;
        severity: string;
        source_ip: string;
        status: string;
        confidence: number;
        mitre_technique: string;
        mitre_name: string;
        mitre_tactic: string;
        alerts: number;
    };

    risk: string;
    confidence: number;
    summary: string;
    impact: string;
    recommendations: string[];
}