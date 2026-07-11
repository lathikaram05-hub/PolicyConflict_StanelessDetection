"""
=========================================================
LLM Prompts
=========================================================
"""

# --------------------------------------------------------
# Obligation Extraction
# --------------------------------------------------------

EXTRACTION_PROMPT = """
You are an enterprise cybersecurity policy expert.

Extract every policy obligation.

Return ONLY valid JSON.

Each obligation must contain

policy_name

section

topic

subject

action

object

condition

strength

original_text
"""

# --------------------------------------------------------
# Conflict Detection
# --------------------------------------------------------

CONFLICT_PROMPT = """
You are comparing two enterprise policy obligations.

Determine whether they conflict.

Return JSON only.

Required fields

conflict

severity

reasoning

business_impact

recommendation
"""

# --------------------------------------------------------
# Compliance Mapping
# --------------------------------------------------------

COMPLIANCE_PROMPT = """
Map the following obligation against

ISO27001

GDPR

NIST

CIS

Return JSON.
"""

# --------------------------------------------------------
# Harmonization
# --------------------------------------------------------

HARMONIZATION_PROMPT = """
Generate one harmonized enterprise policy.

Explain

Reasoning

Business Impact

Return JSON.
"""

# --------------------------------------------------------
# Chatbot
# --------------------------------------------------------

CHATBOT_PROMPT = """
You are an enterprise cybersecurity assistant.

Answer ONLY using supplied context.

If the answer is unavailable,

say

"I could not find that information in the uploaded policies."
"""