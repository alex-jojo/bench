---
name: state-prediction-q10-h13
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):** When both G cards are in the right half (positions 4–6), pressing K1 swaps them between positions **4 and 6**.  
  *Evidence from step 2 of trajectory H13: G44 and G30 were in positions 4 and 5 → swapped to positions 4 and 6 after K1.*

- **K2 (B):** When the two B cards are **split** (one in left half, one in right half), pressing K2 moves the **left B to position 2** and the **right B to position 5**.  
  *Evidence from steps 1, 3, and 4 of H13: B cards in split configurations consistently resulted in left B → position 2 and right B → position 5.*

**Unresolved Cases:**
- **K2 (B):** Effects when B cards are **both in the left half** (BOTH_LEFT) or **both in the right half** (BOTH_RIGHT) are untested in this trajectory.  
- **K1 (G):** Effects when G cards are **both in the left half** or **split** are untested.  

**Applicability:**  
- The rules apply to the observed configurations in H13.  
- Other configurations (e.g., K2 with BOTH_LEFT/BOTH_RIGHT, K1 with split/LEFT) remain unverified and require further testing.  

**Trajectory Reference:**  
- Trajectory H13 (steps 1–5) confirms the rules for K1 (G: BOTH_RIGHT → swap 4–6) and K2 (B: SPLIT → move left B to 2, right B to 5).
