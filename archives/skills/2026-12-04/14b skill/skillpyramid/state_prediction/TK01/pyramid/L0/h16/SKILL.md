---
name: state-prediction-tk01-h16
description: |
  **Skill:**
---

**Skill:**  
- *V1 (A-B):* When **A > B (HIGH)**, apply **[A+1, B 0, C+1, D 0]** (confirmed in H16 steps 1 and 3).  
- *V2 (B-C):* When **B < C (LOW)**, apply **[B-1, C+1, D-1, A 0]** (confirmed in H16 steps 2 and 4).  
- **Untested:** Rules for V1 (EQUAL, LOW) and V2 (EQUAL, HIGH) are not validated by H16.  
- **Evidence:** H16 demonstrates consistent changes for the tested comparisons but does not exclude alternative behaviors in untested cases.
