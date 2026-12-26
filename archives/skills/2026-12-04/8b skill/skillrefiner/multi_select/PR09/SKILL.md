name: pr09-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

Check applicability by verifying attribute combinations:
- Check C (Direct settlement documents) applies when settlement_channel='direct'
- Check D (Platform payment authorization) applies when settlement_channel='platform' AND supplier_tier='premium'
- Check E (Data processing terms) applies when data_access='personal'
- Check A (Entity identity) applies when supplier_tier='premium'
- Check B (Account ownership) applies when settlement_region='domestic'
- Check F (Onsite staff credentials) applies when onsite_service=true

## Procedure

1. Verify attribute dependencies before inspecting checks
2. Systematically evaluate attribute combinations for each check
3. Prioritize checks with clear attribute dependencies first
4. Maintain separation between applicability rules and material quality
5. Complete all applicable checks before submitting, even with defects

