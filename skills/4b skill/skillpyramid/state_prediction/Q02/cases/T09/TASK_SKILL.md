# Key Press Rearrangement Based on Color and Card Position 

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.

## Possible Strategies
When pressing K3 (color R) with positional case BOTH_LEFT, swap the two R cards with the two B cards. The B cards are in positions 1 and 4, while the R cards are in positions 2 and 3. After swapping, the B cards move to positions 2 and 3, and the R cards move to positions 1 and 4.

## Retrieved Lessons
- **key-press-rearrangement-color-position**: Applies rules for swapping cards based on color and positional grouping.
- **state-prediction-q02-h12**: Specifies that K3 (R) swaps R cards with B cards when in BOTH_LEFT.
- **state-prediction-q02-h11**: Confirms that K3 (R) swaps R cards with B cards in the left half.

## Execution Checklist
1. **Identify Key and Color**: K3 corresponds to color R.
2. **Assess Card Positions**: R cards are in positions 2 and 3 (BOTH_LEFT).
3. **Apply Rearrangement Rule**: Swap R cards (positions 2 and 3) with B cards (positions 1 and 4).
4. **Execute Action**: Rearrange the queue by swapping positions 1↔2 and 3↔4.
5. **Verify Outcome**: Confirm R cards are in positions 1 and 4, and B cards are in positions 2 and 3.

## Cautions
- Ensure the correct color (R) and positional case (BOTH_LEFT) are identified.
- Unresolved cases (e.g., BOTH_RIGHT for K3) require further testing.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.