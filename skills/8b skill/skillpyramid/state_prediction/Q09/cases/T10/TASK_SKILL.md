# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 when the color R has a split position case (one card in left half, one in right half).

## Possible Strategies
1. Verify current R card positions (R96 at 1, R66 at 4) confirm SPLIT case
2. Apply K1's specific movement rule for split R cards (move left card to right half)
3. Calculate new positions based on rearrangement pattern

## Retrieved Lessons
- **card-position-state-and-movement**: K1 in SPLIT case moves left card to right half
- **state-prediction-q09-h09**: K1 split case moves left card to right half
- **state-prediction-q09-h17**: Delegates to shared skill for position-state movement

## Execution Checklist
1. **Verify R positions**: Confirm R96 (pos 1) and R66 (pos 4) form SPLIT case
2. **Apply K1 rule**: Move left R card (R96) to right half
3. **Update queue**: 
   - Remove R96 from position 1
   - Insert R96 into right half (positions 4-6)
   - Maintain other cards' positions

## Cautions
- Assumes consistent rearrangement rules for K1/R split case
- Requires accurate initial position detection
- Movement rule for K1 in SPLIT case is to move left card to right half

Current observations and environment feedback always override this skill.