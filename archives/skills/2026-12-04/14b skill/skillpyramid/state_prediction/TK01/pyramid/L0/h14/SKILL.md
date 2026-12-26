---
name: state-prediction-tk01-h14
description: |
  Provisional Skill for Valve Effects
---

### Provisional Skill for Valve Effects

**Observed Rules from Trajectory H14:**
1. **V2 (B vs. C) in HIGH (B > C):**  
   - Increases **B** by 1 and **D** by 1.  
   - *Evidence:* Steps 2–7 (all V2 actions when B > C).  

2. **V3 (C vs. D) in LOW (C < D):**  
   - Decreases **A** by 1, **C** by 1, and increases **D** by 1.  
   - *Evidence:* Step 1 (V3 action when C=7 < D=10).  

**Unresolved Cases:**  
- **V2 in EQUAL (B = C)** or **LOW (B < C):** Not tested in H14.  
- **V3 in HIGH (C > D)** or **EQUAL (C = D):** Not tested in H14.  

**Applicability:**  
- Apply the observed rules when the comparison matches the tested condition (e.g., V2 HIGH, V3 LOW).  
- Avoid assuming effects for untested conditions (e.g., V2 EQUAL, V3 HIGH).  

**Example:**  
If B > C and V2 is opened, increase B and D by 1. If C < D and V3 is opened, decrease A and C by 1, increase D by 1.  

**Note:** This skill is based on H14’s trajectory and does not generalize beyond the observed cases.
