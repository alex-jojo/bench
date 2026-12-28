# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.

## Possible Strategies
1. **Identify Key and Color**: Determine the key (K2/G) and its assigned color (G).
2. **Assess Card Positions**: Check the current positions of the two cards of the key's color (G13 at 2, G59 at 3).
3. **Apply Rearrangement Rule**: 
   - **BOTH_LEFT**: Swap the two G cards with the two R cards (inspection color of K3).
4. **Execute Action**: Perform the specified rearrangement on the queue.
5. **Verify Outcome**: Confirm the action aligns with the key's color and positional state rules.

## Retrieved Lessons
- **Key-Press Rearrangement Rules**: For K2 (G) in BOTH_LEFT, swap the two G cards with the two R cards.
- **State Prediction Q02-H12**: K2 (G) swaps with R cards when in SPLIT or BOTH_LEFT cases.
- **State Prediction Q02-H11**: K2 (G) swaps with R cards when both are in the right half (BOTH_RIGHT), but this case is untested.

## Execution Checklist
- **Current Queue**: B22 (1), G13 (2), G59 (3), R48 (4), B71 (5), R1 (6).
- **Key**: K2 (G).
- **Case**: BOTH_LEFT.
- **Action**: Swap G cards (positions 2 and 3) with R cards (positions 4 and 6).
- **Rearranged Queue**: B22 (1), R48 (2), R1 (3), G13 (4), B71 (5), G59 (6).

## Cautions
- Ensure the color and positional grouping match the key's inspection color and case.
- Verify that swaps are applied correctly without altering the queue's card IDs.
- Unresolved cases (e.g., BOTH_RIGHT for K2) require further testing.