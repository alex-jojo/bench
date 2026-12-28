---
name: pr10-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

- **Check A (Entity identity)**: Always required. Applies when applicant's name matches credential name (evidenced by R03, R15, R19).
- **Check B (Account ownership)**: Applies when supplier_tier is 'premium' or 'standard' (evidenced by R03, R15, R19).
- **Check C (Direct settlement documents)**: Applies when settlement_channel is 'direct' and settlement_region is 'domestic' (evidenced by R06, R10, R14).
- **Check D (Platform payment authorization)**: Applies when settlement_channel is 'platform' (evidenced by R15, R16, R17).
- **Check E (Data processing terms)**: Applies when purpose_limitation, access_control, and deletion_term are all present (evidenced by R13, R15, R18, R19).
- **Check F (Onsite staff credentials)**: Applies when onsite_service is 'true' (evidenced by R05, R15, R19).

## Procedure
Use the instance's recorded evidence. Inspect each check based on public attributes. Submit report with findings and decision after inspecting all applicable checks.

## Key Observations
- PR10/R13: Check E applied with data_access='personal' and supplier_tier='standard' when terms were present.
- PR10/R15: Check D applied when settlement_channel='platform' (reward 1).
- PR10/R18: Check E applied with data_access='personal' but found 'data_terms_missing' (reward 1).
- PR10/R19: Check F not applied when onsite_service='false' (reward 0).
- PR10/R06: Check C applied when settlement_channel='direct' and settlement_region='domestic' (reward 1).

