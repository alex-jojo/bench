# Predict Queue After K3 Press with B Color Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K3 (color B) with the case BOTH_LEFT, based on the initial queue configuration and color-position-based rearrangement rules.

## Possible Strategies
1. **Identify B cards in the initial queue**: Locate both B cards and confirm their positions match the BOTH_LEFT case (positions 1–3).
2. **Apply K3's B-color rearrangement rule**: Swap the two B cards to the right half (positions 4–6), reversing their order.
3. **Generate predicted queue state**: Rearrange the queue according to the rule and output the resulting configuration.

## Retrieved Lessons
- **Color-Driven Card Rearrangement**: When pressing K3 (B) with BOTH_LEFT, the two B cards are swapped to the right half, reversing their order.
- **Key Press Effects Based on Color and Card Positions**: B cards in BOTH_LEFT positions are moved to the right half, maintaining consistency with observed rules.

## Execution Checklist
1. **Locate B cards**: Check initial queue for B83 (position 1) and B40 (position 3).
2. **Confirm case**: Both B cards are in positions 1–3 (BOTH_LEFT).
3. **Apply rule**: Swap B cards to the right half (positions 4–6), reversing their order (B40 → position 4, B83 → position 5).
4. **Generate new queue**: 
   - Left half (positions 1–3): G28 (original position 2), R63 (original position 4), R13 (original position 5).
   - Right half (positions 4–6): B40 (original position 3), B83 (original position 1), G84 (original position 6).

## Cautions
- **Positional case enforcement**: Ensure the B cards are strictly in the left half before applying the rule.
- **Color inspection logic**: The rule directly depends on the color assigned to K3 (B) and the positional case (BOTH_LEFT).
- **Rule consistency**: The rearrangement rule for BOTH_LEFT applies consistently for K3, but edge cases (e.g., overlapping colors) may require further testing.

Current observations and environment feedback always override this skill.