---
name: pr06-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Applicability criteria

- Check A: Always applicable (entity identity verification required for all applications)
- Check B: Always applicable (account ownership verification required for all applications)
- Check C: Applicable if settlement_channel=direct and data_access=personal
- Check D: Applicable if settlement_channel=platform and data_access=anonymous
- Check E: Applicable if data_access=personal or data_access=anonymous and supplier_tier=premium
- Check F: Applicable if onsite_service=true and supplier_tier=standard

### Evaluation policy

1. Inspect all checks according to their defined applicability criteria
2. Complete all applicable checks even when defects are found
3. Use evidence from material facts returned by inspect() calls
4. Differentiate between required checks (always applicable) and conditionally applicable checks
5. Do not terminate evaluation until all checks have been assessed based on the five attributes

### Error prevention

- Do not apply checks based on unverified attribute interactions (e.g., check E requires explicit data_access and supplier_tier criteria)
- Ensure all checks are inspected according to their defined conditions
- Do not stop evaluation when evidence is incomplete or unresolved
