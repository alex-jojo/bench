# Queue Prediction for K2 Press with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue state after pressing K2 when the two blue cards are in SPLIT positions (one in left half, one in right half).

## Possible Strategies
1. Identify the two blue cards in the queue
2. Confirm they are in SPLIT positions (one in 1-3, one in 4-6)
3. Apply K2's SPLIT rule (swap the two blue cards)
4. Verify the transformation maintains two cards of each color

## Retrieved Lessons
- From state-prediction-q01-h12: When K2 is pressed and blue cards are SPLIT, swap their positions (e.g., positions 2 and 6 → swapped to 6 and 2)
- From state-prediction-q01-h16: K2 SPLIT case involves swapping blue cards (positions 2 and 5 → swapped to 5 and 2)
- From branch-aware-color-card-manipulation: Branch classification and key-specific rules must be strictly followed

## Execution Checklist
1. Locate both blue cards in the queue:
   - Current queue: [G70, G27, B48, R23, R80, B45]
   - Blue cards found at positions 3 (B48) and 6 (B45)
2. Confirm SPLIT case:
   - Position 3 (left half) and position 6 (right half) → valid SPLIT
3. Apply K2 SPLIT rule:
   - Swap B48 (position 3) with B45 (position 6)
4. Update queue:
   - New queue: [G70, G27, B45, R23, R80, B48]

## Cautions
- Only applies when blue cards are in SPLIT positions
- Assumes standard swap operation for K2 SPLIT case (based on H12/H16 evidence)
- Unconfirmed rules for K2 when blue cards are BOTH_LEFT or BOTH_RIGHT
- Always verify color counts remain balanced (2 of each color)

Current observations and environment feedback always override this skill.