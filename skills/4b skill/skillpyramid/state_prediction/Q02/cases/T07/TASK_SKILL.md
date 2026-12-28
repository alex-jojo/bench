# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.

## Possible Strategies
1. **Identify Key and Color**: Determine the key (K1/B, K2/G, K3/R) and its assigned color.
2. **Assess Card Positions**: Check the current positions of the two cards of the key's color.
3. **Apply Rearrangement Rule**: 
   - **BOTH_LEFT**: Swap or move the cards to the left half (positions 1–3).
   - **BOTH_RIGHT**: Swap or move the cards to the right half (positions 4–6).
   - **SPLIT**: Swap the two cards to ensure both are in the left half (positions 1–3).
4. **Execute Action**: Perform the specified rearrangement on the queue.
5. **Verify Outcome**: Confirm the action aligns with the key's color and positional state rules.

## Retrieved Lessons
- **Key-Press Rearrangement**: When the key is K1 (B) and the case is SPLIT, swap the two B cards to ensure both are in the left half (positions 1–3).
- **Color-Swapping Logic**: K1 (B) swaps B cards with G cards when split, but in this case, the split is between B cards themselves.
- **Split Case Rules**: For K1 (B) in SPLIT, swap the two B cards to move them both to the left half.

## Execution Checklist
1. **Identify Key and Color**: K1 is assigned to color B.
2. **Locate B Cards**: 
   - B3 is in position 3 (left half).
   - B59 is in position 6 (right half).
3. **Apply Split Rule**: Swap the two B cards to move them both to the left half.
   - B3 (position 3) and B59 (position 6) swap positions.
4. **Generate Next State**:
   - New queue: R39, G22, B59, G45, R42, B3.

## Cautions
- Assumes consistent rule application across key presses; may need adjustment if environment feedback contradicts expected behavior.
- The rule for K1 (B) in SPLIT is based on observed examples, but untested cases (e.g., both B cards in right half) may require further validation.
- The same key and branch use consistent rearrangement rules across all instances.