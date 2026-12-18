# Predict Queue After K3 Press with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) with the BOTH_LEFT position case, applying color-specific movement rules.

## Possible Strategies
1. Identify the positions of both Green cards in the current queue.
2. Apply the BOTH_LEFT rearrangement rule for K3, which moves the right Green card to the right half.
3. Generate the next_state by reordering the cards according to the rule.

## Retrieved Lessons
- **state-prediction-q09-h16**: For K3 (G) in BOTH_LEFT case, move the right G card to the right half.
- **position-based-rearrangement**: Use standardized framework to detect position cases and apply movement rules.
- **state-prediction-q09-h04**: For K3 (G) in BOTH_LEFT case, move the right G card to the right half.

## Execution Checklist
1. **Identify Green card positions**: Current queue is [G25, G11, R75, B98, B85, R38]. Both Green cards are at positions 1 and 2 (BOTH_LEFT).
2. **Apply BOTH_LEFT rule for K3**: Move the right Green card (G11 at position 2) to the right half (positions 4-6).
3. **Execute movement**: Swap G11 (position 2) with B98 (position 4). The new queue becomes [G25, B98, R75, G11, B85, R38].

## Cautions
- Ensure the movement rule is correctly applied for the identified case.
- Actions that leave the queue unchanged still cost an action.
- Verify the final queue matches the expected rearrangement patterns for the identified case and color-specific rules.

Current observations and environment feedback always override this skill.