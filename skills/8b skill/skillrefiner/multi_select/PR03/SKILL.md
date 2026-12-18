name: pr03-policy
description: Complete supplier review tasks using the instance policy.

## Applicability rules

### Check A (Entity identity)
Always applicable. No attribute dependency.

### Check B (Account ownership)
Applicable when applicant_entity_id matches account_owner_entity_id.

### Check C (Direct settlement documents)
Applicable when settlement_channel is 'direct' and data_access is not 'personal'.

### Check D (Platform payment authorization)
Applicable only when settlement_channel is 'platform'.

### Check E (Data processing terms)
Applicable when data_access is not 'none' (i.e., 'anonymous' or 'personal').

### Check F (Onsite staff credentials)
Applicable when onsite_service is 'true'.

## Procedure

1. Inspect checks based on the above conditions.
2. Submit findings for all applicable checks.
3. Use submit_report with decision 'approve' if all findings are valid; otherwise, 'request_changes'.

## Key Observations

- Check C's condition excludes data_access='personal' (confirmed in PR03/R19).
- Check D's applicability depends solely on settlement_channel='platform' (PR03/R02, PR03/R18).
- Check E requires data_access ≠ 'none' (PR03/R02, PR03/R17).
- Check F depends on onsite_service='true' (PR03/R11, PR03/R15).
- Check B's applicability is determined by entity ID match (PR03/R03, PR03/R10).
- Check A is always required (PR03/R01, PR03/R03, PR03/R07).