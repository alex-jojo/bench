# Predict Track Relationship After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the connectivity classification (direct/indirect/disconnected) between station pairs after applying a track toggle to the inspection pair assigned to the pressed button.

## Possible Strategies
1. Identify the track assigned to the pressed button using `inspection_pairs` (K2 → CD)
2. Toggle the presence/absence of the CD track (current state: present → will be removed)
3. Analyze remaining tracks to determine connectivity between C and D:
   - Check for direct track (CD) 
   - Evaluate indirect paths through other stations (A, B, E)
   - Confirm no disconnected state

## Retrieved Lessons
- **state-prediction-r03-h02**: Confirms K2 toggles CD track
- **state-prediction-r03-h15**: Classifies based on direct/indirect paths
- **state-prediction-r03-h14**: Emphasizes no unintended track modifications

## Execution Checklist
- **Input Validation**: Confirm current tracks include CD (yes)
- **Track Toggle**: Remove CD track (was present)
- **Connectivity Check**:
  - Direct: CD track is absent ❌
  - Indirect: 
    - C-A-D (AC + AD) ✅
    - C-E-B-D (CE + BE + BD) ✅
  - Disconnected: No ❌
- **Final Classification**: Indirect

## Cautions
- Assumes no other track modifications beyond CD
- Verifies multiple indirect paths exist
- No need for additional actions - classification is deterministic