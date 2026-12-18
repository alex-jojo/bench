# Button Press Relationship Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing the pre-press relationship between its inspection pair and applying the button's toggle effect.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Determine if the inspection pair (AB for K1) has a direct track, indirect connection, or is disconnected.
2. **Apply Button Rule**: Use the inspection pair's relationship to determine the button's effect (add/remove specific track).
3. **Update Track Map**: Modify the track map based on the button's effect and predict the resulting configuration.

## Retrieved Lessons
- **K1 (AB)**: When the relationship is indirect (no direct track exists), pressing K1 removes a track connected to **A** (e.g., AC in the initial state). This breaks the indirect connection while maintaining other connections.
- **Relationship Classification**: A direct track exists if AB is present. Indirect connection exists if stations are linked via other tracks (e.g., A-C-B). Disconnected means no path exists between the pair.

## Execution Checklist
1. **Verify Initial Tracks**: Confirm the current tracks are `AC`, `AD`, `AE`, `BC`, `BD`, `CD`, `DE`.
2. **Classify AB Relationship**: 
   - No direct track (AB absent).
   - Indirect connection via `A-C-B` (AC and BC exist).
3. **Apply K1 Rule**: Since the relationship is indirect, K1 removes a track connected to **A** (e.g., `AC`).
4. **Update Track Map**: Remove `AC`, resulting in tracks `AD`, `AE`, `BC`, `BD`, `CD`, `DE`.
5. **Post-Press Relationship**: A and B remain indirectly connected via `A-D-B`.

## Cautions
- Assumes K1 consistently removes a track connected to **A** when the relationship is indirect.
- If the button's effect deviates from expected behavior (e.g., removing a different track), re-evaluate the relationship classification.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.