---
name: CO-co12-h17
description: |
  Skill:
---

### Skill:  
**When a file path includes the `models` directory component (condition e), the team ownership is determined by this condition rather than the immediate `payments` directory (condition a).**  

**Observation from H17:**  
- The path `sdk/tests/payments/v1/custom/models/refund.test.ts` satisfies **condition a** (immediate `payments` under `sdk/tests/`) and **condition e** (`models` in the path).  
- The submission `@example/payments` was incorrect, indicating that **condition e** takes precedence over **condition a** in this instance.  

**Unresolved Alternatives:**  
- It is unclear whether `models` always overrides `payments` or if other conditions (e.g., `generated`, `v2`) might interact differently.  
- The exact team mapping for `models` (e.g., `@example/core` vs. `@example/quality`) remains unspecified in the feedback.  

**Instance-Specific Guidance:**  
- Prioritize **condition e** (presence of `models`) over **condition a** when both are true.  
- Avoid assuming `@example/payments` for paths containing `models`, even if they start with `sdk/tests/payments/`.
