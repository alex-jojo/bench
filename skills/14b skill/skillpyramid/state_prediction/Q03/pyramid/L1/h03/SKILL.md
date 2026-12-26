---
name: state-prediction-q03-h03
description: |
  **Skill for instance Q03:**
---

# State Prediction for Instance Q03

## Purpose
Apply key-specific permutation rules to the queue state based on the inspected color's branch (BOTH_LEFT/SPLIT/BOTH_RIGHT).

## When to Use
After pressing a key (K1/K2/K3) and determining the branch for its assigned color, when executing the corresponding permutation rule for that key and branch.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).
- The branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) determined by [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation | provides: branch classification].

## Workflow
1. [reuse skill: inspect-color-determine-branch-for-permutation | when: before permutation | provides: branch classification]
2. Based on the key and branch, apply the following permutation rules:
   - **K1 (G):**
     - **BOTH_RIGHT:** Rotate positions 2–6 left by one (observed in H03 step 2: `["R88","B71","R54","G8","B77","G77"]` → `["R88","R54","G8","B77","G77","B71"]`).
     - **SPLIT:** Swap positions 1 and 3 (observed in H03 step 3: `["R88","R54","G8","B77","G77","B71"]` → `["G8","R54","R88","B77","G77","B71"]`).
     - *Unresolved:* No data on K1 when both green are in the left (BOTH_LEFT).
   - **K2 (R):**
     - **BOTH_LEFT:** Swap positions 1–6 and 2–3 (observed in H03 step 4: `["G8","R54","R88","B77","G77","B71"]` → `["B71","G8","R54","R88","B77","G77"]`).
     - *Unresolved:* No data on K2 when red are split or both in the right.
   - **K3 (B):**
     - **BOTH_LEFT:** Swap positions 3 and 5 (observed in H03 step 1: `["R88","B71","B77","G8","R54","G77"]` → `["R88","B71","R54","G8","B77","G77"]`).
     - *Unresolved:* No data on K3 when blue are split or both in the right.

## Verification
- Confirm the branch classification matches the positions of the two cards of the inspected color.
- Validate that the permutation rule for the key and branch produces the expected queue rearrangement.

## Constraints / Guardrails
- Permutation rules are key-specific and branch-specific; unresolved cases remain unimplemented.
- This skill assumes the branch classification is already determined by the reused skill.
- If both cards of the inspected color are not present in the queue, the branch classification is unresolved, and no permutation is applied.

## Output
- The transformed queue state after applying the key-specific permutation rule for the determined branch.
