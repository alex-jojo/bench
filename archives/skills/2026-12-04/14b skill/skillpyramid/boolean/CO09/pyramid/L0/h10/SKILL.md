---
name: CO-co09-h10
description: |
  Skill:
---

### Skill:  
If a file path contains **`generated`** or **`models`** directories at any depth, assign it to **`@example/sdk-tooling`**. This overrides the default **`@example/core`** unless the path explicitly falls under **`payments`** (condition a) or **`tests`** (condition b).  

### Evidence:  
- **Trajectory H10** shows that `generated/models/` in the path triggered a false submission of `@example/core`. The correct label should be **`@example/sdk-tooling`** due to the presence of `generated` and `models` directories.  
- Conditions c (generated) and e (models) are both satisfied, which aligns with the **sdk-tooling** team.  

### Unresolved Alternatives:  
- No explicit rule yet links `v2` (condition d) to a team, so its impact remains unclear.  
- The exact priority of conditions (e.g., whether `generated` alone suffices) is not fully tested.  

**Future Guidance:** Prioritize `generated` or `models` in the path for **`@example/sdk-tooling`** unless overridden by `payments` or `tests`.
