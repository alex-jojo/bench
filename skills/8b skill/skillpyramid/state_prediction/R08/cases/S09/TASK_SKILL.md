# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship (direct, indirect, disconnected) between stations in an inspection pair (BE) before pressing button K3, based on the current track map and toggle rules.

## Possible Strategies
1. **Check Direct Connection**: Verify if the track between BE exists in the current map.
2. **Evaluate Indirect Paths**: If no direct track, determine if stations are connected through other tracks.
3. **Confirm Disconnection**: If no direct or indirect paths exist, classify as disconnected.

## Retrieved Lessons
- **track-toggle-classification**: Analyze connectivity before track toggling by checking direct tracks and indirect paths via existing connections.

## Execution Checklist
- **Current Tracks**: AB, AD, BC, BD, CE, DE
- **Inspection Pair**: BE (assigned to K3)
- **Step 1**: Confirm BE track is absent from current tracks.
- **Step 2**: Check for indirect paths:
  - B is connected to D (BD)
  - D is connected to E (DE)
  - Thus, B-D-E forms an indirect path between B and E
- **Classification**: Indirect (no direct track, but connected via D)

## Cautions
- Assumes no concurrent track changes during analysis
- Classification is based solely on pre-press state
- Indirect paths depend on existing track configurations