---
name: state-prediction-q01-h08
description: |
  Skill: Key Press Rearrangement Rules for Q01
---

### Skill: Key Press Rearrangement Rules for Q01

**Supported Rules:**
- **K1 (Red):**  
  When **SPLIT** (one red card in positions 1–3, the other in 4–6), pressing K1 moves the **right red card to position 1** and the **left red card to position 2**.  
  *(Observed in H08 steps 1 and 3.)*

- **K2 (Blue):**  
  When **SPLIT** (one blue card in positions 1–3, the other in 4–6), pressing K2 **swaps the two blue cards** between their positions.  
  *(Observed in H08 step 4.)*

- **K3 (Green):**  
  When **BOTH_RIGHT** (both green cards in positions 4–6), pressing K3 **swaps the two green cards**.  
  *(Observed in H08 step 2.)*

**Applicability:**  
These rules apply to the respective key-color pairs and their position states (BOTH_LEFT, BOTH_RIGHT, SPLIT). The trajectory H08 confirms these behaviors for the tested cases.

**Unresolved Cases:**  
- **K1** when **BOTH_LEFT** or **BOTH_RIGHT** (not tested).  
- **K2** when **BOTH_LEFT** or **BOTH_RIGHT** (not tested).  
- **K3** when **BOTH_LEFT** or **SPLIT** (not tested).  

**Note:** A single trajectory cannot establish universal rules; alternative explanations remain possible for untested scenarios.
