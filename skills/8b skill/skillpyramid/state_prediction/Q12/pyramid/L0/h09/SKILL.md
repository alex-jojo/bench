---
name: state-prediction-q12-h09
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses
---

### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K2 (G)**:  
   - **BOTH_RIGHT** → Move both G cards to the front (positions 1–2), swapping with the first two cards.  
   - *Example*: Step 1 (initial G cards at positions 4–5) → G cards move to positions 1–5 (G50 to 1, G2 remains at 5).  

2. **K3 (R)**:  
   - **SPLIT** → Move the right R card to the left half (positions 1–3), swapping with the card immediately before it.  
   - *Example*: Step 2 (R cards at positions 3 and 6) → R18 (position 6) moves to position 5.  

3. **K1 (B)**:  
   - **SPLIT** → Move the left B card to the right half (positions 4–6), swapping with the card immediately after it.  
   - *Example*: Step 3 (B cards at positions 2 and 6) → B11 (position 2) moves to position 3.  

**Applicability:**  
These rules apply when the color’s cards are in the specified configuration. For instance, K2’s BOTH_RIGHT rule was used in Step 1, while K3’s SPLIT rule was applied in Steps 2 and 4.  

**Unresolved Cases:**  
- **BOTH_LEFT** or **BOTH_RIGHT** for K1/B: No evidence in the trajectory to confirm the effect.  
- **SPLIT** for K2/G: The trajectory does not show a case where G cards are split.  

**Evidence:**  
- The terminal reward (1) confirms the goal was achieved using these rules.  
- Step 7 (K3/R) finalizes the goal by moving R44 to position 2 and R18 to position 3, aligning with the rules.  

**Note:** This skill assumes consistent application of the rules across all instances. Untested cases (e.g., BOTH_LEFT for K1) may require further validation.
