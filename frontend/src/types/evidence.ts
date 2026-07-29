export interface Evidence {
    source_ip: string;

    destination_ip: string;

    hostname: string;

    username: string;

    process: string;

    parent_process: string;

    command: string;

    filename: string;

    file_hash: string;

    registry_key: string;

    service: string;
}