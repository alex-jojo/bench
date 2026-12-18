---
name: state-prediction-q07-h06
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 using shared card halves rearrangement
---

# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K3 (Color G)**: 
  - *Split*: Swap the two G cards.  
    Example: Initial positions [3,6] → [6,3] (e.g., H06 step 1).
- **K1 (Color B)**: 
  - *Split*: Move the right B card to the left half (position 3), keeping the left B in place.  
    Example: Initial positions [1,4] → [1,3] (e.g., H06 step 2).
- **K2 (Color R)**: 
  - *Split*: Swap the left and right R cards across halves.  
    Example: Initial positions [2,4] → [3,5] (e.g., H06 step 3).  
  - *Both_Right*: Move the left R card to the left half (position 1), and the right R card to the right half (position 4).  
    Example: Initial positions [3,5] → [1,4] (e.g., H06 step 4).

## Applicability
- Rules are consistent with the observed transitions in H06.  
- *Both_Left* and *Both_Right* cases for K1 and K2 are unresolved, as no examples were provided.

## Unresolved Cases
- **K1 (B)**: Behavior for *Both_Left* or *Both_Right* is unknown.  
- **K2 (R)**: Behavior for *Both_Left* is unknown.  
- **K3 (G)**: Behavior for *Both_Left* or *Both_Right* is unknown.  

## Notes
- The terminal reward (0) indicates the goal was not reached within the budget, but individual steps may have been correct.  
- Rules are derived from the trajectory H06 and assume consistent application of the same rearrangement logic for each key and case.

## Workflow
1. Identify the color associated with the pressed key (K1: Blue, K2: Red, K3: Green).
2. [reuse skill: card-halves-rearrangement | when: split case detected | provides: halve-based card movement]
3. Apply specific movement patterns for each key based on their split case (e.g., K1 moves right card to position 3).
4. If the split case is not recognized, follow the default behavior described in the rules.

## Verification
- Confirm the moved cards occupy positions as per the specific rules (e.g., K1's right card in position 3).
- Ensure the original card positions are adjusted accordingly (e.g., shifting other cards to maintain six-card order).

## Constraints / Guardrails
- Only applicable to split cases (one card in each half) or specific Both_Right cases for K2.
- Does not handle Both_Left, Both_Right, or unobserved cases for other keys.
- Assumes the same movement logic for all keys, with specific rules for K1, K2, and K3 defined in higher-level skills.

## Output
- A new queue state with the target color's cards rearranged according to the specific rules for the pressed key.
