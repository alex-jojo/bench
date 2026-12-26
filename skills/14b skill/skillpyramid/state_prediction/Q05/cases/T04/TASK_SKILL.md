# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (G inspection) when the G cards are in a SPLIT configuration (one in positions 1-3, one in positions 4-6) for Instance Q05.

## Possible Strategies
Apply the key-specific permutation rule for K3 (G) with SPLIT branch configuration, as defined in instance-specific rules for Q05.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides the base framework for applying key-specific queue rearrangements based on color and branch type.
- **state-prediction-q05-h15**: Confirms that for K3 (G) with SPLIT branch, the right G card is moved to the front of the queue.
- **state-prediction-q05-h18**: Validates that K3's SPLIT rule is fully supported for Instance Q05 and delegates execution to the base skill.

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue (G54 at position 2, G1 at position 6).
2. **Confirm SPLIT branch**: Verify that one G is in positions 1-3 (G54 at position 2) and one G is in positions 4-6 (G1 at position 6).
3. **Apply K3 SPLIT rule**: Move the right G card (G1 at position 6) to the front of the queue.
4. **Construct new queue**: Rearrange the queue with G1 at the front, followed by the remaining cards in their original order, excluding the moved G card.

## Cautions
- This rule applies specifically to Instance Q05 and may not generalize to other instances.
- Ensure that the branch type (SPLIT) is correctly identified before applying the rule.
- The rule assumes the right G card is moved to the front; no other card positions are modified.

Current observations and environment feedback always override this skill.