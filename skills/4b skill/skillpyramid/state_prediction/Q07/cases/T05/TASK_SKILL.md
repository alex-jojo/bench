# Key-Color Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K1 (color B) with case BOTH_LEFT, rearranging other color cards based on the key's color position.

## Possible Strategies
1. Identify the key's color (B) and case (BOTH_LEFT).
2. Locate the two B cards in positions 1 and 2 (both in the left half).
3. Apply the rule for BOTH_LEFT: swap the other color's cards (R and G) to the right half.
4. Rearrange the queue accordingly.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges other color cards based on the key's color position.
- **state-prediction-q07-h17**: Applies key-specific rules for B, R, G based on card positions.
- **key-color-position-rearrangement**: Case-based rearrangement logic for key presses.

## Execution Checklist
1. **Identify key's color and case**: K1 (B) with BOTH_LEFT.
2. **Locate B cards**: Positions 1 and 2 (both in left half).
3. **Determine other colors**: R and G (each with two cards).
4. **Apply BOTH_LEFT rule**: Swap other color cards (R and G) to the right half.
   - Move G cards (positions 3 and 4) to right half.
   - R cards (positions 5 and 6) remain in right half.
5. **Generate new queue**:
   - B60, B29, R9, G55, G71, R48.

## Cautions
- Ensure the key's color and case are correctly identified.
- The same key and case always use the same rule.
- The queue remains unchanged if no rearrangement is needed.
- Verify that the other color's cards are swapped according to the key's position.
- Current observations and environment feedback always override this skill.