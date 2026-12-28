# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules. Specifically, predicts the queue state after pressing K1 with color B and case BOTH_LEFT.

## Possible Strategies
1. Identify the target color (B for K1) and locate both cards in the current queue.
2. Confirm the positional case (BOTH_LEFT) for the target color's cards.
3. Swap the target color's cards with the other key's color (G for K2) based on the rule for BOTH_LEFT.
4. Generate the new queue state after the swap.

## Retrieved Lessons
- **key-press-rearrangement-color-position**: Color-swapping logic based on key and positional case.
- **state-prediction-q02-h01**: K1 swaps B cards with G cards when both B cards are in the left half.
- **state-prediction-q02-h12**: K1's BOTH_LEFT case involves swapping B cards with G cards.

## Execution Checklist
- **Identify Target Color**: K1 is assigned to color B.
- **Locate B Cards**: Current queue has B48 (position 1) and B31 (position 2), both in the left half (BOTH_LEFT).
- **Apply Rearrangement Rule**: Swap B cards with G cards (positions 4 and 6).
- **Generate New Queue**: Replace B48 and B31 with G63 and G1, and replace G63 and G1 with B48 and B31.

## Cautions
- Ensure the positional case (BOTH_LEFT) is correctly applied to the target color's cards.
- Verify that the color-swapping rule is consistent with the key's assigned color.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.