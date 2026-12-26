# Color-Branch Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue configuration after pressing K3 when the green cards are in a SPLIT position (one in left half, one in right half).

## Possible Strategies
1. Identify the two green cards in the queue
2. Classify their positions as SPLIT (one in positions 1-3, one in 4-6)
3. Apply the transformation rule for K3/SPLIT from observed instances
4. Execute the move operation while maintaining card order for non-target cards

## Retrieved Lessons
- From "state-prediction-q01-h07": When K3 is pressed and green cards are SPLIT, move the right-side green card to the end of the queue
- From "branch-aware-color-card-manipulation": Maintain consistent rule application for key-branch combinations
- From "state-prediction-q01-h12": Verify branch classification matches card positions before applying rules

## Execution Checklist
1. Confirm queue state: [R3, B10, G18, R17, G56, B46]
2. Identify green cards: G18 (position 3) and G56 (position 5)
3. Classify as SPLIT (position 3 in left half, position 5 in right half)
4. Apply K3/SPLIT rule: Move right-side green card (G56) to end of queue
5. Update queue: [R3, B10, G18, R17, B46, G56]

## Cautions
- No explicit rules for K3/SPLIT in all retrieved skills - relying on h07 evidence
- Ensure the right-side green card is correctly identified (position 5 in this case)
- Verify that the move operation only affects the target green card while preserving other card positions

Current observations and environment feedback always override this skill.