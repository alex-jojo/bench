# Track Relationship Classification Before K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine if stations C and D are directly connected, indirectly connected, or disconnected before pressing K2, using the current track configuration and inspection_pair mapping.

## Possible Strategies
1. Verify if CD track exists in current tracks (direct connection)
2. Check for indirect connectivity through shared stations (B in this case)
3. Apply classification rules based on track presence and connectivity paths

## Retrieved Lessons
- **state-prediction-r01-h03**: Confirms CD is indirectly connected via B when track is absent
- **state-prediction-r01-h16**: Establishes classification rules for indirect/disconnected states when inspected track is absent
- **state-prediction-r01-h04**: Validates button press effects on track states and connectivity

## Execution Checklist
- **Current Tracks**: AB, AC, BC, BD, CE, DE (CD not present)
- **Inspection Pair**: K2 maps to CD track
- **Connectivity Check**: 
  - C connected to B (BC track)
  - B connected to D (BD track)
  - Indirect path exists through B
- **Classification**: Indirect (no direct track, but connected via B)

## Cautions
- Ensure analysis strictly uses pre-press track state
- Verify indirect paths through shared stations
- Do not consider button press effects during classification

Current observations and environment feedback always override this skill.