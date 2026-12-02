# Color-Driven Rearrangement Based on Key and Card Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with case BOTH_LEFT, following color-position-based rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the current queue (positions 2 and 3).
2. Apply the BOTH_LEFT case rule: swap the B cards with the first and third elements of the queue.
3. Compute the new queue state after rearrangement.

## Retrieved Lessons
- **color-driven-rearrangement-based-on-key-and-card-positions**: Maps key to color (K3=B), applies position-based case rules (BOTH_LEFT).
- **state-prediction-q08-h10**: Defines B card movement for SPLIT cases (e.g., B cards move to positions 2 and 6).
- **state-prediction-q08-h15**: Explains that BOTH_LEFT cases involve swapping cards within the left half.

## Execution Checklist
1. **Identify B cards**: Locate both B cards in the current queue (positions 2 and 3).
2. **Apply BOTH_LEFT rule**: Swap the B cards with the first and third elements of the queue.
   - First element: R45 → B67
   - Third element: B75 → R45
3. **Compute new queue**: Resulting queue is [B67, R45, B75, G89, G59, R25].
4. **Verify**: Confirm the queue matches the predicted state after applying the rule.

## Cautions
- Assumes consistent case rules for same key/case combinations.
- If the queue remains unchanged, the action still costs one budget.
- The rule for BOTH_LEFT may vary depending on the exact implementation of the environment.

Current observations and environment feedback always override this skill.