# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) when both G cards are in the right half (positions 4–6), following the defined rearrangement rules.

## Possible Strategies
1. Confirm the inspection color for K3 is Green (G).
2. Verify the current queue positions for both G cards to ensure they are in the right half (positions 4–6).
3. Apply the specific rule for K3's BOTH_RIGHT case: move the two G cards to positions 4 and 5, shifting the card originally in position 4 to position 6.
4. Validate the resulting queue configuration matches the expected rearrangement.

## Retrieved Lessons
- **K3 BOTH_RIGHT Rule**: When both G cards are in positions 4–6, pressing K3 moves them to positions 4 and 5, pushing the card originally in position 4 to position 6 (as observed in state-prediction-q07-h10).
- **Card Halves Rearrangement**: For split cases, use the shared operation, but this case is BOTH_RIGHT, so direct application of the rule is required.

## Execution Checklist
- **Step 1**: Confirm K3's inspection color is Green (G).  
- **Step 2**: Check current queue positions for G cards: positions 5 (G4) and 6 (G24) → BOTH_RIGHT.  
- **Step 3**: Apply K3's BOTH_RIGHT rule:  
  - Move G4 (position 5) to position 4.  
  - Move G24 (position 6) to position 5.  
  - Shift the card originally in position 4 (R5) to position 6.  
- **Step 4**: Validate new queue: [B94, B63, R23, G4, G24, R5].  

## Cautions
- Ensure no other rules (e.g., split cases) interfere with this direct BOTH_RIGHT transformation.  
- Verify the movement logic strictly follows the observed rule for K3's BOTH_RIGHT case.  
- No need to invoke the shared `card-halves-rearrangement` skill for this case.  

Current observations and environment feedback always override this skill.