---
name: state-prediction-tk06-h13
description: |
  **Skill:**
---

**Skill:**  
Based on trajectory **H13**, the following rules are supported:  

- **V1 (A and B):**  
  - If **A > B (HIGH)**, **A increases by 1**, **B remains unchanged**.  
  - **Untested:** If **A = B (EQUAL)**, the effect is unknown.  

- **V2 (B and C):**  
  - If **B < C (LOW)**, **C decreases by 1**, **B remains unchanged**.  
  - If **B > C (HIGH)**, **C increases by 1**, **B remains unchanged**.  
  - If **B = C (EQUAL)**, **no change** to B or C.  
  - **Untested:** If **B = C (EQUAL)**, the effect is confirmed, but other comparisons (e.g., C > D) are not observed.  

- **V3 (C and D):**  
  - If **C < D (LOW)**, **D decreases by 1**, **C remains unchanged**.  
  - **Untested:** If **C = D (EQUAL)** or **C > D (HIGH)**, the effect is unknown.  

**Unresolved Cases:**  
- **V1 EQUAL:** No evidence for **A = B**.  
- **V3 EQUAL/HIGH:** No data for **C = D** or **C > D**.  

**Notes:**  
- All changes occur simultaneously, and levels are clamped to zero if negative.  
- The trajectory confirms V2’s EQUAL case (step 3) and V1’s HIGH case (steps 2 and 6).  
- V3’s LOW case (step 4) is confirmed, but other comparisons remain untested.  

**Supported Rules:**  
- V1’s HIGH → A +1, B 0.  
- V2’s LOW → C -1, B 0; HIGH → C +1, B 0; EQUAL → no change.  
- V3’s LOW → D -1, C 0.  

**Unverified Possibilities:**  
- V1’s EQUAL case.  
- V3’s EQUAL or HIGH cases.  
- V2’s EQUAL case (confirmed) but no other comparisons tested.
