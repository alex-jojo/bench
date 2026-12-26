# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after one press of K1, considering the pre-press relationship between A and B.

## Possible Strategies
1. **Determine the pre-press relationship** between A and B:
   - Direct: Track AB exists.
   - Indirect: A and B are connected via other stations (e.g., A-C-B).
   - Disconnected: No route exists between A and B.
2. **Apply K1's edit rule** based on the relationship:
   - **Disconnected**: Add AB.
   - **Direct**: Remove AB.
   - **Indirect**: Remove a track connected to A or B (e.g., AC, AD, AE, BC, BD).

## Retrieved Lessons
- From **state-prediction-r05-h19**: When AB is disconnected, K1 adds AB. When AB is direct, K1 removes AB. Indirect cases show inconsistent edits (e.g., removing AC instead of AB).
- From **state-prediction-r05-h20**: K1 adds AB when disconnected (e.g., Step 4). Indirect cases (e.g., Step 4) show removal of AC.
- From **state-prediction-r05-h18**: When AB is indirectly connected (via C), K1 removes AC (Step 2).

## Execution Checklist
1. **Analyze the current tracks** to determine A-B connectivity:
   - Current tracks: AC, AD, AE, BC, BD, CD, DE.
   - A is connected to C, D, E.
   - B is connected to C, D.
   - A and B are connected via C (A-C-B) or D (A-D-B). **Relationship is indirect**.
2. **Apply K1's edit rule** for indirect relationships:
   - Based on historical examples (e.g., H18, H19), K1 removes a track connected to A or B. The most consistent target is **AC** (as seen in H18 Step 2).
3. **Compute the resulting tracks**:
   - Remove AC from the current tracks.

## Cautions
- **Indirect relationships** may trigger inconsistent edits (e.g., removing AC, AD, or BC). Use historical patterns to infer the most likely target.
- **No rule guarantees** the exact track removed for indirect relationships. This skill relies on observed patterns from similar trajectories.
- **Always verify** against the provided rule table if available, as this skill assumes consistent behavior based on limited data.

Current observations and environment feedback always override this skill.