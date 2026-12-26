---
name: state-prediction-q06-h11
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Observed Rules:**
- **K3 (R)**: When the two R cards are split (positions 2 and 4), the last card in the queue (position 6) moves to the front. Example: Trajectory H11, Step 1: `["G31","R96","G23","R47","B4","B85"]` → `["B85","G31","R96","G23","R47","B4"]`.
- **K1 (G)**: When the two G cards are split (positions 2 and 4), positions 4 and 5 swap. Example: Trajectory H11, Step 2: `["B85","G31","R96","G23","R47","B4"]` → `["B85","G31","R96","B4","R47","G23"]`.
- **K2 (B)**: When the two B cards are split (e.g., positions 1 and 4 or 3 and 6), positions 1 and 2 swap. Examples: Trajectory H11, Steps 3 and 4: `["B85","G31","R96","B4","R47","G23"]` → `["G31","R96","B4","R47","G23","B85"]` and `["G31","R96","B4","R47","G23","B85"]` → `["R96","B4","R47","G23","B85","G31"]`.

**Applicability:**
- These rules apply to the observed cases in trajectory H11. The same key and branch (e.g., K2 + SPLIT) consistently triggered the same rearrangement in this instance.

**Unresolved Cases:**
- No evidence rules out alternative explanations (e.g., K2's rule might depend on the exact positions of B cards, not just the split state). A single trajectory cannot confirm or refute broader patterns.

**Citations:**
- Trajectory H11, Steps 1–4.
