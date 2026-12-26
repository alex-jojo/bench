# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-queue state prediction for tasks involving key presses that inspect specific colors and trigger conditional permutations based on the spatial distribution of the inspected color's cards.

## Possible Strategies
1. Map the pressed key to its inspected color (K1: R, K2: G, K3: B)
2. Identify the positions of both cards of the inspected color in the queue
3. Classify the branch type (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the predefined rearrangement rule for the key-branch pair
5. Generate the new queue state based on the rule

## Retrieved Lessons
- **key-color-branch-rearrangement-pattern** provides the structural framework for conditional rearrangements based on key, inspected color, and branch type.
- **state-prediction-q04-h20** confirms that for K2 (G) in BOTH_LEFT branch, positions 2 ↔ 4 are swapped.

## Execution Checklist
1. Confirm the key press is K2 (inspects color G)
2. Locate both G cards in the queue:
   - Current queue: [G22, R87, G53, R30, B3, B6]
   - G cards at positions 1 and 3 (both in front half)
3. Classify branch as BOTH_LEFT
4. Apply the rule from state-prediction-q04-h20:
   - Swap positions 2 (R87) and 4 (R30)
5. Generate new queue state:
   - [G22, R30, G53, R87, B3, B6]

## Cautions
- This rule applies only to K2-G-BOTH_LEFT as observed in state-prediction-q04-h20
- Avoid assuming the same rule applies to other keys or branch types without verification
- If branch classification is incorrect, the prediction will fail
- The rule may not generalize beyond the observed cases in the provided skills

Current observations and environment feedback always override this skill.