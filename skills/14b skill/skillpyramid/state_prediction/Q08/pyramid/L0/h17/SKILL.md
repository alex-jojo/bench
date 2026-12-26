---
name: state-prediction-q08-h17
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Observed Rules for Key Actions:**

- **K1 (G - Green):**  
  - **BOTH_RIGHT** (both green cards in positions 4–6):  
    - Move the **leftmost green** (position 5) to **position 1**.  
    - Shift the original first three cards (positions 1–3) **right by one** (position 1 → 2, 2 → 3, 3 → 4).  
    - Example: Trajectory H17, step 2 (before: positions 5–6 = G13, G8 → after: G13 at position 1, B85 at 2, R26 at 3).  

- **K2 (R - Red):**  
  - **BOTH_LEFT** (both red cards in positions 1–3):  
    - Move the **card at position 4** to **position 1**.  
    - Move the two reds (positions 1–2) to **positions 2–3**.  
    - Example: Trajectory H17, step 1 (before: positions 1–2 = R26, R34 → after: B85 at 1, R26 at 2, R34 at 3).  
  - **SPLIT** (one red in 1–3, one in 4–6):  
    - Move the **left red** (position 3) to **position 2**, the **right red** (position 4) to **position 3**.  
    - Move the card at **position 2** to **position 6**.  
    - Example: Trajectory H17, step 3 (before: positions 3–4 = R26, R34 → after: R26 at 2, R34 at 3, B85 at 6).  

- **K3 (B - Blue):**  
  - **BOTH_RIGHT** (both blue cards in positions 4–6):  
    - **Rotate the first three positions right by one** (position 3 → 1, 1 → 2, 2 → 3).  
    - Example: Trajectory H17, step 4 (before: positions 1–3 = G13, R26, R34 → after: R34, G13, R26).  

**Unresolved Cases:**  
- No evidence for **K1 (G)** when colors are split (1–3 and 4–6).  
- No evidence for **K2 (R)** or **K3 (B)** when colors are in other configurations (e.g., K3 with split blues).  

**Applicability:**  
- These rules apply to the observed conditions in trajectory H17.  
- Use the described rearrangements for the same key and branch in future tasks.
