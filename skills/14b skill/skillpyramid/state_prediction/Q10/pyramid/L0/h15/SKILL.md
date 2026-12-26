---
name: state-prediction-q10-h15
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):**  
  - **BOTH_LEFT**: Move both green cards to positions 2 and 3, and bring the card from position 6 to position 1 (e.g., step 6).  
  - **SPLIT**: Move the left green card to position 1, leaving the right green card in place (e.g., step 4).  
  - **BOTH_RIGHT**: Move both green cards to positions 4 and 5, and shift the card from position 4 to position 6 (e.g., step 2).  

- **K2 (B):**  
  - **SPLIT**: Move the right blue card to position 4, shifting middle cards left (e.g., step 1).  
  - **BOTH_RIGHT**: Swap green cards in positions 2 and 4 (e.g., step 5).  

- **K3 (R):**  
  - **BOTH_LEFT**: Move both red cards to positions 1 and 2, shifting the rest right (e.g., step 3).  

**Applicability:**  
These rules apply when the two cards of the inspected color are in the specified configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT). The rearrangement is deterministic for each key and case.  

**Unresolved Cases:**  
- No evidence for K2 in **BOTH_LEFT** or K3 in **SPLIT** or **BOTH_RIGHT**.  
- No evidence for K1 in **BOTH_RIGHT** when the card from position 4 is not a blue card (e.g., step 2 involved B74, but other cases are untested).  

**Trajectory Evidence:**  
- **H15**: Steps 1–6 confirm the above rules for K1 (G), K2 (B), and K3 (R) in observed configurations.  

**Note:** A single trajectory cannot confirm universal rules, but the observed steps strongly support the above patterns.
