# Predict K2 Rearrangement (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both green cards are in the left half (positions 1-3), using color-position correlation patterns from retrieved skills.

## Possible Strategies
1. Verify G card positions match BOTH_LEFT case (positions 1-3)
2. Apply K2's rearrangement rule for BOTH_LEFT: move the rightmost green card to the end of the queue
3. Swap the identified green card with the card currently in position 6
4. Validate against expected transformation rules

## Retrieved Lessons
- **K2 BOTH_LEFT Rule**: Move the rightmost green card to the end of the queue (position 6). This was observed in trajectory H16 where G cards at positions 2 and 3 resulted in the rightmost G (position 3) being moved to position 6.
- **Position Mapping**: The rightmost green card in the left half (positions 1-3) is swapped with the card in position 6, maintaining the six-card structure.

## Execution Checklist
- Confirm both G cards are in positions 1-3 (current queue: positions 2 and 3)
- Identify the rightmost G card (position 3: G59)
- Swap G59 with the card in position 6 (R1)
- Verify the new queue structure: [B22, G13, R1, R48, B71, G59]

## Cautions
- Assumes consistent behavior for K2 in BOTH_LEFT cases
- Requires explicit verification of position mapping
- Action consumes one budget unit even if queue appears unchanged

Current observations and environment feedback always override this skill.