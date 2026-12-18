---
name: pr04-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Always applicable. Verify applicant_name matches credential_name.

### Check B (Account ownership)
Applicable when (supplier_tier == 'premium' AND applicant_entity_id == account_owner_entity_id). Resolved in R09, R11, R14, R18.

### Check C (Direct settlement documents)
Applicable when (settlement_channel == 'direct' AND data_access == 'personal'). Confirmed in R12, R15, R19.

### Check D (Platform payment authorization)
Applicable when settlement_channel == 'platform'. Confirmed in R05, R14, R18.

### Check E (Data processing terms)
Applicable when (data_access != 'none' AND supplier_tier == 'premium'). Confirmed in R02, R05, R12, R16.

### Check F (Onsite staff credentials)
Applicable when onsite_service == 'true'. Confirmed in R12, R14, R17.

## Procedure
1. Inspect checks based on attribute combinations.
2. Submit report with applicable checks and decision (approve/request_changes).
3. Resolve conflicts by prioritizing trace evidence (e.g., R12 confirms Check C requires 'direct' and 'personal').

## Key observations
- Check B applies to 'premium' tiers with matching entity IDs (R09, R11, R14, R18).
- Check C requires 'direct' channel and 'personal' data access (R12, R15, R19).
- Check E depends on 'premium' tier and non-'none' data access (R02, R05, R12, R16).
- Check F requires onsite_service == 'true' (R12, R14, R17).
- Check A is always required (R07, R08, R11, R14).

