---
name: state-prediction-q04-h14
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Supported Rules:**

- **K1 (Red):**  
  When both red cards are in positions 1–3 (**BOTH_LEFT**), the right half (positions 4–6) is **rotated left once**.  
  *Evidence:* Trajectory H14, Step 1: Initial right half `[G43, B96, B33]` → `[B96, B33, G43]` after K1 press.

- **K3 (Blue):**  
  When both blue cards are in positions 4–6 (**BOTH_RIGHT**), the **right half is modified** by swapping the first blue card into the left half (position 3) and the second blue card into position 5, while the red card from position 2 moves to position 6.  
  *Evidence:* Trajectory H14, Step 2: Blue cards `[B96, B33]` in positions 4–5 → `[B96` in position 3, `B33` in position 5, and `R70` moves to position 6.

  When blue cards are **split** (one in positions 1–3, one in 4–6), the **right half is reversed**.  
  *Evidence:* Trajectory H14, Step 3: Right half `[B33, G43, R70]` → `[R70, G43, B33]` after K3 press.

**Unresolved Cases:**
- **K1 (Red) with SPLIT** (e.g., red cards in positions 1 and 4): The effect on the queue is not fully determined (only one example). The right half changes unpredictably, and further data is needed to confirm a pattern.
- **K2 (Green):** No actions involving K2 are recorded in this trajectory, so its behavior remains untested.
