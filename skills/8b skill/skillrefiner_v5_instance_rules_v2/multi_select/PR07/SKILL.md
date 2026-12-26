---
name: pr07-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A: Entity identity
- **Required always** (observed in PR07/R02, R03, R05, R08, R13, R15, R16, R19). No public attribute dependency resolved, but consistently applied.

### Check B: Account ownership
- **Applicable if** `supplier_tier` is 'premium' (PR07/R01, R04, R14, R16) or 'standard' (PR07/R02, R05, R08, R09, R15, R18). Findings are defective if applicant_entity_id ≠ account_owner_entity_id (PR07/R10, R19), but entity IDs are not public attributes.

### Check C: Direct settlement documents
- **Applicable if** `settlement_channel` is 'direct' (PR07/R01, R02, R06, R12, R15, R16, R19). Inapplicable if 'platform' (PR07/R02, R09, R18).

### Check D: Platform payment authorization
- **Applicable if** `settlement_channel` is 'platform' (PR07/R04, R05, R07, R11, R14, R20). Inapplicable if 'direct' (PR07/R02, R09, R18).

### Check E: Data processing terms
- **Applicable if** `data_access` is 'personal' (PR07/R01, R03, R05, R11, R12, R15, R16, R17) or 'anonymous' (PR07/R05, R09, R17). Inapplicable if 'none' (PR07/R02, R06, R09).

### Check F: Onsite staff credentials
- **Applicable if** `onsite_service` is 'true' (PR07/R07, R12, R16, R19). Inapplicable if 'false' (PR07/R02, R03, R09, R18).

## Procedure
1. Inspect applicable checks based on the above conditions.
2. Submit findings for all applicable checks, even if defects are found.
3. Use `submit_report` with decision 'approve' if no defective findings; otherwise, use 'request_changes'.

## Key observations
- **Conflicts resolved**: Check B's applicability prioritizes `supplier_tier` over entity IDs (non-public attribute).
- **Unresolved**: Check A's dependency on attributes remains undefined, but it is always applied.
- **Overlap**: Check C and D are mutually exclusive based on `settlement_channel`.
