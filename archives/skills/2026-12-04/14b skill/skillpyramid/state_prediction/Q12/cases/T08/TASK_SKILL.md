# Color-Configuration Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the key's assigned color cards.

## Possible Strategies
1. Identify target color cards based on the inspection color map
2. Classify their position case (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. Apply the configuration-specific rearrangement rule for the key-color pair
4. Document any unresolved cases where rules are untested

## Retrieved Lessons
- From "color-configuration-based-queue-rearrangement-framework": When pressing K3 (assigned to R), identify both R cards and classify their position case. Apply the rule specific to K3 and the detected case.
- From "state-prediction-q12-h01": For K3 with SPLIT R cards, the R card in the right half (positions 4-6) moves to position 4, swapping with the card in position 4.

## Execution Checklist
1. **Identify R cards**: Locate both R cards in the queue (R50 at position 3, R45 at position 5)
2. **Classify position case**: Confirm SPLIT configuration (R50 in left half, R45 in right half)
3. **Apply K3-SPLIT rule**: 
   - Move R45 (position 5) to position 4
   - Swap with the card in position 4 (B5)
4. **Predict new queue**: 
   - Position 4: R45
   - Position 5: B5
   - All other positions remain unchanged

## Cautions
- Rearrangement rules may vary between instances; position case determination must be precise
- This prediction assumes the K3-SPLIT rule from state-prediction-q12-h01 applies to this configuration
- If the rule differs from observed behavior, the prediction may be incorrect

Current observations and environment feedback always override this skill.