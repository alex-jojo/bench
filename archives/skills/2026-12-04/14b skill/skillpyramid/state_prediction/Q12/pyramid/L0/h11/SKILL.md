---
name: state-prediction-q12-h11
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Observed Rules**  
- **K1 (B):**  
  - When **BOTH_LEFT** (e.g., B cards in positions 1–3), swaps the leftmost B with the card in position 3 (e.g., step 3: B4 moved to position 1).  
  - When **SPLIT** (e.g., B cards in positions 3 and 6), moves the right B to position 4 (e.g., step 1: B68 moved from 3 → 4; step 4: B68 stays at 4, but G36 moved to front).  

- **K2 (G):**  
  - When **SPLIT** (e.g., G cards in positions 3 and 5), swaps the left G with the card in position 6 (e.g., step 2: G25 moved to 6; step 5: G25 moved to 3).  

- **K3 (R):**  
  - When **BOTH_LEFT** (e.g., R cards in positions 1–2), shifts both R cards right by one, pushing the card in position 3 to the front (e.g., step 3: R36/R90 moved to 2–3; B4 moved to 1).  
  - When **SPLIT** (e.g., R cards in positions 4 and 6), moves the right R to position 1 (e.g., step 6: R36 moved to 1; step 7: R90 moved to 6).  

**Unresolved Cases**  
- **K1 (B):** The exact rule for SPLIT cases is ambiguous (e.g., step 4 shows G36 moving to front, not directly tied to B cards).  
- **K2 (G):** No observed **BOTH_LEFT** or **BOTH_RIGHT** cases to confirm consistency.  

**Trajectory Evidence**  
- **H11:** Confirmed rules for K1 (BOTH_LEFT, SPLIT), K2 (SPLIT), and K3 (BOTH_LEFT, SPLIT).  
- **Untested:** K1/BOTH_RIGHT, K2/BOTH_LEFT, K2/BOTH_RIGHT, K3/BOTH_RIGHT.  

**Applicability**  
Use these rules to prioritize key presses based on color card positions, but avoid assumptions about unobserved cases.
