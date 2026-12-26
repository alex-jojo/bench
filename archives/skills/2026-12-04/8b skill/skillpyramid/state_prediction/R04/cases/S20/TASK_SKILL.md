# Track Relationship Classification Before K2 Press

This skill determines the relationship between station pair CD before pressing K2 by analyzing current track connectivity. The classification is based on existing tracks and indirect paths.

## Purpose
Classify the station pair CD as direct, indirect, or disconnected before pressing K2 by analyzing current track connectivity.

## Possible Strategies
1. Check if CD track exists in current tracks (it does not)
2. Analyze indirect paths between C and D using existing tracks
3. Classify based on connectivity rules

## Retrieved Lessons
- Use track-relationship-classifier to determine connectivity states
- Indirect paths require alternative routes through other stations
- K2 toggles CD track (add if absent, remove if present)

## Execution Checklist
1. **Verify Track Presence**: Confirm CD is not in current tracks [AB, AC, AD, AE, BC, BD, CE, DE]
2. **Check Indirect Paths**: 
   - C connected to A (AC) and A connected to D (AD) → C-A-D path
   - C connected to B (BC) and B connected to D (BD) → C-B-D path
3. **Classify Relationship**: Since no direct track exists but indirect paths are present → **indirect**

## Cautions
- Ensure all potential indirect routes are considered
- Verify track presence/absence matches inspection_pairs
- Avoid assuming future state changes during classification

Current observations and environment feedback always override this skill.