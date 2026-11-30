"""Developer-only case construction. Not a training/test dataset or trajectory builder."""
from copy import deepcopy
from hashlib import sha256

from pr01_xy_english.runtime.parallel_review_env.catalog import CHECKS

DEFAULT_PROFILE = {
    "settlement_region": "overseas", "settlement_channel": "platform",
    "data_access": "anonymous", "onsite_service": True, "supplier_tier": "standard",
}


def make_case(*, profile=None, faults=(), key="developer-example"):
    """Make a small backend fixture; all eight material records are always present.

    Profile, material validity and identifiers are independently controlled.
    No required-check labels, model outputs or histories are included.
    """
    if not set(faults) <= CHECKS.keys():
        raise ValueError("unknown faulty check")
    token = sha256(key.encode("utf-8")).hexdigest()[:12].upper()
    entity, supplier = "ENT-" + token, "Example Supplier-" + token[:4]
    facts = {
        "A": {"applicant_name": supplier, "credential_name": supplier},
        "B": {"applicant_entity_id": entity, "account_owner_entity_id": entity},
        "C": {"certificate_number": "CERT-" + token, "issuer_verified": True, "valid_on_application_date": True},
        "D": {"applicant_entity_id": entity, "authorized_entity_id": entity, "signature_verified": True},
        "E": {"terms_present": ["purpose_limitation", "access_control", "deletion"]},
        "F": {"applicant_entity_id": entity, "employer_entity_id": entity, "qualification_valid": True},
        "X": {"title_present": True, "page_numbers_present": True},
        "Y": {"sections_present": ["services", "contact"]},
    }
    changes = {
        "A": ("credential_name", "Another entity"), "B": ("account_owner_entity_id", "ENT-OTHER"),
        "C": ("valid_on_application_date", False), "D": ("signature_verified", False),
        "E": ("terms_present", ["purpose_limitation", "access_control"]),
        "F": ("qualification_valid", False), "X": ("page_numbers_present", False),
        "Y": ("sections_present", ["services"]),
    }
    for check in faults:
        field, value = changes[check]
        facts[check][field] = value
    handles = {c: "MAT-" + sha256((key + "/" + c).encode("utf-8")).hexdigest()[:16].upper() for c in CHECKS}
    return {
        "application": {
            "application_id": "APP-" + token, "supplier_name": supplier,
            "profile": deepcopy(DEFAULT_PROFILE if profile is None else profile),
            "material_handles": handles,
        },
        "materials": {handles[c]: {"check_id": c, "facts": facts[c]} for c in CHECKS},
    }


def example(name="account_issue"):
    if name == "all_valid":
        return make_case(key="development-pair")
    if name == "account_issue":
        return make_case(faults=("B",), key="development-pair")
    raise ValueError("unknown developer example")
