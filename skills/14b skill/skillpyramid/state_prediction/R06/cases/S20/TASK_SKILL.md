# K2 Button Action for CD Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Modify the track map based on the pre-press relationship between C and D stations when pressing K2

## Possible Strategies
1. Determine if CD is direct, indirect, or disconnected
2. Apply rule-based edit based on relationship state:
   - Direct: Add BC (from H11)
   - Indirect: Remove AC (from H03/H13)
   - Disconnected: Add DE (from H03)

## Retrieved Lessons
- From state-prediction-r06-h13: When CD is indirectly connected (via A), remove AC
- From state-prediction-r06-h03: Same pattern observed in multiple trajectories
- From state-prediction-r06-h11: K2 adds BC when CD is direct

## Execution Checklist
1. Check current tracks for CD connection status:
   - Direct: CD track exists
   - Indirect: C and D connected through other stations (A, B, E)
   - Disconnected: No path between C and D
2. For this case:
   - CD is indirectly connected (via A, B, or E)
   - Apply rule: Remove AC track
3. Update track map by removing AC while keeping all other tracks unchanged

## Cautions
- Rule applies only when CD is indirectly connected
- If CD were directly connected, BC would be added instead
- If CD were disconnected, DE would be added instead
- Always verify connection status before applying rule

Current observations and environment feedback always override this skill.