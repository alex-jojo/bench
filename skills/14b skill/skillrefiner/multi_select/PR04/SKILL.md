---
name: pr04-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the following conditions to determine check applicability based on public attributes:

### Check A: Entity identity
- **Required** when: `supplier_name == credential_name`
- **Evidence**: PR04/R11 (S1=S1), PR04/R16 (S1=S1), PR04/R19 (S1=S1)
- **Unresolved**: No evidence of exceptions (only one mismatch in R19, but reward=1)

### Check B: Account ownership
- **Required** when: `applicant_entity_id` and `account_owner_entity_id` are both present (regardless of match)
- **Evidence**: PR04/R11 (U1=U1), PR04/R16 (U1=U1), PR04/R19 (U1≠U1 but reward=1)
- **Unresolved**: No attribute dependency beyond presence of both IDs

### Check C: Direct settlement documents
- **Required** when: `settlement_channel == 'direct'`
- **Evidence**: PR04/R01 (direct→reward=1), PR04/R02 (direct→reward=1), PR04/R12 (direct→reward=1), PR04/R15 (direct→reward=1), PR04/R17 (direct→reward=1)
- **Conflict**: PR04/R06 (direct→reward=0) and PR04/R20 (direct+anonymous→reward=0) suggest possible exceptions, but most traces confirm direct→required

### Check D: Platform payment authorization
- **Required** when: `settlement_channel == 'platform'`
- **Evidence**: PR04/R05 (platform→reward=1), PR04/R13 (platform→reward=1), PR04/R14 (platform→reward=1), PR04/R18 (platform→reward=1)
- **Conflict**: PR04/R10 (platform→reward=0) may indicate missing condition, but no further evidence

### Check E: Data processing terms
- **Required** when: `data_access != 'none'` (i.e., 'anonymous' or 'personal')
- **Evidence**: PR04/R02 (anonymous→reward=1), PR04/R03 (personal→reward=1), PR04/R04 (anonymous→reward=1), PR04/R05 (anonymous→reward=1), PR04/R10 (anonymous→reward=1), PR04/R12 (personal→reward=1), PR04/R17 (anonymous→reward=1)
- **Unresolved**: No evidence for 'none' cases beyond reward=0

### Check F: Onsite staff credentials
- **Required** when: `onsite_service == 'true'`
- **Evidence**: PR04/R11 (true→reward=1), PR04/R12 (true→reward=1), PR04/R14 (true→reward=1), PR04/R17 (true→reward=1), PR04/R20 (true→reward=1)
- **Unresolved**: No evidence for 'false' cases beyond reward=0

## Procedure
1. Use `inspect()` for all checks with the above conditions.
2. Submit report with findings and evidence IDs.
3. Use `request_changes` if any finding is defective.
4. Always complete all applicable checks even after defects.

## Conflicts and Unresolved
- **Check C**: Possible exceptions when `data_access == 'anonymous'` (PR04/R20), but most direct cases are valid.
- **Check D**: PR04/R10 (platform→reward=0) may require additional attributes, but no evidence.
- **Check B**: Reward=1 even with mismatch (PR04/R19), but no explicit rule for mismatches.
