---
name: state-prediction-q03-h13
description: |
  Skill: Key Press Rearrangement Rules for Q03 (Delegates to Inspection)
---

### Skill: Key Press Rearrangement Rules for Q03 (Delegates to Inspection)

**Observed Rules:**
- **K1 (G):**
  - **SPLIT**: Swap positions 1 ↔ 3 (e.g., step 2: `["G66","B87","B84",...]` → `["B84","B87","G66",...]`).
  - **BOTH_RIGHT**: Swap positions 4 ↔ 6, shifting green cards left (e.g., step 4: `["R26","G66","G75"]` → `["G66","G75","B87"]`).

- **K2 (R):**
  - **BOTH_RIGHT**: Swap positions 2 ↔ 6 (e.g., step 1: `["G75",...]` → `["B87",...]`).
  - **BOTH_LEFT**: Swap positions 1 ↔ 6 (e.g., step 5: `["B84",...]` → `["B87",...]`).

- **K3 (B):**
  - **BOTH_LEFT**: Swap positions 3 ↔ 5 (e.g., step 3: `["G66",...]` → `["R95",...]`).

**Unresolved Cases:**
- K1's behavior when green cards are **BOTH_LEFT** (positions 1–3) or **SPLIT** (e.g., positions 2 and 5) is untested.
- K3's behavior when blue cards are **BOTH_RIGHT** (positions 4–6) is untested.
- No evidence for K1 or K3 when the inspected color is **SPLIT** (e.g., K2 with red cards split across halves).

**Trajectory Evidence:**
- H13 confirms the above rules for K1 (steps 2, 4), K2 (steps 1, 5), and K3 (step 3).
- The reward of 0 indicates the goal was not reached, but intermediate steps are valid.

## Purpose
Apply specific permutation rules for key presses (K1, K2, K3) after determining the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) via inspection.

## When to Use
After using [reuse skill: inspect-color-determine-branch-for-permutation | when: before applying permutation rules for key press | provides: branch classification for permutation application], when the branch is known for the selected key's color.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).
- The branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the inspect-color-determine-branch-for-permutation skill.

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before applying permutation rules for key press | provides: branch classification for permutation application]
2. Based on the key and branch, apply the corresponding permutation rule:
   - **K1 (G):**
     - **SPLIT**: Swap positions 1 ↔ 3.
     - **BOTH_RIGHT**: Swap positions 4 ↔ 6.
   - **K2 (R):**
     - **BOTH_RIGHT**: Swap positions 2 ↔ 6.
     - **BOTH_LEFT**: Swap positions 1 ↔ 6.
   - **K3 (B):**
     - **BOTH_LEFT**: Swap positions 3 ↔ 5.

## Verification
- Confirm that the branch was correctly determined by the inspection skill.
- Verify that the permutation rule matches the key and branch.
- Ensure the queue is updated according to the applied swap rule.

## Constraints / Guardrails
- This skill assumes the branch has already been determined by the inspection skill.
- Unresolved cases (e.g., untested branches) remain unaddressed and may require further testing.
- If the branch is SPLIT for K1 or K3, or for K2 with red cards split, this skill cannot apply a rule.

## Output
- Updated queue state after applying the permutation rule for the selected key and branch.
