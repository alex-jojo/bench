---
name: state-prediction-tk09-h03
description: |
  Skill: Valve Action Rules from Trajectory H03
---

### Skill: Valve Action Rules from Trajectory H03

**Observed Rules:**
- **V2 (B & C) when B > C (HIGH):**  
  Change vector `[0, +1, -1, +1]` (confirmed in steps 3–5 of H03).  
- **V3 (C & D) when C < D (LOW):**  
  Change vector `[-1, 0, 0, +1]` (confirmed in steps 1, 6 of H03).

**Unresolved Cases:**  
- V2 behavior for EQUAL (B = C) or LOW (B < C).  
- V3 behavior for EQUAL (C = D) or HIGH (C > D).  

**Evidence:**  
Trajectory H03 demonstrates consistent changes for the observed cases. Other scenarios remain untested and cannot be ruled out based on this data alone.
