---
name: CO-co09-h15
description: |
  **Skill:**
---

**Skill:**  
If a file path contains a `models` directory component and ends with `.py`, assign `@example/sdk-tooling`. Files under `sdk/src/` with `payments` as the immediate subdirectory (not this case) go to `@example/payments`. The presence of `models` and `.py` overrides other conditions.  

**Evidence:**  
- Trajectory H15: Path includes `models` (fact e) and ends with `.py` (fact f), satisfying condition 3.  
- Incorrect submission of `@example/payments` was ruled out, confirming `@example/sdk-tooling` as the correct label for this pattern.  

**Unresolved Alternatives:**  
- No evidence yet for how `generated`, `v2`, or other combinations map to labels.  
- Default `@example/core` remains untested in this instance.
