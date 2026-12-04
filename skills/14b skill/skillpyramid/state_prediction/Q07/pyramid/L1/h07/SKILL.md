---
name: state-prediction-q07-h07
description: |
  Provisional Skill for Instance Q07 with Reused Color-Positional Logic
---

### Provisional Skill for Instance Q07

**Observed Rules:**
- **K1 (B):** When the two blue cards are in **SPLIT** positions (one in positions 1-3, one in 4-6), the **right blue card** moves to the **left half**, and the card it displaces moves to the **end** of the queue.  
  - *Evidence:* Trajectory H07, Step 1: Blue cards at positions 1 and 4 → After K1, B13 (originally at 4) moves to position 3, and R62 (originally at 3) moves to position 6.

- **K2 (R):** When the two red cards are in **SPLIT** positions (one in positions 1-3, one in 4-6), the **first card** (position 1) swaps with the **fifth card** (position 5), and the **fourth card** (position 4) swaps with the **fifth card** (position 5).  
  - *Evidence:* Trajectory H07, Steps 2–4: Red cards at positions 2 and 6 → After K2, positions 1 and 5 swap, and positions 4 and 5 swap (e.g., G56 ↔ B65 and G52 ↔ B13 in Step 2).

**Unresolved Cases:**
- **K3 (G):** No observed actions in this trajectory. The effect of K3 is **untested**.
- **BOTH_LEFT/BOTH_RIGHT:** No instances of the inspected color (B, R, G) being in BOTH_LEFT (positions 1–3) or BOTH_RIGHT (positions 4–6) in this trajectory. These cases remain **untested**.

**Limitations:**
- The rules above are derived from a single trajectory and may not generalize. For example, K2’s effect on SPLIT red cards might involve additional swaps or dependencies not captured here.
- The terminal reward of 0 suggests the budget was exhausted without reaching the goal, but individual steps (e.g., K2’s swaps) were executed correctly.

## Workflow
1. [reuse skill: color-positional-rearrangement | when: before key press | provides: case determination]
2. For **K1 (B)**:
   - If the case is **SPLIT**, move the **right blue card** to the **left half** and displace the card it replaces to the **end** of the queue.
3. For **K2 (R)**:
   - If the case is **SPLIT**, swap **position 1** with **position 5**, and swap **position 4** with **position 5**.
4. For **K3 (G)**: No action defined for this trajectory.
