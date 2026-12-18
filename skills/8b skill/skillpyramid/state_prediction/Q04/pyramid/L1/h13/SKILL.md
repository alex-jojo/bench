---
name: state-prediction-q04-h13
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with split-case delegation
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Rules for K1 (Red):**  
- **BOTH_LEFT**: No change (observed in steps 5 and 7).  
- **BOTH_RIGHT**: Move the rightmost Red card to position 1 (left half), leaving the left Red card in the right half (e.g., step 4: R85 from position 6 → 1, R19 remains at 4).  
- **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for K1 (R) | provides: relocates right Red card to position 4]  

**Rules for K2 (Green):**  
- **BOTH_RIGHT**: Move the rightmost Green card to position 1 (left half), and the left Green card to position 5 (right half) (e.g., step 2: G59 from 6 → 1, G13 from 4 → 5).  
- **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for K2 (G) | provides: relocates right Green card to position 3]  

**Rules for K3 (Blue):**  
- **BOTH_LEFT**: Move the right Blue card leftward (e.g., step 1: B19 from 3 → 2; step 3: B48 from 2 → 1).  
- **BOTH_RIGHT**: Move the left Blue card to position 4 (right half) (e.g., step 6: B48 from 5 → 4; B19 from 6 → 6).  
- **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for K3 (B) | provides: relocates right Blue card to position 4]  

**Key Observations:**  
- **K1** and **K2** both move cards from the right half to the left half when in **BOTH_RIGHT**.  
- **K3** swaps positions of Blue cards in the left half (BOTH_LEFT) and moves the left Blue card to position 4 in the right half (BOTH_RIGHT).  
- **Unresolved Cases**: SPLIT scenarios for all keys are now delegated to the shared skill.  

**Example Trajectory (H13):**  
- Steps 1–7 demonstrate how K1, K2, and K3 rearrange cards to align with the goal state. The final press (K1) completes the sequence by placing R85 and R19 in their correct positions.  

**Note:** This skill is based on observed transitions in the provided trajectory. Split cases are now handled via the shared skill, ensuring consistent behavior across all keys.
