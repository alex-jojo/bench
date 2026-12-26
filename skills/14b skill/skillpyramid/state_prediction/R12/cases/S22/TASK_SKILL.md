# Predict Track Edit for K3 (BE) Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) based on pre-press relationship status and rule-based editing.

## Possible Strategies
1. Classify BE relationship state (direct/indirect/disconnected) using current track configuration
2. Apply relationship-specific edit rules for K3:
   - Direct: Remove BE track (based on h12, h20, and h11 rules)
   - Indirect: Remove track in indirect path (e.g., CE)
   - Disconnected: Add connecting track (e.g., BD)

## Retrieved Lessons
- From state-prediction-r12-h12: K3 removes BE when direct (evidence: step 4/5 indirect removal of BD)
- From state-prediction-r12-h20: Direct relationship → remove inspection pair's track (steps 4/6)
- From state-prediction-r12-h11: Direct BE → remove BE (step 6)

## Execution Checklist
1. **Classify BE relationship**:
   - Current tracks include BE → direct connection
2. **Determine K3 edit**:
   - Direct relationship → remove BE track
3. **Apply edit**:
   - Remove BE from track list
4. **Output final map**:
   - [AB, AE, BC, BD, CE, DE]

## Cautions
- Rule table not provided - assuming standard direct-removal pattern
- Environment may have relationship-specific exceptions not covered by general rules
- Conflicting evidence in some retrieved skills (e.g., h02's AD addition for direct BE) may indicate trajectory-specific variations

Current observations and environment feedback always override this skill.