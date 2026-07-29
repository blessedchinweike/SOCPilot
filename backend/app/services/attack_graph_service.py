from app.graph.builder import GraphBuilder


class AttackGraphService:

    @staticmethod
    def generate(incident):

        return GraphBuilder.build(
            incident
        )