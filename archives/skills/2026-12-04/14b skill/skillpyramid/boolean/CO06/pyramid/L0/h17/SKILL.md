---
name: CO-co06-h17
description: |
  **Skill:**
---

**Skill:**  
When a path starts with `sdk/tests/payments/`, the team is **@example/payments**, not `@example/core`. This is because the directory immediately after `sdk/tests/` is `payments` (satisfying condition **a**), which takes precedence over other factors like `generated`, `v2`, or `models` in the path. The presence of these directories does not override the team assignment determined by condition **a**.  

**Evidence:**  
- Trajectory H17: Path `sdk/tests/payments/v2/generated/models/refund.test.ts` starts with `sdk/tests/payments/`, satisfying **a**. The incorrect submission of `@example/core` was ruled out, confirming that **a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `v2`, or `models` directories influence team assignment in other scenarios (e.g., if condition **a** were false). Further observations are needed to clarify their role.  

**Guidance for Future Cases:**  
- Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over other directory components.  
- Treat `generated`, `v2`, or `models` as neutral unless tied to a specific condition (e.g., **c**, **d**, or **e**) that directly maps to a team.
