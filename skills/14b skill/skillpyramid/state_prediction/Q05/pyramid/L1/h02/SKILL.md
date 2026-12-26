---
name: state-prediction-q05-h02
description: |
  Skill: Key Press Rearrangement Rules for Q05
---

### Skill: Key Press Rearrangement Rules for Q05

**Supported Rules:**

- **K2 (R inspection):**  
  - **BOTH_LEFT (R cards in positions 1-3):** Swap the first two R cards with the fourth and sixth cards.  
    *Example:* Trajectory H02 Step 1: R10/R45 (positions 1-2) swapped with B8 (position 4) and B47 (position 6).  

- **K1 (B inspection):**  
  - **BOTH_RIGHT (B cards in positions 4-6):** Move the leftmost B (position 4) to the front (position 1).  
    *Example:* Trajectory H02 Step 3: B47 (position 4) moved to position 1.  
  - **BOTH_LEFT (B cards in positions 1-3):** Swap the R cards in positions 3 and 4.  
    *Example:* Trajectory H02 Step 5: R10/R45 (positions 4-5) swapped to positions 3-4.  

- **K3 (G inspection):**  
  - **SPLIT (G cards in positions 1-3 and 4-6):** Move the left G to position 1 if it is in the left half (positions 1-3).  
    *Example:* Trajectory H02 Step 2: G37 (position 3) moved to position 1.  
    *Unresolved:* Step 4 shows G37 (position 2) moved to position 3 instead, suggesting potential variation or additional conditions not captured by the observed trajectory.

**Unresolved Cases:**  
- K3's SPLIT rule may not be fully consistent (e.g., Step 4 vs. Step 2). Further data is needed to confirm if the rule depends on the exact positions of the G cards or other factors.  

**Applicability:**  
- Rules are supported by the trajectory H02.  
- K3's SPLIT rule remains ambiguous due to conflicting outcomes.  

**Cited Trajectory:** H02 (Steps 1, 3, 5 for K1/K2; Steps 2, 4 for K3).

# Key Press Rearrangement Rules for Q05

## Purpose
Apply key-specific queue rearrangement rules based on the inspection color and branch type, delegating core logic to the `color-branch-rearrangement` framework.

## When to Use
When executing a key press (K1/K2/K3) and the inspected color's cards are in a specific branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press with identified branch type | provides: queue rearrangement based on key and branch]
2. Verify that the queue has been rearranged according to the key-specific permutation rules for the identified branch type, without modifying any other cards.

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards.

## Constraints / Guardrails
- This skill relies on the `color-branch-rearrangement` framework to handle the core logic of identifying positions, determining branch types, and executing permutations.
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the branch type cannot be determined.

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type.
