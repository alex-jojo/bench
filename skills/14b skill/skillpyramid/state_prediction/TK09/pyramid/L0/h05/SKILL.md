---
name: state-prediction-tk09-h05
description: |
  Skill: Valve Action Effects from Trajectory H05
---

```markdown
### Skill: Valve Action Effects from Trajectory H05

**Supported Rules:**
1. **V1 (A-B valve) when A > B (HIGH):**  
   - B decreases by 1.  
   - C increases by 1.  
   - D increases by 1.  
   - A remains unchanged.  
   *(Observed in steps 1–3 of H05.)*

2. **V2 (B-C valve) when B < C (LOW):**  
   - D increases by 1.  
   - A, B, and C remain unchanged.  
   *(Observed in step 4 of H05.)*

**Applicability:**  
- These rules apply when the specified valve is opened **exactly once** under the observed comparison conditions.  
- The changes are applied **simultaneously** to all four tanks.  

**Unresolved Cases:**  
- **V1 in EQUAL (A = B) or LOW (A < B):** Not tested in H05.  
- **V2 in HIGH (B > C) or EQUAL (B = C):** Not tested in H05.  
- **V3 (C-D valve):** No evidence from H05.  

**Evidence:**  
- Trajectory H05 confirms the rules for V1 (HIGH) and V2 (LOW).  
- Other possibilities remain **untested** and cannot be ruled out based on this data alone.  
```
