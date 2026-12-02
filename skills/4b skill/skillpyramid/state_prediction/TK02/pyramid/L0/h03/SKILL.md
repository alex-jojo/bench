---
name: state-prediction-tk02-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory establishes the following rules for valve effects based on tank comparisons:  

- **V1 (A and B):**  
  - **If B > A (HIGH):** A increases by +1, B remains unchanged, C and D unchanged.  
  - **Unresolved:** No evidence for B = A (EQUAL) or B < A (LOW).  

- **V2 (B and C):**  
  - **If B < C (LOW):** A decreases by -1, B increases by +1, C unchanged, D increases by +1.  
  - **If B > C (HIGH):** A decreases by -1, B unchanged, C unchanged, D unchanged.  
  - **Unresolved:** No evidence for B = C (EQUAL).  

- **V3 (C and D):**  
  - **If C < D (LOW):** A decreases by -1, B unchanged, C decreases by -1, D unchanged.  
  - **Unresolved:** No evidence for C = D (EQUAL) or C > D (HIGH).  

**Untested Possibilities:**  
- V1 with B = A (EQUAL).  
- V2 with B = C (EQUAL).  
- V3 with C = D (EQUAL) or C > D (HIGH).  

**Resolved Cases:**  
The trajectory confirms the rules for V2 (LOW and HIGH) and V3 (LOW), and V1 (HIGH). All changes are applied simultaneously, with no tank levels below zero. The skill is based on the provided trajectory (H03) and does not assume additional cases.
