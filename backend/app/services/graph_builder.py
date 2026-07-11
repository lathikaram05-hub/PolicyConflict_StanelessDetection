"""
=========================================================
Knowledge Graph Builder
=========================================================

Builds a graph of policies and relationships.

Nodes:
- Policies
- Obligations

Edges:
- Conflict
- Redundant
- Reference
"""

import networkx as nx


class GraphBuilder:

    def build(self, obligations, findings):

        graph = nx.Graph()

        # -----------------------------------------
        # Policy Nodes
        # -----------------------------------------

        for obligation in obligations:

            graph.add_node(

                    obligation.id,

                    label=obligation.topic,

                    title=obligation.original_text,

                    policy=obligation.policy_name,

                    section=obligation.section,

                    group=obligation.policy_name,

                    type="Obligation")
        # -----------------------------------------
        # Relationships
        # -----------------------------------------

        for finding in findings:

            if finding.obligation_b_id is None:

                continue

            graph.add_edge(

                finding.obligation_a_id,

                finding.obligation_b_id,

                relationship=finding.finding_type,

                severity=finding.severity

            )

        return graph


graph_builder = GraphBuilder()