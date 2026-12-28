---
name: state-prediction-q10-h20
description: |
  Skill Output
---

### Skill Output

**Rules Supported:**

1. **K1 (Green):**  
   - **BOTH_LEFT:** When both Green cards are in positions 1–3, they are swapped with the two cards in positions 4–6.  
   - **Example:** Initial queue: `["G88", "B47", "G7", "B40", "R40", "R41"]` → After K1 press: `["R41", "G88", "B47", "G7", "B40", "R40"]`.  
   - **Observation:** Green cards (G88 and G7) move to positions 2 and 4, swapping with right-half cards (R41 and B40).  

2. **K2 (Blue):**  
   - **SPLIT:** When one Blue card is in positions 1–3 and the other in 4–6, they are swapped with the middle cards (positions 3 and 4).  
   - **Example:** Before: `["R41", "B47", "G7", "B40", "R40", "G88"]` → After K2 press: `["R41", "G7", "B40", "R40", "G88", "B47"]`.  
   - **Observation:** Blue cards (B47 and B40) swap with middle cards (G7 and R40).  

3. **K3 (Red):**  
   - **SPLIT:** When one Red card is in positions 1–3 and the other in 4–6, the left card moves to the right half, and the right card moves to the first half.  
   - **Example:** Before: `["R41", "B40", "R40", "G88", "B47", "G7"]` → After K3 press: `["B40", "R40", "G88", "B47", "G7", "R41"]`.  
   - **Observation:** Red cards (R41 and R40) move to positions 6 and 2, swapping halves.  

**Unresolved Cases:**  
- **K2 (Blue):** In step 3, Blue cards (B47 and B40) move from positions 2 and 4 to 6 and 3. This contradicts the SPLIT rule, suggesting a possible variation in rule application.  
- **K3 (Red):** In step 5, Red cards (R41 and R40) move from positions 1 and 4 to 6 and 2, which aligns with the SPLIT rule but requires further validation.  

**Conclusion:**  
The rules for K1, K2, and K3 are consistent with the observed behavior for BOTH_LEFT and SPLIT cases. However, the inconsistency in K2's step 3 indicates a potential edge case or alternative rule that requires further evidence. The skill is based on the provided trajectories and the assumption that the same rule applies for the same key and case.
