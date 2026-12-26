# Queue Rearrangement Prediction for K3 (G) - BOTH_LEFT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color G) when both G cards are in positions 1-3 (BOTH_LEFT configuration).

## Possible Strategies
Apply the key-specific permutation rule for K3 (G) in the BOTH_LEFT branch, which involves moving the second G card to the end of the queue.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides foundation for key-specific color branch transformations
- **state-prediction-q05-h01**: Confirms K3 (G) in BOTH_LEFT moves the second G card to position 6
- **state-prediction-q05-h18**: Validates that K3's rules are fully defined for all branch types

## Execution Checklist
1. Identify the positions of both G cards in the current queue:
   - Current queue: [G17, R84, G2, B60, B35, R34]
   - G cards are at positions 1 (G17) and 3 (G2)
2. Confirm branch type is BOTH_LEFT (both G cards in positions 1-3)
3. Apply the K3 (G) - BOTH_LEFT rule:
   - Move the second G card (position 3: G2) to position 6
   - Resulting queue: [G17, R84, B60, B35, R34, G2]

## Cautions
- This rule is specific to the K3 (G) key and the BOTH_LEFT branch configuration
- Assumes the rule table defines this exact transformation for K3 (G) - BOTH_LEFT
- Does not apply to other keys or branch configurations

Current observations and environment feedback always override this skill.