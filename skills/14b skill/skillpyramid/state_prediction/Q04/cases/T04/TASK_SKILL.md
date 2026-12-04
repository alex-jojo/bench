# Key-Press Prediction for Q04 (K3, B, BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement prediction for instance Q04 when pressing K3 (color B) with the position case BOTH_RIGHT.

## Possible Strategies
1. Identify the two blue cards (B86 and B57) in positions 5 and 6 (BOTH_RIGHT)
2. Apply the rule from state-prediction-q04-h11: when both B cards are in the right half (positions 4–6), pressing K3 shifts them to the left half (positions 3 and 4), maintaining their order
3. Adjust the queue by moving B86 to position 3 and B57 to position 4, pushing previous cards in positions 3 and 4 to the right

## Retrieved Lessons
- **key-color-positional-rearrangement-schema**: Provides general framework for color-based key presses
- **state-prediction-q04-h11**: Confirms that K3 with B in BOTH_RIGHT shifts B cards to positions 3 and 4
- **state-prediction-q04-h05**: Notes that K3 rules for BOTH_LEFT/BOTH_RIGHT are unconfirmed but provides split case behavior

## Execution Checklist
1. **Verify current queue**: [G60, R40, R1, G16, B86, B57]
2. **Locate blue cards**: B86 (position 5), B57 (position 6)
3. **Confirm position case**: BOTH_RIGHT (positions 4–6)
4. **Apply K3 rule**: Shift B cards to positions 3 and 4, maintaining order
5. **Predict new queue**: [G60, R40, B86, B57, R1, G16]

## Cautions
- The exact rearrangement rule for K3/B in BOTH_RIGHT is derived from a single trajectory (H11) and may not be universally applicable
- No explicit rules exist for K3/B in BOTH_LEFT or SPLIT cases, so this skill is limited to the given scenario
- Environment-specific variations in card movement could affect results if unobserved patterns exist

Current observations and environment feedback always override this skill.