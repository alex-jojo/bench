---
name: state-prediction-tk02-h10
description: |
  Skill: Valve Effects Based on Comparison
---

```markdown
### Skill: Valve Effects Based on Comparison

**Rules:**
1. **V2 (B and C):**  
   - **Comparison: HIGH (B > C)** → **A decreases by 1**, B and C remain unchanged, D remains unchanged.  
   - **Other comparisons (LOW, EQUAL):** Not tested in this trajectory.

2. **V3 (C and D):**  
   - **Comparison: LOW (C < D)** → **A decreases by 1**, **C decreases by 1**, B and D remain unchanged.  
   - **Other comparisons (HIGH, EQUAL):** Not tested in this trajectory.

3. **V1 (A and B):**  
   - **Comparison: EQUAL (A = B)** → **A increases by 1**, **D decreases by 1**, B and C remain unchanged.  
   - **Other comparisons (HIGH, LOW):** Not tested in this trajectory.

**Applicability:**
- These rules are derived from the observed trajectory (H10) where each valve was opened once, and the resulting tank changes were recorded.  
- The evidence confirms specific effects for certain comparisons but does not cover all possible cases (e.g., V2 with LOW/EQUAL, V3 with HIGH/EQUAL, V1 with HIGH/LOW).

**Unresolved Cases:**
- **V2 with LOW or EQUAL comparisons:** No data to infer effects.  
- **V3 with HIGH or EQUAL comparisons:** No data to infer effects.  
- **V1 with HIGH or LOW comparisons:** No data to infer effects.  

**Tested Possibility:**  
The observed effects for V2 (HIGH), V3 (LOW), and V1 (EQUAL) are consistent with the trajectory, but no general rule can be applied to all comparisons without further evidence.  
**Untested Possibility:**  
If a valve is opened with a comparison not observed (e.g., V2 with LOW), the effect could vary, and the current rules do not apply.  
```
