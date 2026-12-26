---
name: pr05-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Apply when **entity name matches credentials** or **data_access is anonymous**.

### Check B (Account ownership)
Apply when **supplier_tier is standard** or **premium**.

### Check C (Direct settlement documents)
Apply when **settlement_channel is direct**.

### Check D (Platform payment authorization)
Apply when **settlement_channel is platform**.

### Check E (Data processing terms)
Apply when **data_access is personal**.

### Check F (Onsite staff credentials)
Apply when **onsite_service is true**.

## Procedure

1. Inspect all applicable checks based on the above conditions.
2. Use `inspect(application_id, check_id)` to verify requirements.
3. Submit findings via `submit_report(application_id, report)` with all applicable checks.
4. Decide **approve** if no defective findings; **request_changes** if any check has defective material.

## Key observations
- **Check A** applies to name matches (PR05/R01) or anonymous data access (PR05/R05). 
- **Check B** is always required for any tier (PR05/R01, PR05/R05). 
- **Check C** depends on `settlement_channel: direct` (PR05/R07, PR05/R12). 
- **Check D** requires `settlement_channel: platform` (PR05/R01, PR05/R13). 
- **Check E** applies to `data_access: personal` (PR05/R06, PR05/R19). 
- **Check F** depends on `onsite_service: true` (PR05/R15, PR05/R19). 

