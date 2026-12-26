---
name: state-prediction-tk06-h20
description: |
  Provisional Skill: Valve Action Rules from Trajectory H20
---

### Provisional Skill: Valve Action Rules from Trajectory H20

**Supported Rules:**
- **V1 (A-B)**: When **A > B** (HIGH), the change is **[+1, 0, -1, +1]**.  
  *Observed in steps 1, 2, 5.*  
- **V2 (B-C)**: When **B > C** (HIGH), the change is **[0, 0, +1, -1]**.  
  *Observed in steps 6, 7.*  
- **V3 (C-D)**: When **C < D** (LOW), the change is **[0, +1, 0, -1]**.  
  *Observed in steps 3, 4, 8.*  

**Unresolved Cases:**
- **V1 (A-B)**: No evidence for **EQUAL** (A=B) or **LOW** (A < B).  
- **V2 (B-C)**: No evidence for **EQUAL** (B=C) or **LOW** (B < C).  
- **V3 (C-D)**: No evidence for **EQUAL** (C=D) or **HIGH** (C > D).  

**Evidence Context:**
- The trajectory only tested **HIGH** for V1/V2 and **LOW** for V3. Other cases remain untested.  
- No contradictions in observed rules (e.g., consistent deltas across repeated actions).  

**Limitations:**
- Cannot generalize beyond observed comparison cases.  
- No data to infer behavior for EQUAL or reverse comparisons.
