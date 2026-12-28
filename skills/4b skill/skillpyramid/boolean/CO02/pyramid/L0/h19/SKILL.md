---
name: CO-co02-h19
description: |
  The file path `sdk/src/orders/v1/custom/models/dispatch.ts` satisfies **condition e** (a directory component is exactly `models`). This directly maps to the team `@example/core` based on the rules. The submission `@example/sdk-tooling` was incorrect because the presence of `models` in the path (as a directory component) explicitly overrides other conditions.
---

The file path `sdk/src/orders/v1/custom/models/dispatch.ts` satisfies **condition e** (a directory component is exactly `models`). This directly maps to the team `@example/core` based on the rules. The submission `@example/sdk-tooling` was incorrect because the presence of `models` in the path (as a directory component) explicitly overrides other conditions.

**Skill Induction**:  
If a file path includes a directory named `models` (regardless of its position in the path), the team is `@example/core`. This is confirmed by the example where `models` appears in the path, ruling out other teams like `@example/sdk-tooling` or `@example/quality`. The presence of `models` is a definitive indicator for the core team.  

**Instance-Specific Guidance**:  
- Check for `models` in any directory component of the path.  
- If `generated` or `v2` is present, it may override, but in this case, `models` takes precedence.  
- The default (`@example/sdk-tooling`) is only applicable when none of the conditions (a-e) are met.  

**Unresolved Alternative**:  
If `models` appears in a subdirectory (e.g., `models/v2/...`), the rules still apply, but the interaction with `v2` (condition d) would require further clarification. However, in this case, `models` alone is sufficient.
