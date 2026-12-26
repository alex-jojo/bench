---
name: state-prediction-q11-h07
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**

1. **K1 (R) with SPLIT**  
   - When both R cards are in different halves (e.g., positions 2 and 6 or 3 and 6), **rotate the first three cards right** (positions 1→2, 2→3, 3→1).  
   - *Evidence*: Trajectory H07 steps 3 and 4. Pressing K1 with SPLIT caused the first three cards to rotate right.

2. **K2 (G) with BOTH_RIGHT**  
   - When both G cards are in the right half (positions 4–6), **move the first three cards to the end** (positions 1–3 → 4–6).  
   - *Evidence*: Trajectory H07 step 2. Pressing K2 with BOTH_RIGHT shifted the first three cards to the end.

3. **K3 (B) with SPLIT**  
   - When both B cards are split (one in first half, one in second half), **move the left B to position 2**, the right B to position 6, and the card originally at position 2 to position 6.  
   - *Evidence*: Trajectory H07 step 1. Pressing K3 with SPLIT swapped B33 (position 3) to 2 and G65 (position 2) to 6.

**Unresolved Cases:**  
- No evidence for K1 with BOTH_LEFT or BOTH_RIGHT, K2 with BOTH_LEFT, or K3 with BOTH_LEFT. These remain untested.  
- The exact behavior of K3 with SPLIT may vary if the split positions change (e.g., one B in positions 1–3 and the other in 4–6 but different specific positions).  

**Conclusion:**  
Apply the above rules for the tested branches (K1 SPLIT, K2 BOTH_RIGHT, K3 SPLIT). Avoid assumptions for untested branches.  

*Cited Trajectory*: H07.
