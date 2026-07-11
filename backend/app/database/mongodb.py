"""
=========================================================
MongoDB Service
=========================================================
"""

from pymongo import MongoClient

from app.core.config import (
    MONGO_URI,
    DATABASE_NAME
)


class MongoDB:

    def __init__(self):

        self.client = MongoClient(MONGO_URI)

        self.db = self.client[DATABASE_NAME]

        self.policies = self.db["policies"]

        self.analysis = self.db["analysis"]

    # ------------------------------------------

    def save_policy(

        self,

        filename,

        filepath

    ):

        document = {

            "filename": filename,

            "filepath": filepath

        }

        return self.policies.insert_one(document).inserted_id

    # ------------------------------------------

    def get_policy(

        self,

        policy_id

    ):

        return self.policies.find_one(

            {"_id": policy_id}

        )

    # ------------------------------------------

    def save_analysis(

        self,

        policy_id,

        result

    ):

        self.analysis.insert_one(

            {

                "policy_id": policy_id,

                "result": result

            }

        )


mongodb = MongoDB()