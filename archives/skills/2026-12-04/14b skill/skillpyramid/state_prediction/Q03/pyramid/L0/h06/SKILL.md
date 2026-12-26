---
name: state-prediction-q03-h06
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**

- **K3 (B)**  
  - **SPLIT**: When both blue cards are in different halves (e.g., step1: B97 in pos1, B81 in pos5), the left blue card moves to the end (pos6), and the right blue card moves to pos4.  
  - **BOTH_RIGHT**: When both blue cards are in the right half (e.g., step4: B81 in pos5, B97 in pos6), the green cards G4 and G62 swap positions (pos4 ↔ pos2). *This is untested for other cases and may not be a general rule.*

- **K2 (R)**  
  - **SPLIT**: When red cards are split (e.g., step2: R19 in pos1, R36 in pos5), the first non-red card (G62 in pos3) moves to the front (pos1), and R19 moves to pos2.  
  - **BOTH_LEFT**: When both red cards are in the left half (e.g., step6: R19 in pos1, R36 in pos3), the red cards move to positions 2 and 4, and the blue cards B97 and B81 swap (pos6 ↔ pos1). *This may be a coincidence or a secondary effect.*

- **K1 (G)**  
  - **BOTH_LEFT**: When both green cards are in the left half (e.g., step3: G62 in pos1, G4 in pos3), the green cards move to positions 2 and 4. *This may involve swapping with adjacent cards or shifting positions.*

**Unresolved Cases:**  
- K3’s effect on green cards in **BOTH_RIGHT** (step4) lacks a clear pattern and may not be a general rule.  
- K2’s **BOTH_LEFT** action (step6) may involve unintended side effects (e.g., blue card swaps).  
- No evidence for **BOTH_RIGHT** or **SPLIT** rules for K1 or K2 beyond the observed steps.

**Trajectory Evidence:**  
- *H06* steps 1–6 show partial consistency with the above, but no rule is confirmed as universal. Further data is needed to distinguish between plausible explanations.
