# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD inspection pair) given the initial track configuration.

## Possible Strategies
1. Determine the pre-press relationship between C and D (direct/indirect/disconnected)
2. Apply the rule-based edit for K2 based on this relationship
3. Calculate the resulting track configuration

## Retrieved Lessons
- From state-prediction-r08-h13: When K2 (CD) is pressed and the relationship is indirect, remove BC
- From state-prediction-r08-h12: For indirect CD relationships, remove a track in the indirect path (BC in this case)
- From state-prediction-r08-h15: K2's action depends on CD's relationship state before the press

## Execution Checklist
1. **Analyze CD relationship**:
   - Check for direct track CD (not present)
   - Check for indirect path (C-B-D exists through BC and BD)
   - Classify as *indirect* relationship

2. **Apply K2 edit rule for indirect CD**:
   - Remove track BC (as per h13 and h12 rules)

3. **Calculate final tracks**:
   - Original tracks: AC, AE, BC, BD, BE, CE, DE
   - After removing BC: AC, AE, BD, BE, CE, DE

## Cautions
- Ensure accurate relationship classification (indirect vs disconnected)
- Assume consistent rule application for K2 based on relationship state
- Verify that BC is the correct track to remove for this specific configuration

Current observations and environment feedback always override this skill.