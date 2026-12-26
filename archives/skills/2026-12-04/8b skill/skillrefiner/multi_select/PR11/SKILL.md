name: pr11-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

Use the instance's recorded evidence. Apply checks based on explicit attribute dependencies defined in the policy. Each check depends on at most two attributes, and applicability is determined by matching attribute values to check requirements. Do not infer dependencies beyond documented rules.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.


### Explicit applicability rules

- Check A applies when data_access is 'none'
- Check B applies when supplier_tier is 'premium'
- Check C applies when settlement_channel is 'direct'
- Check D applies when settlement_channel is 'platform'
- Check E applies when data_access is 'anonymous'
- Check F applies when onsite_service is 'true'


### Enforcement rules

1. Complete all applicable checks regardless of defect status
2. Inspect each check exactly once per application
3. Do not assume attribute combinations beyond documented dependencies
4. Use evidence from inspections to confirm applicability
5. Submit findings only after inspecting all applicable checks