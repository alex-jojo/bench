# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the full track map after one button press by toggling the track between the inspection pair stations (AB for K1, CD for K2, BE for K3) based on their pre-press relationship.

## Possible Strategies
1. Identify the inspection pair from the button action (K2 → CD)
2. Check if the inspection pair has a direct track (CD is present in current tracks)
3. Toggle the track's presence (remove CD if direct)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- The core toggle logic from `track-toggle-inspection-pair` dictates that direct connections are removed, disconnected ones are added, and indirect connections also get added (as per state-prediction-r04-h07).
- Trajectory-specific exceptions exist (e.g., K2 removing AB in H06), but the problem states that within this instance, the same button and relationship always select the same edit.
- Current track state analysis from state-prediction-r04-h09 confirms CD is present in the initial observation.

## Execution Checklist
1. Confirm inspection pair for K2 is CD
2. Verify CD is present in the initial track list [AB, AC, AD, AE, BD, CD, CE]
3. Apply toggle: remove CD (direct connection)
4. Maintain all other tracks (AB, AC, AD, AE, BD, CE)

## Cautions
- Same button may have different effects based on initial relationship state (must verify pre-press connection status)
- Trajectory-specific exceptions may exist but are not applicable here per problem constraints
- Do not modify tracks outside the inspection pair unless explicitly required by the problem

Current observations and environment feedback always override this skill.