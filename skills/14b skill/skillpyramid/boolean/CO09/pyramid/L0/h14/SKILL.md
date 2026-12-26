---
name: CO-co09-h14
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation:**  
Paths starting with `sdk/tests/` (condition **b**) are assigned to **@example/quality**, as confirmed by trajectory **H14**.  

**Rule Established:**  
If a file's path begins with `sdk/tests/`, assign it to **@example/quality**. This takes precedence over other conditions (e.g., presence of `generated`/`models` or `.py` files) due to the ordered evaluation of conditions.

**Unresolved Alternatives:**  
- Files in `sdk/tests/` with `generated`/`models` directories **and** `.py` filenames might also trigger **@example/sdk-tooling** (condition 3), but this has not been tested in this instance.  
- The default **@example/core** remains untested for `sdk/tests/` paths.  

**Supporting Trajectory:**  
- **H14**: Confirmed that `sdk/tests/...` paths map to **@example/quality**.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) over other conditions when evaluating ownership. If **b** is false, check for `generated`/`models`/`v2` directories **and** `.py` filenames (condition 3). Default to **@example/core** only if all conditions fail.
