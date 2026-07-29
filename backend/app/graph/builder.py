from app.graph.models import (
    AttackGraph,
    GraphNode,
    GraphEdge,
)


class GraphBuilder:

    @staticmethod
    def build(incident):

        nodes = []
        edges = []

        # Attacker
        attacker = GraphNode(
            id=f"ip-{incident.source_ip}",
            label=incident.source_ip,
            type="ip",
        )

        nodes.append(attacker)

        # Victim
        victim = GraphNode(
            id=f"host-{incident.destination_ip}",
            label=incident.destination_ip or "Unknown Host",
            type="host",
        )

        nodes.append(victim)

        edges.append(
            GraphEdge(
                source=attacker.id,
                target=victim.id,
                label="attacked",
            )
        )

        # MITRE Technique
        technique = GraphNode(
            id=f"mitre-{incident.mitre_technique}",
            label=incident.mitre_name,
            type="mitre",
        )

        nodes.append(technique)

        edges.append(
            GraphEdge(
                source=victim.id,
                target=technique.id,
                label="used",
            )
        )

        # Incident
        incident_node = GraphNode(
            id=f"incident-{incident.id}",
            label=incident.title,
            type="incident",
        )

        nodes.append(incident_node)

        edges.append(
            GraphEdge(
                source=technique.id,
                target=incident_node.id,
                label="generated",
            )
        )

        # Campaign
        if incident.campaign:

            campaign = GraphNode(
                id=f"campaign-{incident.campaign.id}",
                label=incident.campaign.name,
                type="campaign",
            )

            nodes.append(campaign)

            edges.append(
                GraphEdge(
                    source=incident_node.id,
                    target=campaign.id,
                    label="belongs_to",
                )
            )

        return AttackGraph(
            nodes=nodes,
            edges=edges,
        )