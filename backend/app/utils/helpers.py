"""
=========================================================
Helper Functions
=========================================================
"""

import uuid
from datetime import datetime


# ---------------------------------------------------------
# Unique IDs
# ---------------------------------------------------------

def generate_id():

    return str(uuid.uuid4())


# ---------------------------------------------------------
# Timestamp
# ---------------------------------------------------------

def current_timestamp():

    return datetime.utcnow().isoformat()


# ---------------------------------------------------------
# Safe Float
# ---------------------------------------------------------

def safe_float(value):

    try:

        return float(value)

    except Exception:

        return 0.0


# ---------------------------------------------------------
# Flatten List
# ---------------------------------------------------------

def flatten(items):

    result = []

    for item in items:

        if isinstance(item, list):

            result.extend(flatten(item))

        else:

            result.append(item)

    return result