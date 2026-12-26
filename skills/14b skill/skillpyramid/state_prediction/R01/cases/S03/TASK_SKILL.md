# Track Toggle Based on Relationship State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press by toggling tracks based on the pre-press relationship state of the inspection pair.

## Possible Strategies
1. Identify the inspection pair (AB for K1) and classify their pre-press relationship (direct, indirect, disconnected)
2. Apply button-specific rules for track modification based on the relationship state
3. For indirect relationships, modify auxiliary tracks based on historical patterns

## Retrieved Lessons
- From state-prediction-r01-h01: K1 removes AE when AB is indirectly connected (via existing paths like A-C-B or A-D-B)
- From state-prediction-r01-h07: K1's indirect relationship modification follows a pattern of removing a track connected to A or B that's part of an indirect path

## Execution Checklist
1. **Classify AB relationship**:
   - Direct: Track AB exists (not present in current tracks)
   - Indirect: Connected via A-C-B or A-D-B (confirmed by existing tracks AC, BC, AD, BD)
   - Disconnected: No route exists (not the case here)

2. **Apply K1 rule for indirect AB**:
   - Remove a track connected to A or B that's part of the indirect path (historical pattern shows AE removal)

3. **Update track list**:
   - Remove AE from current tracks [AC, AD, AE, BC, BD, CD, DE]
   - Final tracks: AC, AD, BC, BD, CD, DE

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Specific track to modify for indirect relationships follows historical patterns but may vary
- Rule table would provide exact target tracks for all button-relationship combinations

Current observations and environment feedback always override this skill.