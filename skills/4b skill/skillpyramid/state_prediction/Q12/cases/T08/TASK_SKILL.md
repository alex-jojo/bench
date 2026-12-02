# Predict Queue After K3 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT case, using color-specific key rules and positional case logic.

## Possible Strategies
1. Identify the two red (R) cards in the current queue.
2. Verify their positions: one in the first half (positions 1–3), one in the second half (positions 4–6).
3. Apply the SPLIT case rule for K3: move the left card (first half) to the end of the queue, and the right card (second half) to the front.
4. Generate the predicted queue state.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement-based-on-positional-cases**: Maps K3 to red (R) and defines SPLIT case rules.
- **state-prediction-q12-h09**: Specifies that for SPLIT cases, the left card is moved to the end and the right card to the front.

## Execution Checklist
1. **Locate R Cards**: Check the current queue for two cards with "R" in their IDs.
   - Current queue: G93 B98 R50 B5 R45 G15.
   - R cards are at positions 3 (R50) and 5 (R45).
2. **Verify Positional Case**: Confirm one R is in the first half (position 3), one in the second half (position 5).
3. **Apply SPLIT Rule**: 
   - Move the left R (R50 at position 3) to the end (position 6).
   - Move the right R (R45 at position 5) to the front (position 1).
4. **Generate Predicted Queue**: 
   - New queue: R45 (from position 5) at front, followed by G93, B98, B5, G15, and R50 (from position 3) at end.

## Cautions
- Same key/case combination always uses identical rearrangement rule.
- Queue IDs remain unchanged; only positions of target cards are altered.
- Current observations and environment feedback always override this skill.