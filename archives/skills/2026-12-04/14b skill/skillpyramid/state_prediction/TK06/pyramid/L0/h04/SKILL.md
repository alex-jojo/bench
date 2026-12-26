---
name: state-prediction-tk06-h04
description: |
  **Skill: When opening V2, if B > C (HIGH), increase C by 1 and decrease D by 1. If B = C (EQUAL), increase A by 1. For V3, if C < D (LOW), increase B by 1 and decrease D by 1. Other valve cases (V1, V2 LOW, V3 HIGH/EQUAL) are untested in this trajectory.**
---

**Skill: When opening V2, if B > C (HIGH), increase C by 1 and decrease D by 1. If B = C (EQUAL), increase A by 1. For V3, if C < D (LOW), increase B by 1 and decrease D by 1. Other valve cases (V1, V2 LOW, V3 HIGH/EQUAL) are untested in this trajectory.**  

**Observations from trajectory H04:**  
- **V2 HIGH (B > C):** Confirmed in steps 3–7 (e.g., [5,12,7,8] → [5,12,8,7]).  
- **V2 EQUAL (B = C):** Confirmed in step 8 ([5,12,12,3] → [6,12,12,3]).  
- **V3 LOW (C < D):** Confirmed in steps 1–2 (e.g., [5,10,7,10] → [5,11,7,9]).  

**Unresolved Cases:**  
- V1 effects (no steps in this trajectory).  
- V2 LOW (B < C) and V3 HIGH/EQUAL (no observations).  

**Applicability:**  
- Supported rules apply to the observed conditions.  
- Untested cases remain hypotheses.
