---
name: pr11-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A: Entity identity
- **Always required** (observed in PR11/R03, PR11/R17, PR11/R10, PR11/R15, PR11/R17). No attribute dependency confirmed.

### Check B: Account ownership
- **Applicable when** supplier_tier is `standard` or `premium` (confirmed in PR11/R05, PR11/R10, PR11/R18, PR11/R20).

### Check C: Direct settlement documents
- **Applicable when** settlement_channel is `direct` (confirmed in PR11/R02, PR11/R03, PR11/R06, PR11/R08, PR11/R12, PR11/R16, PR11/R19).

### Check D: Platform payment authorization
- **Applicable when** settlement_channel is `platform` (confirmed in PR11/R05, PR11/R10, PR11/R14, PR11/R16, PR11/R19).

### Check E: Data processing terms
- **Applicable when** data_access is `anonymous` or `personal` (confirmed in PR11/R03, PR11/R05, PR11/R10, PR11/R12, PR11/R15, PR11/R17, PR11/R19, PR11/R20).

### Check F: Onsite staff credentials
- **Applicable when** onsite_service is `true` (confirmed in PR11/R02, PR11/R03, PR11/R08, PR11/R13, PR11/R16, PR11/R18, PR11/R20).

## Procedure

1. Inspect all applicable checks based on the above conditions.
2. Submit findings with `approve` if no defective material found; use `request_changes` if any check fails.
3. Complete all applicable checks regardless of defects.

