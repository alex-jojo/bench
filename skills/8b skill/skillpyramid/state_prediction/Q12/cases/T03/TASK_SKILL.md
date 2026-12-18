# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the rearrangement rule for K2 (Green) when both cards are in the left half (positions 1-3) to determine the new queue state.

## Possible Strategies
1. Confirm K2's inspection color is Green.
2. Verify both Green cards are in positions 1-3 (BOTH_LEFT case).
3. Execute the rule: Move the left Green card to position 6.

## Retrieved Lessons
- **rearrangement-rules-keys-k1-k2-k3**: For K2 in BOTH_LEFT, move the left Green card to position 6. Example: G at positions 1 and 2 → move left G to position 6.

## Execution Checklist
- **Confirm Inspection Color**: Ensure K2 is assigned Green (inspection_colors: {"K1": "B", "K2": "G", "K3": "R"}).
- **Verify Position Case**: Check both Green cards are in positions 1-3. Current queue: [R77, G91, G68, B76, B31, R51] → G91 (pos 2), G68 (pos 3) → BOTH_LEFT.
- **Execute Rule**: Move left Green card (G91 at pos 2) to position 6. Replace R51 (pos 6) with G91. New queue: [R77, G68, B76, B31, R51, G91].

## Cautions
- Ensure the left Green card is moved, not the right one.
- The card at position 6 (R51) is replaced, but no other cards are shifted.
- Actions that leave the queue unchanged still cost one action.

Current observations and environment feedback always override this skill.