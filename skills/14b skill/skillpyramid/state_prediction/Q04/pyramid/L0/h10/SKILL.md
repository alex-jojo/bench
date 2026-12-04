---
name: state-prediction-q04-h10
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Supported Rules:**
- **Splitting Rule:** Pressing a key when both cards of its inspected color are in the **same half** (BOTH_LEFT or BOTH_RIGHT) will **split** them (move one to the opposite half). This is observed in:
  - **K2 (G)**: Step 1 (BOTH_LEFT → SPLIT), Step 5 (BOTH_RIGHT → SPLIT).
  - **K1 (R)**: Step 8 (BOTH_LEFT → SPLIT).
- **No-Effect Rule:** Pressing a key when the inspected color is **split** (one card in each half) has **no effect**. This is observed in:
  - **K2 (G)**: Step 6 (SPLIT → no change).
  - **K3 (B)**: Step 2 (SPLIT → no change).

**Unresolved Cases:**
- **K1 (R)**: Pressing when both cards are in the left (Step 4) had **no effect**, conflicting with Step 8 (BOTH_LEFT → SPLIT). This suggests the splitting rule may depend on additional factors (e.g., card positions within the half or key-specific behavior).
- **K3 (B)**: Pressing when both cards are in the left (Step 7) had **no effect**, unlike K2’s behavior in Step 1. This implies the splitting rule may not apply uniformly across keys or may require further data.

**Applicability:**
- Use the **Splitting Rule** when both inspected cards are in the same half.
- Avoid pressing keys when the inspected color is split (no effect).
- **Unconfirmed**: Whether the splitting direction (e.g., left→right or right→left) depends on the key or card positions. Further data is needed to resolve this. 

**Trajectory Evidence:**
- **Splitting**: H10 Steps 1, 5, 8.
- **No-Effect**: H10 Steps 2, 6, 7.
