# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press, considering inspection pair relationships and current connectivity.

## Possible Strategies
1. Classify initial relationship of inspection pair (direct/indirect/disconnected)
2. Apply button-specific toggle logic based on retrieved patterns
3. Compute resulting track configuration while maintaining all other tracks

## Retrieved Lessons
- From state-prediction-r07-h19: K3 (BE) toggles BE track when direct (removes it)
- From state-prediction-r07-h08: K3 removes tracks connected to B when BE is direct
- From state-prediction-r07-h09: K3 can remove BE or add DE depending on initial state

## Execution Checklist
1. Verify initial connectivity of BE pair:
   - Direct (BE present) → Remove BE track
   - Indirect (connected via other stations) → Remove track connected to B
   - Disconnected → Add DE track

2. Apply change to track map:
   - Current tracks: AB, AD, AE, BC, BD, BE, CD
   - Since BE is directly connected, remove BE

3. Confirm resulting tracks:
   - AB, AD, AE, BC, BD, CD (BE removed)

## Cautions
- Same button may have different effects based on pre-press relationship state
- Must verify initial connectivity classification before applying toggle logic
- Some button behaviors (like adding unrelated tracks) remain untested in certain states

Current observations and environment feedback always override this skill.