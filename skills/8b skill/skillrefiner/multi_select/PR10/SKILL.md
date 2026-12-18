---
name: pr10-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Applies always (reward 1 in R14, R18, R19) regardless of attributes. Verify applicant_name matches credential_name (evidence: R11-V2, R19-V1).

### Check B (Account ownership)
Applies if (supplier_tier is premium (R01, R05, R11, R13, R18, R20) OR applicant_entity_id ≠ account_owner_entity_id (R09-V2, R19-V2)).

### Check C (Direct settlement documents)
Applies if settlement_channel is direct (R02, R06, R08, R16). Verify document_number, issuer verification, and validity on application date.

### Check D (Platform payment authorization)
Applies if settlement_channel is platform (R02, R15, R17). Verify authorizing entity and signature verification.

### Check E (Data processing terms)
Applies if data_access is personal (R02, R08, R13, R18). Confirm purpose_limitation, access_controls, and deletion terms are present.

### Check F (Onsite staff credentials)
Applies if onsite_service is true (R02, R08, R13, R15, R18). Verify employer matches applicant_entity_id and credential validity.

## Procedure

1. Inspect all checks in any order using `inspect(application_id, check_id)`.
2. Submit findings with `submit_report` after inspecting all applicable checks.
3. Use `request_changes` if any applicable check has a defective finding; otherwise, approve.

## Key observations
- Check B conflicts: R05/R13 show tier dependency, but R09/R11 show entity ID mismatch as sufficient condition.
- Check F is excluded when onsite_service=false (R19-step3).
- Check E requires data_access='personal' (R01, R08, R16).
- Check C/D depend on settlement_channel (R02, R15).
- Check A is always required (R14, R18).

