---
name: state-prediction-q06-h13
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Observed Rules:**
- **K2 (Blue):** When both blue cards are in the **left half (positions 1-3)**, pressing K2 swaps them to **positions 2 and 4**.  
  - *Evidence:* Trajectory H13, step 2: Initial blue cards at positions 1 and 3 → after K2, they move to positions 2 and 4.

- **K3 (Red):** When both red cards are in the **right half (positions 4-6)**, pressing K3 swaps them to **positions 4 and 6**.  
  - *Evidence:* Trajectory H13, step 1: Initial red cards at positions 4 and 5 → after K3, they move to positions 4 and 6.

**Unresolved Cases:**
- **K1 (Green):** No consistent rule is established for all cases.  
  - *Split Case (one green in left, one in right):* In some steps, pressing K1 moves the right green card to the **end of the queue** (e.g., step 3: G93 moves from position 5 to 6). In other steps, it swaps the right green with a card in the **middle** (e.g., step 7: G93 moves from position 5 to 4). This suggests variability or additional dependencies not yet observed.

**Untested Possibilities:**
- Effects of **K1** when both green cards are in the **left** or **right** halves (BOTH_LEFT/BOTH_RIGHT).  
- Effects of **K2** when blue cards are **split** in different positions (e.g., positions 2 and 5 vs. 1 and 6).  
- Effects of **K3** when red cards are split or in the left half.

**Conclusion:**  
Use K2 to swap blue cards in the left half and K3 to swap red cards in the right half. Avoid relying on K1 for deterministic outcomes until further evidence is available.
