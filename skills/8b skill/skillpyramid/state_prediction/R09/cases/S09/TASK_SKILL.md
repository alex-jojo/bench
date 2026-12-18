# Track Map Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button by analyzing inspection pairs, current tracks, and button edit rules.

## Possible Strategies
1. Identify the inspection pair (BE for K3)
2. Classify pre-press connectivity (direct/indirect/disconnected)
3. Apply the button's track edit rule (add/remove BE)
4. Predict the resulting track map state

## Retrieved Lessons
- **K3 (BE) Rule**: Toggles the BE track. If absent, adds it; if present, removes it.
- **Connectivity Analysis**: Check direct tracks first, then indirect paths through other stations.
- **Track Preservation**: All tracks except the target track remain unchanged.

## Execution Checklist
1. **Verify Inspection Pair**: Confirm K3 corresponds to BE.
2. **Check Current Tracks**: Before press, tracks are AB, AD, BC, BD, CE, DE.
3. **Classify Pre-Press Relationship**:
   - **Direct**: BE track exists? ❌ Absent
   - **Indirect**: Are B and E connected via other tracks? ✔️ B-D-E and B-C-E paths exist
   - **Disconnected**: No route exists? ❌ Indirect route exists
4. **Apply Button Rule**: Since BE is absent, pressing K3 **adds** BE.
5. **Predict Resulting Tracks**: All existing tracks remain, with BE added.

## Cautions
- Assumes the same button/relationship always applies the same edit.
- No other tracks are modified except the target track (BE).
- Verify the initial track list matches the observation exactly.

Current observations and environment feedback always override this skill.