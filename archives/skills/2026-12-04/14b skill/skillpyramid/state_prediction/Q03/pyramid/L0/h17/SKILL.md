---
name: state-prediction-q03-h17
description: |
  Skill for Instance Q03
---

### Skill for Instance Q03

**Supported Rules:**
- **K3 (B) with SPLIT**: When both B cards are split (one in positions 1–3, one in 4–6), pressing **K3** moves the **left B to the front** and the **right B to the end**, rotating the queue left by one. This is supported by steps 3–5 of trajectory **H17**, where repeated K3 presses with SPLIT progressively shifted B cards toward their goal positions.

**Applicability:**
- This rule applies when B cards are split (SPLIT) and K3 is pressed. It explains the transition from `["R7","B34","R24","B70","G56","G80"]` (step 3) to `["B34","R24","G80","G56","B70","R7"]` (step 4), and subsequently to the goal state.

**Unresolved Cases:**
- The initial K3 press in step 2 (before: `["G80","R7","B34","R24","B70","G56"]`) does not align with the SPLIT rule (B34 and B70 are split, but the result doesn't follow the observed pattern). This suggests the rule may require additional conditions (e.g., B card positions relative to the queue midpoint) or that step 2's outcome is an exception.

**Citations:**
- Trajectory **H17**, steps 3–5 confirm the SPLIT rule for K3. Step 2 remains unexplained by this rule.
