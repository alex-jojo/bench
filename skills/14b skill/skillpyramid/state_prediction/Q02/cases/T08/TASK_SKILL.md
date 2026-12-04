# Color-Based Queue Prediction for K2 (G) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color G) when both G cards are in the left half (positions 1-3).

## Possible Strategies
Apply the color-specific rearrangement rule for K2 when the inspected color (G) is in the BOTH_LEFT configuration. Based on observed patterns in lower-level skills, this involves moving the second G card to the end of the queue.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Conditional card swaps depend on color distribution and position halves. For K2/G in BOTH_LEFT, the second G card is moved to the end.
- **state-prediction-q02-h03**: Confirms that when K2 is pressed and both G cards are in the left half, the second G card is moved to position 6 (the end of the queue).

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue (G13 and G59).
2. **Validate position case**: Confirm both G cards are in positions 1-3 (positions 2 and 3 in the current queue).
3. **Apply K2-specific rule**: Move the second G card (G59 at position 3) to the end of the queue (position 6).
4. **Generate predicted state**: The resulting queue becomes [B22, G13, R48, B71, R1, G59].

## Cautions
- This rule applies only when both G cards are in the left half. If the position case changes (e.g., SPLIT or BOTH_RIGHT), the rearrangement rule may differ.
- The exact transformation is derived from observed patterns in skill `state-prediction-q02-h03` and may not be explicitly documented in other skills.

Current observations and environment feedback always override this skill.