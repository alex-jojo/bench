---
name: CO-co07-h13
description: |
  The path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`) and **condition e** (a directory component is exactly `models`). However, the first true condition in the ordered evaluation is **c**, which maps to the team `@example/quality` by default. But the correct label is `@example/payments`, indicating that the team for **condition c** is actually `@example/payments` in this case. This suggests that the mapping for **condition c** is not strictly the default `@example/quality` but overrides it based on the presence of `models` (condition e) or other contextual factors.
---

The path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`) and **condition e** (a directory component is exactly `models`). However, the first true condition in the ordered evaluation is **c**, which maps to the team `@example/quality` by default. But the correct label is `@example/payments`, indicating that the team for **condition c** is actually `@example/payments` in this case. This suggests that the mapping for **condition c** is not strictly the default `@example/quality` but overrides it based on the presence of `models` (condition e) or other contextual factors.

**Skill:**  
The team is determined by the first matching condition in the order:  
1. **a** (directory after `sdk/src/` is `payments`) → false  
2. **b** (path starts with `sdk/tests/`) → false  
3. **c** (directory component is `generated`) → true (team: `@example/payments`)  
4. **d** (directory component is `v2`) → true (team: `@example/sdk-tooling`)  
5. **e** (directory component is `models`) → true (team: `@example/core`)  
6. **f** (filename ends with `.py`) → false  

**Observation:**  
The example satisfies **c** and **e**, but the correct label is `@example/payments`, which aligns with **c** being mapped to `payments` in this case. The default for **c** (`@example/quality`) is overridden by the presence of `models` (condition e).  

**Unresolved Alternatives:**  
- The team for **c** (`generated`) might depend on other directory components (e.g., `models`) or file extensions.  
- The mapping for **c** is not consistently `@example/quality` but varies based on context.  

**Instance-Specific Guidance:**  
- If `generated` is present and `models` is also present, prioritize `@example/payments`.  
- The presence of `v2` or `models` may override default mappings for other conditions.
