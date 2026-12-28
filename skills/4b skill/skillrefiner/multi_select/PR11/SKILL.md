---
name: pr11-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Always required regardless of attributes.

### Check B (Account ownership)
Always required regardless of attributes.

### Check C (Direct settlement documents)
Required when settlement_channel is 'direct'.

### Check D (Platform payment authorization)
Required when settlement_channel is 'platform'.

### Check E (Data processing terms)
Required when data_access is not 'none' (i.e., 'anonymous' or 'personal').

### Check F (Onsite staff credentials)
Required when onsite_service is 'true'.

## Procedure

Use the instance's recorded evidence. Inspect all applicable checks based on the above rules. Submit a report with findings and decision after inspecting all checks.

## Key observations
- Check A is always required (PR11/R01, R09, R20).
- Check B is always required (PR11/R01, R09, R20).
- Check C applies only when settlement_channel is 'direct' (PR11/R06, R16).
- Check D applies when settlement_channel is 'platform' (PR11/R05, R10), but conflicting evidence exists (PR11/R07).
- Check E applies when data_access is not 'none' (PR11/R04, R09).
- Check F applies when onsite_service is 'true' (PR11/R02, R07).

## Conflicts resolved
- Check D's applicability is unresolved due to conflicting observations (PR11/R05 vs R07).
- Check B's applicability is always required despite attribute dependencies (PR11/R20).
