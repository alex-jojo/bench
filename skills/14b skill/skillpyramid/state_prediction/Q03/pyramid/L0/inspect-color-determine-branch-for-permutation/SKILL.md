---
name: inspect-color-determine-branch-for-permutation
description: |
  Determine the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) for a key's color and prepare for permutation application.
---

# Inspect Color and Determine Branch for Permutation

## Purpose
Identify the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the two cards of the inspected color based on their positions in the queue. This determines how the permutation will be applied for the selected key.

## When to Use
Before applying any permutation rule for a key press, when the two cards of the inspected color are in the queue.

## Inputs / Expected Context
- The current queue state (six distinct cards with colors R, B, G, each appearing twice).
- The key pressed (K1, K2, K3), which determines the inspected color (G, R, B).

## Workflow
1. **Inspect the color** assigned to the chosen key (K1: G, K2: R, K3: B).
2. **Identify the positions** of both cards of that color in the queue.
3. **Determine the branch**:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **SPLIT**: One card in positions 1–3, one in positions 4–6.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
4. **Provide the branch** to higher-level skills for permutation application.

## Verification
- Confirm that both cards of the inspected color are correctly identified.
- Ensure the branch classification matches the positions of the two cards.

## Constraints / Guardrails
- This skill does not apply permutations directly; it only identifies the branch for permutation rules defined in higher-level skills.
- If both cards of the inspected color are not present in the queue, this skill cannot determine a branch (unresolved case).

## Output
- The branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color, to be used by higher-level skills for permutation application.
