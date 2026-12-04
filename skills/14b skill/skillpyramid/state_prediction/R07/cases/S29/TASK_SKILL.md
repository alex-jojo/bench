# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map after pressing K1 (AB pair) given initial tracks AC, AD, BC, BD, DE.

## Possible Strategies
1. Determine AB's pre-press relationship (direct/indirect/disconnected).
2. Apply K1's effect based on relationship type and historical patterns.
3. Update track list with resulting change.

## Retrieved Lessons
- **state-prediction-r07-h19**: Confirms K1 can add CE when AB is direct, but this case involves indirect AB.
- **state-prediction-r07-h15**: Shows K1 can add AC when AB is disconnected, but our case is indirect.
- **state-prediction-r07-h08**: Indicates K1 removes BD when AB is indirectly connected (via D).
- **state-prediction-r07-h01**: Suggests K1 may remove bridge tracks (like BD) when AB is indirectly connected.

## Execution Checklist
1. **Classify AB's pre-press relationship**:
   - A connected to C/D; B connected to C/D → **indirect** (via C or D).
2. **Determine K1's effect**:
   - Historical evidence shows K1 removes BD when AB is indirectly connected.
3. **Update track list**:
   - Remove BD from initial tracks [AC, AD, BC, BD, DE] → [AC, AD, BC, DE].

## Cautions
- Button effects depend on pre-press relationship state; cannot assume add/remove without checking connection type.
- Multiple skills suggest K1 behavior varies with AB's status (direct/indirect).
- If BD is not present in the initial state, this rule may not apply (but BD is present here).

Current observations and environment feedback always override this skill.