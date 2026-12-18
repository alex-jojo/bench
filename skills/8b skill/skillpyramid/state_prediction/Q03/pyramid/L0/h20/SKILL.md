---
name: state-prediction-q03-h20
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position
---

### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**  
For each key, the rearrangement depends on the **case** (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the cards of its associated color. The rules are as follows:  

1. **K1 (G):**  
   - **BOTH_LEFT:** Swap the two G cards with the two B cards in the right half.  
   - **SPLIT:** Swap the G card in the left half with the G card in the right half.  

2. **K2 (R):**  
   - **BOTH_LEFT:** Swap the two R cards with the two B cards in the right half.  
   - **SPLIT:** Swap the R card in the left half with the R card in the right half.  

3. **K3 (B):**  
   - **BOTH_RIGHT:** Swap the two B cards with the two G cards in the left half.  
   - **SPLIT:** Swap the B card in the left half with the B card in the right half.  

**Applicability:**  
- These rules are derived from trajectory **H20**, where key presses altered the queue by swapping cards of the key's color with corresponding cards in the opposite half (for BOTH_LEFT/BOTH_RIGHT) or swapping split cards (for SPLIT).  
- **Unresolved Cases:**  
  - The exact mechanism for **SPLIT** cases (e.g., how cards are identified for swapping) remains ambiguous, as the observed swaps may depend on additional factors not explicitly detailed in the trajectory.  
  - The rules assume that the "corresponding" cards in the opposite half are determined by their positions, but this requires further validation with additional examples.  

**Evidence:**  
- **Trajectory H20** confirms that pressing **K3** when both B cards are in the right half (BOTH_RIGHT) swaps them with G cards in the left half.  
- **K2** in BOTH_LEFT swaps R cards with B cards in the right half.  
- **K1** in SPLIT swaps G cards between halves.  

**Note:** This skill is based on the observed behavior in the provided trajectory and does not account for edge cases or alternative interpretations not tested here.
