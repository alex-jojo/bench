---
name: CO-co10-h13
description: |
  The example shows that the file path `sdk/src/payments/v1/generated/models/refund.py` is correctly labeled as `@example/sdk-tooling`. This suggests that the presence of `generated` and `models` directories in the path overrides the initial condition (a) that would otherwise assign the team to `@example/payments`.
---

The example shows that the file path `sdk/src/payments/v1/generated/models/refund.py` is correctly labeled as `@example/sdk-tooling`. This suggests that the presence of `generated` and `models` directories in the path overrides the initial condition (a) that would otherwise assign the team to `@example/payments`. 

**Skill Induction:**  
If a file path contains any of the directories `generated`, `v2`, or `models` at any depth, the team is determined as `@example/sdk-tooling`. This overrides the default condition (a) when `payments` is present in the directory structure. However, this rule is untested and may not apply universally. The evidence from the example indicates that `generated` and `models` are strong indicators for `@example/sdk-tooling`, but other possibilities (e.g., `v2` or `core`) remain unresolved. 

**Instance-Specific Guidance:**  
- **Check for `generated`, `v2`, or `models`** in the path. If present, prioritize `@example/sdk-tooling`.  
- **If `payments` is directly after `sdk/src`**, it may conflict with the above rule, but the example suggests this is not always the case.  
- **Unresolved alternatives:** The presence of `v2` or `core` may also apply, but the example does not clarify this.  

**Skill:**  
If the path contains `generated`, `v2`, or `models` at any depth, the team is `@example/sdk-tooling`. Otherwise, check for `payments` after `sdk/src` (team: `@example/payments`) or `sdk/tests` (team: `@example/quality`). Default is `@example/core` if none apply.
