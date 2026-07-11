"""
=========================================================
Application Constants
=========================================================
"""

# -----------------------------
# Finding Types
# -----------------------------

CONFLICT = "CONFLICT"

REDUNDANCY = "REDUNDANCY"

PARTIAL_REDUNDANCY = "PARTIAL_REDUNDANCY"

STALE = "STALE"

# -----------------------------
# Severity
# -----------------------------

LOW = "LOW"

MEDIUM = "MEDIUM"

HIGH = "HIGH"

CRITICAL = "CRITICAL"

# -----------------------------
# Health Score
# -----------------------------

MAX_HEALTH_SCORE = 100

MIN_HEALTH_SCORE = 0

SEVERITY_WEIGHTS = {

    LOW: 2,

    MEDIUM: 5,

    HIGH: 10,

    CRITICAL: 20

}

# -----------------------------
# Graph
# -----------------------------

OBLIGATION_NODE = "OBLIGATION"

POLICY_NODE = "POLICY"

CONFLICT_EDGE = "CONFLICT"

REFERENCE_EDGE = "REFERENCE"

REDUNDANCY_EDGE = "REDUNDANCY"

# -----------------------------
# Compliance Standards
# -----------------------------

ISO27001 = "ISO27001"

GDPR = "GDPR"

NIST = "NIST"

CIS = "CIS"

SUPPORTED_FRAMEWORKS = [

    ISO27001,

    GDPR,

    NIST,

    CIS

]