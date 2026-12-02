---
name: pr03-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Check Applicability Conditions

Check A: Applies when supplier_tier=premium and data_access=anonymous
Check B: Applies when supplier_tier=premium
Check C: Applies when settlement_channel=direct and settlement_region=domestic
Check D: Applies when settlement_channel=platform and settlement_region=overseas
Check E: Applies when data_access=personal
Check F: Applies when onsite_service=true
All checks depend only on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. No checks may use entity IDs, names, or other non-public attributes.

## Policy Enforcement

1. Inspect all checks for applicability based on the five public attributes, even when defects are found.
2. Complete all applicable checks regardless of prior findings.
3. Submit reports with exactly the applicable checks and decisions based on findings.
4. Do not apply checks based on entity IDs, names, or non-public attributes.
5. Ensure checks are only applied when their conditions match at least two of the five public attributes.
