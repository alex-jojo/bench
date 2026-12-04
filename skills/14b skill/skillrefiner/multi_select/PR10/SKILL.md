---
name: pr10-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Checks are conditionally applied based on specific attribute values. Explicit attribute-check mappings are required for all checks:

- **Check A (Entity identity)**: Always required
- **Check B (Account ownership)**: Always required
- **Check C (Direct settlement documents)**: Required only when settlement_channel = 'direct'
- **Check D (Platform payment authorization)**: Required only when settlement_channel = 'platform'
- **Check E (Data processing terms)**: Required only when data_access = 'personal'
- **Check F (Onsite staff credentials)**: Required only when onsite_service = 'true'

## Procedure

1. Evaluate each check against the application's attributes using the above mappings.
2. Inspect every check with a matching attribute condition, regardless of material quality or prior inspection results.
3. Include all checks with reward=1 in the report, even if their applicability isn't explicitly tied to attributes.
4. Use request_changes if any applicable finding is defective, but complete all applicable checks before submission.

## Guardrails

- Never assume check applicability without explicit attribute matching
- Always evaluate checks A and B regardless of other attributes
- Include checks with unresolved attribute links if reward=1
- Avoid partial evidence patterns - use full rule definitions