"""
Knowledge Graph Models
"""

from pydantic import BaseModel


class GraphNode(BaseModel):

    id: str

    label: str

    category: str


class GraphEdge(BaseModel):

    source: str

    target: str

    relationship: str