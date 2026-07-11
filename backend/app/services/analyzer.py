"""
=========================================================
Policy Analyzer

Master pipeline of the application.
=========================================================
"""

from time import time

from app.services.parser import document_parser
from app.services.preprocessor import preprocessor
from app.services.chunker import chunker
from app.services.extractor import extractor
from app.services.embeddings import embedding_service

from app.database.faiss_store import faiss_store

from app.services.conflict_detector import conflict_detector
from app.services.redundancy_detector import redundancy_detector
from app.services.stale_detector import stale_detector
from app.services.compliance_mapper import compliance_mapper
from app.services.health_score import health_score_service
from app.services.graph_builder import graph_builder


class PolicyAnalyzer:

    def analyze(

        self,

        filepath,

        filename

    ):

        start = time()

        # -----------------------------
        # Parse
        # -----------------------------

        text = document_parser.parse(filepath)

        # -----------------------------

        text = preprocessor.clean(text)

        # -----------------------------

        chunks = chunker.chunk(text)

        # -----------------------------

        obligations = extractor.extract(

            chunks,

            filename

        )

        # -----------------------------

        obligations = embedding_service.embed_obligations(

            obligations

        )

        # -----------------------------
        # FAISS
        # -----------------------------

        for obligation in obligations:

            faiss_store.add(

                obligation.embedding,

                {

                    "id": obligation.id,

                    "policy": obligation.policy_name,

                    "section": obligation.section,

                    "text": obligation.original_text

                }

            )

        # -----------------------------

        conflicts = conflict_detector.detect(

            obligations

        )

        redundancies = redundancy_detector.detect(

            obligations

        )

        stale = stale_detector.detect(

            obligations

        )

        findings = (

            conflicts +

            redundancies +

            stale

        )

        # -----------------------------

        compliance = compliance_mapper.map_all(

            obligations

        )

        # -----------------------------

        health = health_score_service.calculate(

            findings

        )

        # -----------------------------

        graph = graph_builder.build(

            obligations,

            findings

        )

        # -----------------------------

        elapsed = round(

            time() - start,

            2

        )

        return {

    "summary": {

        "score": health["score"],

        "status": health["status"],

        "processing_time": elapsed

    },

    "obligations": [

        obligation.model_dump()

        for obligation in obligations

    ],

    "findings": [

        finding.model_dump()

        for finding in findings

    ],

    "compliance": [

        mapping.model_dump()

        for mapping in compliance

    ],

    "graph": {

        "nodes": [

            {

                "id": node,

                **graph.nodes[node]

            }

            for node in graph.nodes()

        ],

        "edges": [

            {

                "source": edge[0],

                "target": edge[1],

                **graph.edges[edge]

            }

            for edge in graph.edges()

        ]

    },

    "harmonized_policies": []

}


analyzer = PolicyAnalyzer()