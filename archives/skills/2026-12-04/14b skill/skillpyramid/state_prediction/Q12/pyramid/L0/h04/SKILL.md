---
name: state-prediction-q12-h04
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Supported Rules:**
- **K2 (G):**  
  - When **BOTH_RIGHT** (both G cards in positions 4–6), move the **first G card** to the front (e.g., step 3: G8 from position 4 → position 1).  
  - When **SPLIT** (G cards in positions 1 and 3), move the **left G card** to the end (e.g., step 6: G8 from position 1 → position 6).  

- **K3 (R):**  
  - When **SPLIT** (R cards in positions 2 and 4), move the **right R card** (position 4) to the end (e.g., step 2: R56 from position 4 → position 6).  
  - When **SPLIT** (R cards in positions 3 and 6), move the **right R card** (position 6) to position 5 (observed in step 4, but this may be an edge case or incomplete pattern).  

**Unresolved Cases:**  
- **K1 (B):** Only one observed action (step 1: both B cards in positions 1–3, resulting in R56 and R68 swapping). No further evidence confirms or rules out this behavior.  
- **K3 (R):** The rule for **BOTH_LEFT** or **BOTH_RIGHT** (both R cards in same half) is untested.  
- **K2 (G):** The effect of **BOTH_LEFT** (both G cards in positions 1–3) is untested.  

**Applicability:**  
- Use **K2** to manipulate G cards by their position (front or end) based on their split or both-right state.  
- Use **K3** cautiously for split R cards, prioritizing moving the right R card to the end.  
- **K1** remains uncertain; avoid relying on it unless further evidence emerges.  

**Evidence Sources:**  
- Trajectory H04: Steps 2–6 (K2, K3 actions).  
- No terminal reward achieved, but intermediate steps confirm partial rules.
