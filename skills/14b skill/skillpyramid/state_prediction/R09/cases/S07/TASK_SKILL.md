# Track Modification Prediction for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3, based on the pre-press relationship classification of the inspection pair BE (direct/indirect/disconnected).

## Possible Strategies
1. Evaluate BE connectivity state using current tracks (AC, AD, AE, BD, CE, DE)
2. Apply rule-based modification based on relationship classification:
   - **Disconnected** → Add direct BE track
   - **Direct** → Remove a track connected to B or E
   - **Indirect** → Remove a track connected to B or E (based on observed patterns in retrieved skills)

## Retrieved Lessons
- **state-prediction-r09-h10**: Demonstrates K3 behavior for BE pair - direct → remove BC, disconnected → add BE, indirect → modify network (e.g., add AC for CD pair when indirect)
- **state-prediction-r09-h14**: Shows K3 modifies tracks connected to B/E based on relationship state (direct → remove BC, disconnected → add BE)
- **button-action-based-on-inspection-pair-relationship**: General rule - connected pairs (direct/indirect) trigger network modifications through indirect paths or unrelated tracks

## Execution Checklist
1. **Classify BE relationship**:
   - Direct: BE track exists
   - Indirect: B and E connected through other stations (B-D-E path exists)
   - Disconnected: No path between B and E

2. **Apply modification rule**:
   - **Indirect** (current state): Remove a track connected to B or E (based on pattern from retrieved skills)
   - Current tracks connected to B: BD
   - Current tracks connected to E: AE, DE, CE
   - Select BD for removal (as it's part of the indirect path B-D-E)

3. **Update track map**:
   - Remove BD from current tracks
   - Final tracks: AC, AD, AE, CE, DE

## Cautions
- Rule application depends on consistent relationship-state-to-edit mapping (not explicitly provided in task context)
- Some retrieved examples show variation in target track selection (e.g., K3 removing BC vs. AD)
- No rule table provided for exact action-relationship mappings

Current observations and environment feedback always override this skill.