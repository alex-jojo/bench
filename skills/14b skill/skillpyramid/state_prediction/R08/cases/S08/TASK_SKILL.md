# Track State Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD inspection pair) based on the pre-press relationship between C and D.

## Possible Strategies
1. Analyze initial tracks for CD connectivity
2. Classify CD relationship as direct/indirect/disconnected
3. Apply K2's rule for that relationship
4. Generate new track configuration

## Retrieved Lessons
- From state-prediction-r08-h13: When CD is indirectly connected (via other stations), pressing K2 removes BC
- From state-prediction-r08-h12: K2 removes tracks in the indirect path between C and D
- From state-prediction-r08-h08: K2 adds DE when CD is disconnected, but this case involves indirect connectivity

## Execution Checklist
1. Check for direct CD track in initial state (none present)
2. Verify indirect connectivity: C-B-D path exists through BC and BD
3. Apply rule: When CD is indirectly connected, remove BC
4. Final tracks: AB, AC, BD, CE, DE

## Cautions
- Requires explicit rule table for action-relationship mappings (not provided in context)
- Assumes consistent rule application across states
- No evidence for K2 behavior when CD is directly connected

Current observations and environment feedback always override this skill.