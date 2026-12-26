---
name: state-prediction-tk07-h19
description: |
  Skill: Valve Action Effects from Observed Trajectory H19
---

### Skill: Valve Action Effects from Observed Trajectory H19

**Observed Rules from Trajectory H19:**
- **V2 (B-C valve):** When **B < C (LOW)**, the change vector is `[-1, +1, -1, 0]`.  
  *Evidence:* Step 1: `[4,2,10,6]` → `[3,3,9,6]`.  
- **V3 (C-D valve):** When **C > D (HIGH)**, the change vector is `[+1, -1, +1, 0]`.  
  *Evidence:* Steps 2, 3, 5, 6: e.g., `[3,3,9,6]` → `[4,2,10,6]`.  
- **V1 (A-B valve):** When **A > B (HIGH)**, the change vector is `[0, -1, +1, 0]`.  
  *Evidence:* Steps 4, 7: e.g., `[5,1,12,6]` → `[5,0,12,6]`.

**Unresolved Cases:**  
- **V1** and **V2** have untested comparison cases (EQUAL, LOW/HIGH not observed).  
- **V3** has untested cases (EQUAL, B < C).  

**Conclusion:**  
The trajectory confirms specific valve behaviors for observed comparison cases but does not rule out alternative explanations for untested scenarios. Apply the observed rules cautiously and prioritize testing unconfirmed cases.  

**Trajectory ID:** H19.
