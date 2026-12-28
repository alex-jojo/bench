# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules. Specifically, predicts the queue after pressing K1 (B) with case BOTH_RIGHT.

## Possible Strategies
1. Identify K1's color (B) and target positional case (BOTH_RIGHT).
2. Locate B cards in the current queue (positions 4 and 5).
3. Apply the rule for K1 (B) in BOTH_RIGHT: swap B cards with G cards in the left half (positions 1 and 3).

## Retrieved Lessons
- **Key-Press-Rearrangement-Color-Position**: Rules for color-swapping based on key and positional case.
- **State-Prediction-Q02-H11**: When both B cards are in the right half, swap with G cards in the left half.
- **State-Prediction-Q02-H12**: K1 (B) in BOTH_RIGHT swaps B cards with G cards in the left half.

## Execution Checklist
1. **Identify Key and Color**: K1 (B) is the active key, targeting color B.
2. **Locate B Cards**: Current queue has B cards at positions 4 (B88) and 5 (B15).
3. **Determine Positional Case**: Both B cards are in the right half (positions 4–6), so case is BOTH_RIGHT.
4. **Apply Rearrangement Rule**: Swap B cards with G cards in the left half (positions 1 and 3).
   - G66 (position 1) ↔ B88 (position 4)
   - G52 (position 6) ↔ B15 (position 5)
5. **Verify Outcome**: Confirm B cards are now in positions 4 and 5, and G cards are in positions 1 and 6.

## Cautions
- Ensure color pairs are correctly identified; positional case determines which cards are swapped.
- Rule consistency across key cases (e.g., K1 in BOTH_RIGHT swaps with G in left half).
- Current observations override any assumptions about rule behavior.

Current observations and environment feedback always override this skill.