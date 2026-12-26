# Track Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3, considering the pre-press relationship between stations B and E

## Possible Strategies
1. Determine the pre-press relationship between B and E (direct/indirect/disconnected)
2. Apply the rule for K3 based on this relationship
3. Modify the track map accordingly

## Retrieved Lessons
- From state-prediction-r08-h13: When BE is indirectly connected (no direct track but path exists), pressing K3 adds CD
- From state-prediction-r08-h15: Indirect BE connection triggers CD addition
- From state-prediction-r08-h02: Confirms K3 adds CD when BE is indirectly connected

## Execution Checklist
1. Check current tracks for BE connection status:
   - Direct: BE track exists? (No)
   - Indirect: Path exists through other stations? (B-D-E)
   - Disconnected: No path? (No)
   → Relationship is indirect

2. Apply rule for K3 with indirect relationship:
   - Operation: Add CD track

3. Update track map:
   - Before: AC, AD, AE, BD, CE, DE
   - After adding CD: AC, AD, AE, BD, CE, DE, CD

## Cautions
- Assumes consistent rule application across states
- Requires accurate relationship classification
- Does not account for potential rule exceptions
- No evidence for K3 behavior when BE is direct

Current observations and environment feedback always override this skill.