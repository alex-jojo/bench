# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.

## Possible Strategies
1. **Identify Key and Color**: Determine the key (K2/G) and its assigned color (G).
2. **Assess Card Positions**: Check the current positions of the two cards of the key's color (G). In the given queue, G cards are at positions 4 (G8) and 5 (G96), which falls under the "BOTH_RIGHT" case.
3. **Apply Rearrangement Rule**: For K2 (G) in BOTH_RIGHT, swap the two G cards with the two R cards (positions 1 and 3).
4. **Execute Action**: Perform the specified rearrangement on the queue.
5. **Verify Outcome**: Confirm the action aligns with the key's color and positional state rules.

## Retrieved Lessons
- **Key-Press Rearrangement Rules**: For K2 (G) in BOTH_RIGHT, swap the two G cards with the two R cards.
- **Color-Swapping Logic**: When both cards of a color are in the right half, swap them with the two cards of the other color (R in this case).

## Execution Checklist
- **Current Queue**: R49, B49, R68, G8, G96, B84
- **Key**: K2 (G)
- **Case**: BOTH_RIGHT
- **Action**: Swap G cards (positions 4 and 5) with R cards (positions 1 and 3)
- **Resulting Queue**: G8, B49, G96, R49, R68, B84

## Cautions
- Always verify that the key's color cards are in the expected positional state before applying swaps.
- The same key and branch use consistent rearrangement rules across all instances.
- Unresolved cases (e.g., BOTH_RIGHT for K1 or K3) require further testing.
- Current observations and environment feedback always override this skill.