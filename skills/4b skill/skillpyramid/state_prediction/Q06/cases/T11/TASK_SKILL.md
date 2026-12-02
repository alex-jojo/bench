# Key-Color Position Rearrangement for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with positional case BOTH_LEFT by rearranging the two B cards to the right half.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Confirm they are in positions 1-3 (BOTH_LEFT).
3. Rearrange them to the right half (positions 4-6) while maintaining the queue's six distinct cards.

## Retrieved Lessons
- **Key-color-position-rearrangement**: Rearrange cards based on color and positional case (BOTH_LEFT → move to right half).
- **state-prediction-q06-h19**: For K2 (B) and BOTH_LEFT, move both B cards to the right half.
- **state-prediction-q06-h07**: Color-specific rearrangement rules apply consistently for K2.

## Execution Checklist
1. **Identify B cards**: Check positions 2 and 3 in the current queue ([R18, B32, B79, R79, G62, G11]).
2. **Confirm positional case**: Both B cards are in positions 1-3 (BOTH_LEFT).
3. **Rearrange to right half**: Move B32 and B79 to positions 4 and 5, pushing existing right-half cards (R79, G62, G11) to the right.
4. **Verify queue**: Ensure the new queue maintains six distinct cards with B cards in positions 4-6.

## Cautions
- The same key and case always use the same rearrangement rule.
- Pressing K2 costs one action even if the queue remains unchanged.
- The goal state is only achieved if the target is reached within the budget.