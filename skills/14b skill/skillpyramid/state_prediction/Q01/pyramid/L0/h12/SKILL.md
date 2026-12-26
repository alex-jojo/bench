---
name: state-prediction-q01-h12
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):** When the two red cards are split (one in left half, one in right half), move the **right-side red card** to the **left end** of the queue.  
  - *Evidence:* Trajectory H12, Step 2: Red cards were at positions 3 (R66) and 6 (R28). Pressing K1 moved R28 (right-side) to position 1.

- **K2 (Blue):**  
  - **BOTH_LEFT:** When both blue cards are in the left half, move the **right-side blue card** to the **end** of the queue.  
    - *Evidence:* Trajectory H12, Step 3: Blue cards were at positions 2 (B65) and 3 (B89). Pressing K2 moved B89 (right-side) to position 6.  
  - **SPLIT:** When blue cards are split (one in left, one in right), **swap** the two blue cards.  
    - *Evidence:* Trajectory H12, Step 4: Blue cards were at positions 2 (B65) and 6 (B89). Pressing K2 swapped their positions.

- **K3 (Green):** When both green cards are in the right half, **swap** them.  
  - *Evidence:* Trajectory H12, Step 1: Green cards were at positions 4 (G37) and 5 (G8). Pressing K3 swapped their positions.

**Applicability:**  
- These rules apply when the inspected color’s cards are in the specified branch (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- The same key and branch always follow the same rule (e.g., K2’s SPLIT behavior is consistent across steps).

**Unresolved Cases:**  
- No evidence for K1’s behavior when red cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3’s behavior when greens are SPLIT.  
- No evidence for K2’s behavior when blues are BOTH_RIGHT.

**Trajectory Cited:** H12 (Steps 1–4).
