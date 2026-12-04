---
name: state-prediction-tk03-h06
description: |
  Provisional Skill for Valve Actions in Trajectory H06
---

### Provisional Skill for Valve Actions in Trajectory H06

**Supported Rules (Observed Effects):**
- **V2 (B-C):** When B < C (LOW), open V2 to **decrease B by 1** and **increase C by 1**.  
  *(Observed in Step 1: [10,6,9,10] → [9,5,10,10])*  

- **V3 (C-D):**  
  - When C == D (EQUAL), open V3 to **decrease C by 1** and leave D unchanged.  
    *(Observed in Steps 2 and 5: [10,10] → [9,10])*  
  - When C < D (LOW), open V3 to **increase C by 1** and leave D unchanged.  
    *(Observed in Step 3: [9,10] → [10,10])*  

- **V1 (A-B):** When A > B (HIGH), open V1 to **increase A by 1** and leave B unchanged.  
  *(Observed in Step 4: [7,6] → [8,6])*  

**Unresolved Cases (Untested Possibilities):**  
- V1 behavior when A < B (LOW) or A == B (EQUAL).  
- V3 behavior when C > D (HIGH).  
- V2 behavior when B == C (EQUAL) or B > C (HIGH).  

**Evidence Source:**  
Trajectory H06 steps 1–5. No contradictions in observed rules. Other scenarios remain untested and cannot be ruled out.
