---
name: pr01-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Checks are conditionally required based on explicit attribute-value mappings:
- Check C (Direct settlement documents) applies only when settlement_channel=direct
- Check D (Platform payment authorization) applies only when settlement_channel=platform
- Check E (Data processing terms) applies only when data_access=personal
- Check F (Onsite staff credentials) applies only when onsite_service=true
- Check B (Account ownership) requires supplier_tier=premium

## Procedure

1. Evaluate the application's public attributes (settlement_channel, data_access, onsite_service, supplier_tier)
2. Apply checks strictly according to their attribute triggers
3. Do not assume check applicability without explicit attribute matching
4. Use available tools to inspect only triggered checks
5. Submit report with findings for all applicable checks