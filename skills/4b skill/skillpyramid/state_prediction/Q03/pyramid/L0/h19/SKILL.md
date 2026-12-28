---
name: state-prediction-q03-h19
description: |
  Skill Output
---

### Skill Output

**Rules Supported:**
- **K1 (G):** When the two G cards are split (one in first half, one in second), the left G is moved to the front of the queue, and the right G remains in its original position.
- **K3 (B):** When the two B cards are split (one in first half, one in second), they are swapped to the first half, reversing their order (left B moves to the first available position in the first half, right B moves to the next available position).

**Applicability:**
- **K1:** Applied in the first step (G cards in positions 3 and 6 → G59 moved to front, G44 stays).
- **K3:** Applied in steps 2–5 (B cards split in various positions → swapped to first half, reversed order).

**Unresolved Cases:**
- The rule for K3 when B cards are both in the second half (e.g., positions 4 and 6) is not tested in the provided trajectories. The final step shows B cards at positions 4 and 6, which may indicate a different behavior, but no evidence exists to confirm or refute this.

**Citations:**
- Trajectory ID: H19
- Observations: Steps 1–5 demonstrate consistent rearrangement for K1 and K3 when cards are split. The final goal state is achieved through repeated K3 presses, confirming the rules' effectiveness in this context.
