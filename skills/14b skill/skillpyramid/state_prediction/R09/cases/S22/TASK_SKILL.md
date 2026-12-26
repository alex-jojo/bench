# Track Modification Prediction for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 once, based on the pre-press relationship of its inspection pair (BE).

## Possible Strategies
1. Classify the pre-press relationship of BE (direct/indirect/disconnected)
2. Apply rule-based edit based on the relationship state:
   - Direct → Remove a track connected to B or E (as observed in H14-step7)
   - Indirect/Disconnected → Add a track connecting B and E indirectly (as observed in H14-step5)

## Retrieved Lessons
- From **state-prediction-r09-h14**: When K3 is pressed and BE is direct, remove a track connected to B or E (e.g., BC in H14-step7).
- From **state-prediction-r09-h10**: K3 removes a track connected to the inspection pair's stations when the pair is direct.
- From **button-action-based-on-inspection-pair-relationship**: Direct relationships trigger removal of connected tracks, while indirect/disconnected relationships trigger additions to improve connectivity.

## Execution Checklist
1. **Classify BE relationship**:
   - BE is present in current tracks → **direct**
2. **Identify edit rule for K3 (direct relationship)**:
   - Remove a track connected to B or E (BC, BD, BE, AE, CE, DE)
3. **Apply edit**:
   - Remove BC (as observed in H14-step7 when BE was direct)
4. **Output final track configuration**:
   - AB, AE, BD, BE, CE, DE (BC removed)

## Cautions
- Rule consistency depends on the same button-relationship mapping across states (as per task instruction).
- If no explicit rule table is provided, rely on observed patterns from trajectories (e.g., H14-step7).
- Avoid assuming specific target tracks unless explicitly confirmed by the rule table or trajectory evidence.

Current observations and environment feedback always override this skill.