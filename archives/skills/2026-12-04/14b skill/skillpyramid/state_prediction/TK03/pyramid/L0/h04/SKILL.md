---
name: state-prediction-tk03-h04
description: |
  Skill: Valve Effect Rules from Trajectory H04
---

### Skill: Valve Effect Rules from Trajectory H04

**Observed Rules:**
1. **V1 (A-B):**  
   - When **A > B (HIGH)**, **A increases by 1**, **B remains unchanged**.  
   - *Evidence:* Steps 1–2 (A:11→12→13, B:7→7→7).

2. **V2 (B-C):**  
   - When **B > C (HIGH)**, **C increases by 1**, **B remains unchanged**.  
   - *Evidence:* Steps 3–4 (C:5→6→7, B:7→7→7).

3. **V3 (C-D):**  
   - When **C < D (LOW)**, **A decreases by 1**, **B increases by 1**, **C increases by 1**, **D remains unchanged**.  
   - *Evidence:* Steps 5–6 (A:13→12→11, B:7→8→9, C:5→6→7, D:7→7→7).

**Unresolved Cases:**  
- Other comparison outcomes (e.g., **EQUAL** for V1/V2, **HIGH** for V3) are untested in this trajectory.  
- No evidence for how valves behave when their assigned tanks are equal or inverted (e.g., **B < C** for V2).  

**Applicability:**  
These rules apply to the observed conditions in trajectory H04. Alternative explanations (e.g., different change patterns for untested cases) remain possible.
