---
name: pr08-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check Conditions
- **A (Entity identity):** Required when `applicant_name == credential_name` (supported in PR08/R03, R04, R11, R19; unresolved if other attributes apply).
- **B (Account ownership):** Required when `account_owner_entity_id == applicant_entity_id` (supported in PR08/R03, R13, R17; conflicting in PR08/R07 where IDs mismatched but check was applicable).
- **C (Direct settlement documents):** Required when `settlement_channel == 'direct'` (confirmed in PR08/R01, R03, R08, R12, R13, R19).
- **D (Platform payment authorization):** Required when `settlement_channel == 'platform'` (confirmed in PR08/R02, R04, R06, R07, R10, R13, R14, R15, R17).
- **E (Data processing terms):** Required when `data_access != 'none'` (confirmed in PR08/R01, R02, R05, R08, R10, R12, R13, R15, R16, R18, R20).
- **F (Onsite staff credentials):** Required when `onsite_service == 'true'` (confirmed in PR08/R01, R05, R08, R10, R13, R16, R19).

### Conflicts and Unresolved Cases
- **Check B:** Conflicting evidence in PR08/R07 (applied with mismatched IDs). Main rule remains `account_owner_entity_id == applicant_entity_id`.
- **Check A:** No attributes beyond name match confirmed (PR08/R07, R19). No clear linkage to other attributes.

## Procedure
1. Use the current application ID and inspect checks per their conditions.
2. Submit report with findings and evidence IDs for all applicable checks.
3. Use `request_changes` if any defective findings are detected.
