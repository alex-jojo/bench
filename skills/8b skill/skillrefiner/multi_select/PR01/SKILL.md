---
name: pr01-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Applies when: applicant_name matches credential_name OR data_access is personal OR data_access is anonymous. Always required for premium tier suppliers (PR01/R03, PR01/R17, PR01/R20).

### Check B (Account ownership)
Applies when: supplier_tier is standard OR supplier_tier is premium OR applicant_entity_id matches account_owner_entity_id. Confirmed for standard tier (PR01/R03, PR01/R19) and premium tier (PR01/R05, PR01/R17).

### Check C (Direct settlement documents)
Applies only if settlement_channel is direct AND data_access is not anonymous (PR01/R02, PR01/R03, PR01/R12). Inapplicable if data_access is anonymous (PR01/R10, PR01/R18).

### Check D (Platform payment authorization)
Applies only if settlement_channel is platform (PR01/R02, PR01/R15, PR01/R18). Inapplicable if settlement_channel is direct (PR01/R01, PR01/R09).

### Check E (Data processing terms)
Applies only if data_access is personal (PR01/R12, PR01/R17). Inapplicable if data_access is anonymous or none (PR01/R10, PR01/R02).

### Check F (Onsite staff credentials)
Applies only if onsite_service is true (PR01/R04, PR01/R09, PR01/R18). Inapplicable if onsite_service is false (PR01/R13, PR01/R16).

## Procedure
1. Inspect checks in this order: A, B, C, D, E, F.
2. For each applicable check, call inspect(application_id, check_id).
3. Collect findings and evidence IDs from successful inspections.
4. Submit report with all applicable checks, using findings from inspections.
5. Use "request_changes" if any applicable check has a defective finding; otherwise, use "approve".

## Key observations
- Check C is overridden by data_access=anonymous (PR01/R10).
- Check B depends on supplier_tier and entity ID match (PR01/R03, PR01/R20).
- Check E is inapplicable for anonymous data access (PR01/R02).
- Check F depends solely on onsite_service (PR01/R13, PR01/R16).
- Check D is exclusive to platform settlements (PR01/R09, PR01/R15).

