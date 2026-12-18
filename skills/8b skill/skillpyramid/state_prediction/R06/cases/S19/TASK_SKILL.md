# Track Map Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing K2 by analyzing the pre-press relationship of inspection pair CD and applying the button's toggle effect.

## Possible Strategies
1. Check current CD connection type (direct/indirect/disconnected)
2. Determine K2's track toggle operation (add/remove CD)
3. Apply the toggle to current tracks
4. Classify new CD relationship

## Retrieved Lessons
- **state-prediction-r06-h04**: CD is indirectly connected via AC/AD tracks
- **state-prediction-r06-h10**: K2 toggles CD track (adds if absent, removes if present)
- **state-prediction-r06-h20**: Button press toggles inspection pair track

## Execution Checklist
1. **Pre-Press Relationship Check**: 
   - Current tracks: AB, AC, AD, BC, BD, CE, DE
   - CD track is absent
   - C connected to A (AC) and B (BC)
   - D connected to A (AD) and B (BD)
   - Indirect path exists through A or B → **Indirect** relationship

2. **Button Press Effect**:
   - K2 toggles CD track
   - CD is absent → press should **add** CD

3. **Post-Press Track Map**:
   - Added track: CD
   - Final tracks: AB, AC, AD, BC, BD, CE, DE, CD

4. **Post-Press Relationship**:
   - Direct track CD exists → **Direct** relationship

## Cautions
- Assumes K2 consistently toggles CD track
- Requires verified connectivity checks
- Trajectory data may show exceptions, but this skill follows the toggle rule

Current observations and environment feedback always override this skill.