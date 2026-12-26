---
name: pr06-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
- Required if supplier_name matches credential_name (e.g., PR06/R16, R12). Otherwise, unresolved.

### Check B (Account ownership)
- Required if applicant_entity_id matches account_owner_entity_id (e.g., PR06/R16, R12). Otherwise, unresolved.

### Check C (Direct settlement documents)
- Required if settlement_channel is 'direct' (confirmed in PR06/R02, R03, R04, R13, R17).

### Check D (Platform payment authorization)
- Required if settlement_channel is 'platform' (confirmed in PR06/R02, R03, R07, R12, R19).

### Check E (Data processing terms)
- Required if data_access is 'personal' (confirmed in PR06/R04, R13, R17).

### Check F (Onsite staff credentials)
- Required if onsite_service is 'true' (confirmed in PR06/R02, R03, R08, R13, R16, R20). Note: PR06/R04 shows an exception where onsite_service=true but reward=0, suggesting additional conditions may apply.

## Procedure

1. For each check, determine applicability based on the above conditions.
2. Use the `inspect` tool for applicable checks, collecting findings and evidence IDs.
3. Submit a report with all applicable checks, their findings, and evidence IDs.
4. If any finding is defective, request changes; otherwise, approve.

## Key Observations
- Check A/B conditions depend on entity name/ID matches (not public attributes), leading to unresolved applicability in most cases.
- Check C/D are mutually exclusive based on settlement_channel.
- Check E depends solely on data_access.
- Check F generally applies to onsite_service=true, but PR06/R04 shows an exception.
