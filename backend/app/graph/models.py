from dataclasses import dataclass
from typing import List


@dataclass
class GraphNode:

    id: str
    label: str
    type: str


@dataclass
class GraphEdge:

    source: str
    target: str
    label: str


@dataclass
class AttackGraph:

    nodes: List[GraphNode]
    edges: List[GraphEdge]
    