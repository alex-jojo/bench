---
name: state-prediction-q10-h14
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**

1. **K1 (G) - BOTH_RIGHT:**
   - When both green cards are in positions 4-6 (right half), pressing K1 swaps the green cards with the card in position 5. 
     - *Example:* In trajectory H14, step 3: Green cards at positions 4 (G74) and 6 (G32). After pressing K1, G74 moves to 5, G32 to 6, and B9 (position 5) moves to 4.
     - *Another Example:* Step 5: Green cards at 4 (G74) and 5 (G32). After pressing K1, G74 stays at 4, G32 moves to 6, and B28 (position 6) moves to 5.

2. **K3 (R) - SPLIT:**
   - When red cards are split (one in left half, one in right half), pressing K3 swaps the left red card to position 2 and the right red card to position 5, while the card at position 1 moves to position 5.
     - *Example:* Step 1: Red cards at 1 (R18) and 4 (R39). After pressing K3, R18 moves to 2, R39 to 5, and B28 (position 5) moves to 1.
     - *Another Example:* Step 2: Red cards at 2 (R18) and 5 (R39). After pressing K3, R18 moves to 3, R39 to 1, and B28 (position 1) moves to 2.

3. **K2 (B) - SPLIT:**
   - When blue cards are split (one in left half, one in right half), pressing K2 swaps the left blue card to position 2 and the right blue card to position 6, while the card at position 3 moves to position 2.
     - *Example:* Step 4: Blue cards at 2 (B28) and 4 (B9). After pressing K2, B28 moves to 6, B9 to 3, and R18 (position 3) moves to 2.

**Unresolved Cases:**
- No evidence yet for K1 when green cards are split (SPLIT) or both in the left half (BOTH_LEFT).
- No evidence for K2 when blue cards are both in the left or right half.
- No evidence for K3 when red cards are both in the left or right half.

**Applicability:**
- The above rules apply to the observed cases in trajectory H14. Use them to guide key presses in similar states.
