# Track Map Prediction After K2 Press

This skill provides a structured approach to predict the track configuration after pressing K2, analyzing the pre-press relationship of inspection pair CD and applying the button's toggle effect.

## Purpose
Determine the track configuration after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the button's toggle effect on the CD track.

## Possible Strategies
1. Check current track presence for CD pair
2. Classify relationship as direct/indirect/disconnected using connectivity checks
3. Apply K2 button's toggle effect on target track (CD)
4. Predict resulting track configuration

## Retrieved Lessons
- **state-prediction-r06-h04**: Standardized connectivity checks for inspection pairs
- **button-press-relationship-check**: Relationship classification framework
- **state-prediction-r06-h20**: Track toggle mechanism via inspection pairs

## Execution Checklist
1. **Verify Track Presence**: Confirm CD is not in current tracks [AB, AC, BC, BD, CE, DE]
2. **Classify Relationship**: 
   - Check connectivity paths: 
     - C connected to A (AC) and B (BC)
     - D connected to B (BD) and E (DE)
     - Indirect path: C → B → D
   - Classification: **indirect** (no direct track CD, but connected via B)
3. **Apply Button Press**:
   - K2 toggles CD track (absent → add)
   - Maintain all other tracks: AB, AC, BC, BD, CE, DE
4. **Predict Resulting Tracks**: Add CD to current tracks

## Cautions
- Ensure correct identification of CD track as the target of K2
- Account for existing connectivity paths (indirect route via B)
- Verify button's target track from inspection_pairs mapping
- No other tracks are modified besides the targeted CD track

Current observations and environment feedback always override this skill.