# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map state after pressing K2 by analyzing the pre-press relationship between stations C and D.

## Possible Strategies
1. Check current track presence for inspection pair CD
2. Classify relationship (direct/indirect/disconnected)
3. Apply K2's toggle operation based on classification
4. Predict resulting track map after toggle

## Retrieved Lessons
- **track-toggle-via-inspection-pairs**: Toggle logic based on relationship classification
- **state-prediction-r10-h08**: Button effects with track presence checks
- **track-toggle-r10-h04**: Pre-press relationship determination

## Execution Checklist
1. **Check Initial Tracks**: Current tracks are AC, AE, BC, BD, BE, CE, DE
2. **Evaluate CD Relationship**:
   - Direct: Track CD exists (no)
   - Indirect: Path exists via B (C-B-D) → **indirect**
   - Disconnected: No path (no)
3. **Apply K2 Rule**:
   - For K2 (CD): 
     - If **direct** → remove CD
     - If **disconnected** → add CD
     - Indirect relationships are not explicitly addressed in rules
4. **Predict Result**:
   - Since CD is **indirect** (path exists), but no direct track, assume **disconnected** classification
   - Apply **add CD** operation
5. **Final Track Map**:
   - Add CD to initial tracks
   - Resulting tracks: AC, AE, BC, BD, BE, CE, DE, **CD**

## Cautions
- Assumes indirect relationships are treated as disconnected for toggle logic
- Requires accurate initial track state analysis
- No explicit rules for indirect relationships in retrieved skills

Current observations and environment feedback always override this skill.