---
name: CO-co02-h01
description: |
  The path `sdk/src/payments/v2/custom/models/refund.ts` is evaluated against the conditions in order.
---

The path `sdk/src/payments/v2/custom/models/refund.ts` is evaluated against the conditions in order. 

1. **Condition a** (payments directory after `sdk/src/`): True, but overridden by a higher-priority condition.  
2. **Condition d** (directory contains `v2`): True. This matches the rule that a `v2` directory maps to `@example/sdk-tooling`.  

The submission `@example/payments` was incorrect because the presence of `v2` in the path overrides the initial `payments` directory. The correct team is determined by the `v2` directory, which aligns with `@example/sdk-tooling`.  

**Skill**:  
If a file path contains a `v2` directory, assign it to `@example/sdk-tooling`. If the path starts with `sdk/src/payments/`, check for `v2` or `generated` directories to override the default `@example/payments` team.  

**Unresolved Alternative**:  
The `models` directory (`e`) might also influence the team, but its presence here does not override `v2`. Further observations are needed to confirm if `models` interacts with other conditions.  

**Instance-Specific Guidance**:  
Prioritize `v2` directories over `payments` in `sdk/src/` paths.
