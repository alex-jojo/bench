# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state and AB relationship classification after pressing K1, using track presence and connectivity analysis.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Use track-presence-and-connectivity-checker to determine AB's state (direct/indirect/disconnected) with current tracks [AC, AD, AE, BC, BD, CD, DE].
2. **Apply K1 Toggle**: Since K1 targets AB, toggle its presence (add AB as it's absent).
3. **Predict Post-Press State**: Update track configuration and reclassify AB's relationship.

## Retrieved Lessons
- **K1 (AB) Pre-Press**: AB is absent but connected via C/D (indirect). 
- **K1 Toggle Rule**: Adds AB track when absent.
- **Post-Press Effect**: AB becomes direct, maintaining other tracks [AC, AD, AE, BC, BD, CD, DE].

## Execution Checklist
- **Confirm Initial Tracks**: AC, AD, AE, BC, BD, CD, DE (no AB).
- **Check Indirect Path**: A ↔ C/D ↔ B confirms indirect connection.
- **Apply K1 Edit**: Add AB track (no other track modifications).
- **Verify Post-Press**: AB is now direct, other tracks remain unchanged.

## Cautions
- Assumes K1 strictly toggles AB; no unintended track modifications.
- Requires accurate initial track configuration input.
- No BFS/DFS logic used—relies solely on explicit track data.

Current observations and environment feedback always override this skill.