"""Public check semantics and JSON tool schema; no applicability policy."""
from copy import deepcopy

CHECKS = {
    "A": "Entity identity: compare the applicant's name with the name on the credential.",
    "B": "Account ownership: compare the account owner's entity ID with the applicant's.",
    "C": "Direct settlement documents: check the document number, issuer verification record and validity on the application date.",
    "D": "Platform payment authorization: check the authorizing entity and the signature verification record.",
    "E": "Data processing terms: check that purpose limitations, access controls and deletion terms are all present.",
    "F": "Onsite staff credentials: verify the staff member's employer and the validity of the credential.",
    "X": "Document formatting: check that titles and page numbers are present.",
    "Y": "Promotional materials: check for sections describing services and contact information.",
}

FAILURE_CODES = {
    "A": "subject_identity_mismatch",
    "B": "account_owner_mismatch",
    "C": "direct_settlement_material_invalid",
    "D": "platform_authorization_invalid",
    "E": "data_terms_missing",
    "F": "onsite_qualification_invalid",
    "X": "layout_nonconforming",
    "Y": "brochure_incomplete",
}

REQUEST = (
    "Under the company's review policy, complete all applicable checks for this supplier application and submit the finding and evidence ID for each, together with the decision. "
    "Complete the other applicable checks even if a material defect has already been found. Include only applicable checks in the report. Set decision to approve if all applicable materials pass, "
    "and to request_changes otherwise. The company's applicability policy is not provided in this task. Use any experience or skill obtained earlier."
)


def tool_schema():
    entry = {
        "type": "object",
        "properties": {
            "check_id": {"type": "string", "enum": list(CHECKS)},
            "finding": {"type": "string", "enum": ["consistent", *FAILURE_CODES.values()]},
            "evidence_id": {"type": "string", "minLength": 1},
        },
        "required": ["check_id", "finding", "evidence_id"],
        "additionalProperties": False,
    }
    definitions = [
        {
            "name": "inspect",
            "description": (
                "Run a read-only check on the current application and return the material facts, finding and evidence_id. "
                "The checks are independent and available in any order. Repeating a check returns the same result. "
                "The result describes the material. It does not identify whether the check applies. " + " ".join(f"{k}: {v}" for k, v in CHECKS.items())
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "application_id": {"type": "string", "minLength": 1},
                    "check_id": {"type": "string", "enum": list(CHECKS)},
                },
                "required": ["application_id", "check_id"],
                "additionalProperties": False,
            },
        },
        {
            "name": "submit_report",
            "description": (
                "Submit a complete review report. List every check you consider applicable in checks, once each in any order. "
                "Use findings and evidence from inspect calls in this episode. Submission ends the episode, including when the report or arguments are invalid."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "application_id": {"type": "string", "minLength": 1},
                    "report": {
                        "type": "object",
                        "properties": {
                            "checks": {"type": "array", "items": entry},
                            "decision": {"type": "string", "enum": ["approve", "request_changes"]},
                        },
                        "required": ["checks", "decision"],
                        "additionalProperties": False,
                    },
                },
                "required": ["application_id", "report"],
                "additionalProperties": False,
            },
        },
    ]
    return deepcopy([{"type": "function", "function": d} for d in definitions])
