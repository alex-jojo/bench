---
name: state-prediction-q04-h02
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K2 (G) - BOTH_RIGHT:** When both G cards are in positions 4–6, the rightmost G card moves to position 1, and the rest of the queue shifts right by one (e.g., H02 step 1: G98 from pos6 → pos1; others shift right).
- **K3 (B) - SPLIT:** When B cards are split (one in 1–3, one in 4–6), the right B card swaps with the card in position 4 (e.g., H02 steps 2 and 4: B98/B23 from pos6 → pos4, and pos4 card moves to pos6).

**Unresolved Cases:**
- **K1 (R) - SPLIT:** Observed in H02 step 3, where R99 (pos6) moved to pos5, and B23 (pos3) moved to pos6. However, this specific pattern may not generalize without further evidence.
- **K1 (R) - BOTH_LEFT/RIGHT:** No observed cases; behavior unknown.
- **K2 (G) - SPLIT/BOTH_LEFT:** Not tested in the trajectory.
- **K3 (B) - BOTH_LEFT/RIGHT:** Not tested in the trajectory.

**Observations from H02:**
- K2’s action in step 1 confirms the **BOTH_RIGHT** rule.
- K3’s actions in steps 2 and 4 confirm the **SPLIT** rule.
- K1’s action in step 3 shows a possible **SPLIT** behavior but requires more data to validate.
