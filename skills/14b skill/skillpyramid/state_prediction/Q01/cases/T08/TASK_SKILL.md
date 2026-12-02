# Predict Queue After K2 Press (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (which inspects color B) when both blue cards are in the left half (positions 1–3).

## Possible Strategies
Apply the K2-specific rearrangement rule for the BOTH_LEFT position case, which involves moving the rightmost blue card in the left half to the end of the queue.

## Retrieved Lessons
- **color-based-card-rearrangement**: Key presses trigger deterministic rearrangements based on color-specific spatial configurations.
- **state-prediction-q01-h13**: When K2 is pressed and both blue cards are in the left half (BOTH_LEFT), the rightmost blue card in the left half is moved to the end of the queue.
- **state-prediction-q01-h02**: Confirms that K2 has distinct behaviors for different position cases (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Execution Checklist
1. Confirm the current queue: [B76, B63, R16, R25, G36, G31]
2. Identify the blue cards (B76 at position 1, B63 at position 2)
3. Verify the position case is BOTH_LEFT (both blue cards in positions 1–3)
4. Apply the K2-BOTH_LEFT rule: Move the rightmost blue card in the left half (B63 at position 2) to the end of the queue
5. Update the queue: [B76, R16, R25, G36, G31, B63]

## Cautions
- Rearrangement rules may vary between instances; ensure the position case matches exactly.
- Budget constraints limit to a single action; avoid unnecessary steps.
- Always verify the position case before applying a rule (BOTH_LEFT, SPLIT, BOTH_RIGHT).

Current observations and environment feedback always override this skill.