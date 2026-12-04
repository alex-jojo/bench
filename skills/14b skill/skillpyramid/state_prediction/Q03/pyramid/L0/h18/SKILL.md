---
name: state-prediction-q03-h18
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K1 (G - Green):**  
   - **When:** Both G cards are in the right half (positions 4-6, *BOTH_RIGHT*).  
   - **Effect:** Swaps the two G cards to split them (one moves to position 3, the other to position 5).  
   - **Evidence:** Trajectory H18, Step 1: G59 (pos 4) → pos 3; G44 (pos 6) → pos 5.  

2. **K3 (B - Blue):**  
   - **When:** B cards are split (one in left half, one in right half, *SPLIT*).  
   - **Effect:** Moves the left B to the right half and the right B to the left half, shifting their positions closer to the ends of their respective halves.  
   - **Evidence:** Trajectory H18, Steps 2–4: B24 (pos 1 → 6 → 5 → 4); B38 (pos 4 → 3 → 2 → 1).  

3. **K2 (R - Red):**  
   - **When:** R cards are split (one in left half, one in right half, *SPLIT*).  
   - **Effect:** Moves the left R to position 1 and the right R to position 6.  
   - **Evidence:** Trajectory H18, Step 5: R39 (pos 3 → 1); R81 (pos 5 → 6).  

**Unresolved Cases:**  
- K1’s behavior when G cards are in the left half (*BOTH_LEFT*) or split (*SPLIT*).  
- K3’s behavior when B cards are in the left half (*BOTH_LEFT*) or right half (*BOTH_RIGHT*).  
- K2’s behavior when R cards are in the same half (*BOTH_LEFT* or *BOTH_RIGHT*).  

**Applicability:**  
Use the above rules for their specific conditions. Avoid assuming generalizations beyond observed cases (e.g., K3 may not always shift B cards to the ends when split).  

**Trajectory Reference:**  
- H18: Demonstrates K1 (G), K3 (B), and K2 (R) effects in *SPLIT* and *BOTH_RIGHT* scenarios.
