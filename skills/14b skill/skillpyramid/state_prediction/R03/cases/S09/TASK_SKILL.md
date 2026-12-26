# Track Modification Prediction for Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press (K3) by analyzing the pre-press relationship of the inspection pair (BE) and applying rule-based edits.

## Possible Strategies
1. Classify the pre-press relationship between BE stations (direct, indirect, disconnected)
2. Apply button-specific rules for K3 based on relationship type:
   - Direct: Remove BE track
   - Indirect: Remove a track connected to B or E from the existing indirect path
   - Disconnected: Add a track connecting B or E to another station

## Retrieved Lessons
- From state-prediction-r03-h02: When BE is indirect, K3 removes a track connected to B or E (e.g., BC in H02, BC in H04)
- From track-modification-abstract-r03: Indirect relationships trigger removal of tracks from the existing indirect path
- From state-prediction-r03-h12: K3 removes BE when direct, removes BC when indirect (in H12), and adds DE when disconnected

## Execution Checklist
1. **Classify BE relationship**:
   - Direct: BE track exists
   - Indirect: B-E connected via other stations (e.g., B-D-E)
   - Disconnected: No path between B and E

2. **Apply K3 rule**:
   - Current tracks: AB, AD, BC, BD, CE, DE
   - B-E connection: Indirect (B-D-E path exists)
   - Rule: Remove a track connected to B or E from the indirect path

3. **Modify tracks**:
   - Target track: BC (connected to B and part of indirect path)
   - New track configuration: AB, AD, BD, CE, DE

## Cautions
- Relationship classification requires full connectivity analysis (not just direct tracks)
- Track removal depends on current state; BC was removed in multiple indirect cases but may vary
- No explicit rule for which specific track to remove in indirect cases beyond examples

Current observations and environment feedback always override this skill.