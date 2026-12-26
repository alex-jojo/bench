# Predict Track Classification After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the connectivity classification (direct/indirect/disconnected) for station pairs after applying a track toggle to the inspection pair assigned to a button press.

## Possible Strategies
1. Identify the track assigned to the pressed button (K1 → AB)
2. Toggle the presence of the track (remove AB since it's currently present)
3. Analyze remaining tracks to determine connectivity:
   - Check for direct track (AB)
   - Evaluate indirect paths through other stations (e.g., A-C-B or A-D-B)
   - Confirm no disconnected state

## Retrieved Lessons
- **state-prediction-r03-h15**: Classifies connectivity based on track presence and alternative paths
- **state-prediction-r03-h02**: Confirms only the inspection pair track is modified
- **state-prediction-r03-h14**: Validates connectivity analysis using track toggle mechanism

## Execution Checklist
- **Track State**: Before toggle, AB is present. After K1 press, AB is removed.
- **Connectivity Check**: 
  - Direct: AB track exists? (No)
  - Indirect: Are there alternative paths? (Yes - A-C-B and A-D-B)
  - Disconnected: Are stations isolated? (No)
- **Track Integrity**: Ensure only AB is modified (AC, AD, AE, BC, BD, CD remain unchanged)

## Cautions
- The classification depends on the full map state, including indirect paths
- Verify no unintended track modifications outside inspection_pairs
- The same button press will always toggle the same track

Current observations and environment feedback always override this skill.