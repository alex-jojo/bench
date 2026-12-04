---
name: state-prediction-q06-h20
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Skill:**  
- **K1 (G):** When both G cards are in the **right half** (positions 4–6), swap **positions 1 and 3**.  
- **K2 (B):**  
  - If both B cards are in the **right half**, swap **positions 2 and 6**.  
  - If both B cards are in the **left half**, swap **positions 1 and 4**, and **positions 2 and 3**.  
- **K3 (R):** When both R cards are in the **left half** (positions 1–3), swap **positions 1 and 5**.  

**Observations from Trajectory H20:**  
- **K2 (B):**  
  - In step 1, both B cards were in the right half (positions 5–6). Pressing K2 swapped **positions 2 and 6** (G87 ↔ B38).  
  - In step 4, both B cards were in the left half (positions 2–3). Pressing K2 swapped **positions 1 and 4** (R20 ↔ G68) and **positions 2 and 3** (B98 ↔ B38).  
- **K3 (R):** In step 2, both R cards were in the left half (positions 1–3). Pressing K3 swapped **positions 1 and 5** (R9 ↔ B98).  
- **K1 (G):** In step 3, both G cards were in the right half (positions 4–6). Pressing K1 swapped **positions 1 and 3** (B98 ↔ R20).  

**Unresolved Cases:**  
- The rules apply **only when both cards of the inspected color are in the same half** (left or right). The case where the two cards are **split between halves** (e.g., one in left, one in right) is **untested** in this trajectory and remains **unresolved**.  
- The observed behavior is **provisional** and may not generalize to all states, as the evidence is limited to one trajectory.  

**Applicability:**  
- These rules are **supported by the trajectory H20** and should be applied when the inspected color’s cards are in the same half.  
- **No evidence** contradicts these rules in the given data.
