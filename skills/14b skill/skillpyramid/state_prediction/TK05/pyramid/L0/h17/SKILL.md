---
name: state-prediction-tk05-h17
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B)**: When A is **LOW** compared to B, opening V1 decreases A by 1 and increases C by 1.  
  *(Observed in H17 steps 1–2: A → A-1, C → C+1)*  
- **V2 (B-C)**: When B is **LOW** compared to C, opening V2 increases A by 1 and increases C by 1.  
  *(Observed in H17 steps 3–5: A → A+1, C → C+1)*  

**Applicability:**  
These rules apply to the specific comparison states and valve actions seen in trajectory **H17**.  

**Unresolved Cases:**  
- Effects of **V1** when A is **HIGH** or **EQUAL** to B.  
- Effects of **V2** when B is **HIGH** or **EQUAL** to C.  
- Effects of **V3** (C-D) under any comparison state.  

**Evidence:**  
- H17 confirms the above rules for V1 (LOW A-B) and V2 (LOW B-C).  
- No evidence contradicts these rules in this trajectory.  

**Untested Possibilities:**  
- Other comparison states (HIGH, EQUAL) for any valve.  
- Interactions involving **V3** (C-D).  

This skill supports actions in scenarios matching the observed conditions but cannot guarantee outcomes for untested cases.
