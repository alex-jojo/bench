# Track Modification Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) by analyzing the pre-press relationship (direct/indirect/disconnected) of the button's inspection pair.

## Possible Strategies
1. **Classify the inspection pair's relationship** (direct/indirect/disconnected) based on current tracks.
2. **Apply rule-based edits**:
   - *Disconnected*: Add direct track between the pair.
   - *Connected* (direct or indirect): Modify network by adding/removing tracks on indirect paths or unrelated tracks.
3. **Use observed patterns** from historical trajectories to determine specific track modifications.

## Retrieved Lessons
- From **state-prediction-r09-h10**: When inspection pair is connected (direct or indirect), button presses often modify unrelated tracks or indirect paths (e.g., K3 removed BC when BE was direct, K2 added BD/AC when CD was disconnected/indirect).
- From **state-prediction-r09-h05**: K3 removes unrelated tracks (like AD) when BE is indirectly connected (e.g., via BC-CE).
- From **state-prediction-r09-h01**: K3 removes AD when BE is indirectly connected (via BC-CE).

## Execution Checklist
1. **Classify BE relationship**:
   - Direct: BE track exists.
   - Indirect: BE is connected via other stations (e.g., B-C-E or B-D-E).
   - Disconnected: No route between B and E.
2. **Determine edit operation**:
   - If *disconnected*: Add BE.
   - If *connected*: Remove an unrelated track (e.g., AD) or modify indirect paths.
3. **Apply edit**:
   - Current tracks: AB, AD, BC, BD, CE, DE.
   - BE is *indirect* (connected via B-C-E or B-D-E).
   - Based on historical patterns, remove AD (an unrelated track connected to A and D).

## Cautions
- Specific track targets may vary depending on the map state.
- No explicit rule table is provided, so rely on observed patterns.
- Ensure the edit aligns with the pre-press relationship classification.

Current observations and environment feedback always override this skill.