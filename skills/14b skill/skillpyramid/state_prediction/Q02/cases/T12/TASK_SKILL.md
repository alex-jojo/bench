# Queue Rearrangement for K2 with G in BOTH_RIGHT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the inspected color G is in BOTH_RIGHT (positions 4-6) configuration.

## Possible Strategies
1. **Identify G Cards**: Locate both green cards in the current queue.
2. **Confirm Position Case**: Verify they are in positions 4-6 (BOTH_RIGHT).
3. **Apply Rule**: Use the K2-BOTH_RIGHT rearrangement rule from observed patterns.
4. **Generate New Queue**: Rearrange cards based on the rule.

## Retrieved Lessons
- **color-branch-rearrangement-strategy**: Provides framework for key-based queue rearrangement based on color distribution and branch type.
- **state-prediction-q02-h07**: Observed that when both G cards are in the right half (positions 4-6), pressing K2 moves the green card in position 5 to front (position 1), and the green card in position 4 to position 5. This pattern is applied even when greens are in positions 5 and 6 by extending the rule to move the first green in the right half to front and the second to position 5.

## Execution Checklist
1. **Locate G Cards**: Confirm both green cards are in positions 4-6 (BOTH_RIGHT).
2. **Apply Rule**: 
   - Move the green card in position 5 to position 1.
   - Move the green card in position 6 to position 5.
   - Shift other cards to fill remaining positions.
3. **Generate New Queue**: 
   - Original queue: [B94, B85, R41, R78, G14, G62]
   - After K2 press: [G14, B94, B85, R41, G62, R78]

## Cautions
- This rule is derived from observed patterns in state-prediction-q02-h07 and may not account for all edge cases.
- If the green cards are not in positions 4-6, this rule does not apply. Verify position case before execution.
- The exact behavior of K2 in other branches (SPLIT, BOTH_LEFT) is not covered here and requires separate rules.

Current observations and environment feedback always override this skill.