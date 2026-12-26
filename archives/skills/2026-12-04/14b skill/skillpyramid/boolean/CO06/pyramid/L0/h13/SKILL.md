---
name: CO-co06-h13
description: |
  **Skill:**
---

```markdown
**Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` immediately (condition a). Even if deeper directories like `models` or `v1` exist, they do not override this rule.  

**Evidence:**  
- Trajectory H13: Path `sdk/src/payments/v1/custom/models/refund.ts` starts with `sdk/src/payments/`, satisfying condition a. The incorrect submission of `@example/sdk-tooling` was ruled out by feedback, confirming `@example/payments` as correct.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `models` or `v1` directories affect team assignment when condition a is unmet.  
- The role of `generated` or `v2` directories remains untested in this instance.  

**Guidance:**  
Prioritize condition a (payments module detection) first. Only apply other conditions (e.g., `models`, `generated`) if condition a is false. Default to `@example/core` if no conditions match.
```
