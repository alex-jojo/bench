# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) when both G cards are in the left half (positions 1–3).

## Possible Strategies
1. Confirm K3's target color (G) via inspection_colors.
2. Verify the position case (BOTH_LEFT) by checking G card positions.
3. Apply the rearrangement rule for BOTH_LEFT with G: move the right G card to the end of the queue while keeping the left G card in place.

## Retrieved Lessons
- **state-prediction-q01-h13**: For BOTH_LEFT, pressing K3 moves the right G card to position 6.
- **state-prediction-q01-h17**: For split cases, the right card is moved to the end; this extends to BOTH_LEFT.
- **color-positioned-card-rearrangement**: Positional context dictates rearrangement rules, with BOTH_LEFT requiring specific handling.

## Execution Checklist
1. **Confirm Target Color**: K3 corresponds to G (inspection_colors).
2. **Verify Position Case**: Check G card positions (current queue: G35 at 2, G19 at 3 → BOTH_LEFT).
3. **Apply Rule**: Move the right G card (G19 at position 3) to the end of the queue.
4. **Adjust Queue**: Shift remaining cards leftward to fill the gap.

## Cautions
- Ensure position case evaluation is accurate; conflicting rules (e.g., swapping vs. moving) may exist but are resolved by prioritizing positional context.
- Verify no other rules (e.g., split behavior) apply to this scenario.

Current observations and environment feedback always override this skill.