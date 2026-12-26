# Predict K1 G Both Left Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and case BOTH_LEFT, applying color-driven rearrangement rules.

## Possible Strategies
1. Identify both G cards in the current queue.
2. Determine their positions relative to the case rule (BOTH_LEFT: both in positions 1–3).
3. Apply the rearrangement rule for K1 and G: move both G cards to the left half (positions 1–3) by swapping adjacent positions if possible.
4. Generate the predicted queue state.

## Retrieved Lessons
- **state-prediction-q10-h14**: Both_LEFT cards are moved to the left half by swapping adjacent positions if possible.
- **state-prediction-q10-h04**: Color-specific swap rule applies, with position-based rearrangement.
- **state-prediction-q10-h16**: BOTH_LEFT cards are moved to the front (positions 1–2).

## Execution Checklist
1. **Locate G cards**: Check positions 1 and 3 in the initial queue.
2. **Apply BOTH_LEFT rule**: Swap G43 (position 3) with R24 (position 2) to move G43 to position 2.
3. **Generate new queue**: Resulting queue is G40, G43, R24, R19, B17, B70.

## Cautions
- Assumes the queue remains unchanged if no rearrangement is needed. Valid only for the specified color, key, and case configuration.
- If the G cards are already in the left half, the rule may involve swapping adjacent positions to move them to the front.
- Current observations and environment feedback always override this skill.