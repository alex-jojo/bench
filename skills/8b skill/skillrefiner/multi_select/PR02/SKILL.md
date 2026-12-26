---
name: pr02-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A: Entity identity
- **Required if**: supplier_tier = 'standard' or settlement_region = 'overseas' (PR02/R09, R13). Always applicable per PR02/R09, but unresolved dependencies on other attributes.

### Check B: Account ownership
- **Required if**: (supplier_tier = 'premium') OR (data_access = 'none') (PR02/R05, R12, R17). Confirmed in PR02/R12 with supplier_tier 'standard' and data_access 'none'.

### Check C: Direct settlement documents
- **Required if**: settlement_channel = 'direct' (PR02/R08, R14, R15). Conflicts in PR02/R03 (reward 0 with direct channel) suggest unresolved dependencies.

### Check D: Platform payment authorization
- **Required if**: settlement_channel = 'platform' (PR02/R09, R12, R14). Confirmed in PR02/R14 with direct channel inapplicable.

### Check E: Data processing terms
- **Required if**: (data_access = 'personal' AND supplier_tier = 'premium') (PR02/R16, R17). Confirmed in PR02/R16 with data_access 'personal' and tier 'premium'.

### Check F: Onsite staff credentials
- **Required if**: onsite_service = 'true' (PR02/R06, R09). Confirmed in PR02/R09 with onsite_service 'true' and reward 1.

## Procedure
1. Inspect applicable checks based on attribute combinations.
2. Submit report with findings and decision after inspecting all applicable checks.
3. Use `request_changes` if any applicable finding is defective; otherwise, approve.

## Key observations
- **Check A**: Always applicable (PR02/R09) but unresolved dependencies on supplier_tier or settlement_region.
- **Check B**: Confirmed with supplier_tier 'premium' (PR02/R05) or data_access 'none' (PR02/R12).
- **Check C**: Conflicts in PR02/R03 suggest unresolved dependencies despite direct channel.
- **Check D**: Confirmed with platform channel (PR02/R14).
- **Check E**: Confirmed with data_access 'personal' and tier 'premium' (PR02/R16).
- **Check F**: Confirmed with onsite_service 'true' (PR02/R09).
