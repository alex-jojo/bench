---
name: state-prediction-tk12-h11
description: |
  **Skill Output:**
---

**Skill Output:**

The trajectory H11 establishes that for **V1**, when opened, the assigned tanks A and B are always decreased by 1 (A → -1, B → 0) regardless of the comparison between A and B (HIGH, EQUAL, or LOW). For **V3**, when opened and the comparison between C and D is HIGH (C > D), tank C is decreased by 1 (C → -1) and tank D remains unchanged (D → 0). 

**Rules Supported:**
- **V1**: Always decreases A by 1 and leaves B unchanged, regardless of the comparison between A and B.
- **V3**: When the comparison between C and D is HIGH, decreases C by 1 and leaves D unchanged.

**Unresolved Cases:**
- The effect of V1 on tanks C and D in step 2 (C → +1, D → -1) is inconsistent with the assigned tanks (A and B). This suggests an untested possibility that V1 may also affect other tanks based on the comparison, but the evidence does not confirm this. The observed changes to C and D in step 2 may be due to an error or an unexplained rule. 

**Citations:**
- Trajectory ID: H11, Step 2 (V1 opened with HIGH comparison: A → -1, B → 0, C → +1, D → -1).
- Trajectory ID: H11, Step 3 (V1 opened with EQUAL comparison: A → -1, B → 0, C → 0, D → 0).
- Trajectory ID: H11, Step 1 (V3 opened with HIGH comparison: C → -1, D → 0).
