# Color-Driven Rearrangement Based on Key and Card Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with the case "BOTH_LEFT" and inspecting color R, given the initial queue.

## Possible Strategies
1. Identify the color assigned to K2 (R) and confirm both R cards are in the left half (positions 1–3).
2. Apply the "BOTH_LEFT" rearrangement rule for R cards.
3. Verify the resulting queue state after the press.

## Retrieved Lessons
- **color-driven-rearrangement-based-on-key-and-card-positions**: Orchestrates color-based card rearrangements using key presses and position-based rules.
- **state-prediction-q08-h15**: Key presses affect only the two cards of the assigned color, rearranged based on their positions (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **state-prediction-q08-h17**: K2 (R) with SPLIT moves the left R card to the front; for BOTH_LEFT, cards remain in the left half if already there.

## Execution Checklist
1. **Confirm inspection color**: K2 inspects R.
2. **Locate R cards**: Check positions of R92 (position 1) and R18 (position 2) in the initial queue.
3. **Determine case**: Both R cards are in positions 1–3 → "BOTH_LEFT".
4. **Apply rule**: Since both R cards are already in the left half, no rearrangement occurs (queue remains unchanged).
5. **Verify result**: The queue after pressing K2 is identical to the initial queue: [R92, R18, B80, G1, B82, G80].

## Cautions
- The same key-case combination (K2 + BOTH_LEFT) always uses the same rearrangement rule.
- Pressing a key with no change to the queue still costs one action.
- The queue must always contain six distinct cards.
- If the target state is not achieved, the skill may need to adjust tactics or recheck the case classification.