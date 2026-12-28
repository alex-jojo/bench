---
name: pr01-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

- **Check A (Entity identity)**: Always required. Applies regardless of attributes.
- **Check B (Account ownership)**: Always required. Applies regardless of attributes.
- **Check C (Direct settlement documents)**: Required when `settlement_channel` is 'direct'. Excluded when 'platform'.
- **Check D (Platform payment authorization)**: Required when `settlement_channel` is 'platform'. Excluded when 'direct'.
- **Check E (Data processing terms)**: Required when `data_access` is 'personal' or 'anonymous'. Excluded when 'none'.
- **Check F (Onsite staff credentials)**: Required when `onsite_service` is 'true'. Excluded when 'false'.

## Procedure

Use the instance's recorded evidence. Inspect all applicable checks based on the above conditions. Submit findings and a decision after inspecting all checks. Resolve conflicts by prioritizing trace evidence (e.g., PR01/R19 confirms Check E applies when data_access is 'anonymous').

## Key observations
- Check E's applicability is confirmed for data_access='personal' (PR01/R12) and 'anonymous' (PR01/R19), but conflicting traces (PR01/R10) suggest further conditions may be needed.
- Check B is always required (PR01/R03, PR01/R07, PR01/R19).
- Check F is required when onsite_service='true' (PR01/R12, PR01/R17).

