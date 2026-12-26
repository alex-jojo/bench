# Queue Rearrangement for K2 (G) - BOTH_RIGHT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color G) when both green cards are in the right half (positions 4-6).

## Possible Strategies
Apply the K2-BOTH_RIGHT rearrangement rule from state-prediction-q02-h07: When both green cards are in the right half, the green card in position 5 moves to the front (position 1), and the green card in position 4 moves to position 5. Other cards remain in their original positions.

## Retrieved Lessons
- From **state-prediction-q02-h07**: When both green cards are in the right half (positions 4-6), pressing K2 swaps their positions with the green card in position 5 moving to position 1 and the green card in position 4 moving to position 5.
- From **color-branch-rearrangement-strategy**: Branch identification (BOTH_RIGHT) must precede transformation, and the exact permutation rules are determined by lower-level skills.

## Execution Checklist
1. **Identify Branch**: Confirm both green cards are in positions 4-6 (BOTH_RIGHT).
2. **Apply Rule**: 
   - Move the green card in position 5 to position 1.
   - Move the green card in position 4 to position 5.
   - Leave all other cards in their original positions.
3. **Construct New Queue**: 
   - Position 1: Green card from original position 5.
   - Position 5: Green card from original position 4.
   - Positions 2, 3, 6: Unchanged.

## Cautions
- This rule applies only when both green cards are in the right half (positions 4-6). If the branch is different (SPLIT or BOTH_LEFT), this rule does not apply.
- The rule assumes consistent behavior for K2-BOTH_RIGHT across all states, as observed in state-prediction-q02-h07.

Current observations and environment feedback always override this skill.