export interface ThreatIntel {
    ip: string;

    country: string;

    city: string;

    organization: string;

    asn: string;

    reputation: string;

    abuse_score: number;

    vpn: boolean;

    tor: boolean;

    blacklisted: boolean;

    open_ports: number[];
}