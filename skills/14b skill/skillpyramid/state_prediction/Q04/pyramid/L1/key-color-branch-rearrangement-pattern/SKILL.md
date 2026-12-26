---
name: key-color-branch-rearrangement-pattern
description: |
  Abstract pattern for card queue permutations based on key-inspected color and branch conditions
---

# Key-Color Branch-Based Card Rearrangement

## Purpose
Define a high-level schema for card queue permutations using key-inspected color (R/G/B) and branch conditions (BOTH_LEFT, SPLIT, BOTH_RIGHT) to determine specific rearrangement rules.

## When to Use
When executing card-queue transformations in tasks involving three keys (K1, K2, K3) that inspect specific colors (R, G, B) and require conditional permutations based on the spatial distribution of the inspected color's cards.

## Inputs / Expected Context
- A queue of six distinct cards with colors R, G, B (each appearing twice)
- A key press (K1, K2, K3) that inspects a specific color
- The current positions of the two cards of the inspected color

## Workflow
1. **Identify the inspected color** based on the key pressed (K1: R, K2: G, K3: B)
2. **Determine the branch** by checking the positions of the two cards of the inspected color:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **BOTH_RIGHT**: Both cards in positions 4–6
   - **SPLIT**: One card in positions 1–3, the other in 4–6
3. **Apply the branch-specific permutation** defined for the key and branch (e.g., swap positions 1 ↔ 3 for K3/BOTH_LEFT)
4. **Update the queue** according to the permutation rule

## Verification
- Confirm the branch was correctly identified based on the inspected color's card positions
- Validate that the permutation rule for the key and branch was applied as defined in lower-level skills

## Constraints / Guardrails
- Permutation rules are implementation-specific and must be referenced from lower-level skills (e.g., `state-prediction-q04-hXX`)
- This skill does not define concrete permutations but provides the structural framework for conditional rearrangements
- Avoid assuming universal rules for untested branches (e.g., K1/BOTH_RIGHT if no evidence exists)

## Output
A generalized task schema for card rearrangement using key-inspected color and branch conditions, delegating specific permutations to lower-level skills
