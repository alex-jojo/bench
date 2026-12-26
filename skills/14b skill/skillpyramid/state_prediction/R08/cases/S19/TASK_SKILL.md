# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (which inspects CD) based on the pre-press relationship between C and D.

## Possible Strategies
1. Analyze initial connectivity between C and D
2. Classify relationship as direct/indirect/disconnected
3. Apply K2's rule for that relationship state
4. Compute resulting track configuration

## Retrieved Lessons
- When CD is indirect (connected via other stations but no direct track), K2 removes BC (per H13, H12, H02)
- When CD is disconnected, K2 adds DE (per H13, H15)
- When CD is direct (track CD exists), K2 adds AC (per H13)

## Execution Checklist
1. Check initial tracks for CD connectivity:
   - Direct: CD exists?
   - Indirect: Any path between C and D through other stations?
   - Disconnected: No path between C and D?

2. For this case:
   - Initial tracks: AB, AC, AD, BC, BD, CE, DE
   - C connected to A, B, E
   - D connected to A, B, E
   - Path exists: C-A-D or C-B-D → indirect connection

3. Apply rule for K2 when CD is indirect:
   - Remove track BC from the map

4. Final tracks after removal:
   - AB, AC, AD, BD, CE, DE (BC removed)

## Cautions
- Relationship classification requires checking all possible paths
- Rule application depends on exact relationship type (direct/indirect/disconnected)
- Track modification applies only to the inspection pair's relationship state
- Rules may have exceptions (see H12 Step 6)

Current observations and environment feedback always override this skill.