# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing the inspection pair's pre-press relationship and applying the button's toggle effect.

## Possible Strategies
1. Identify the inspection pair for the button (K3 → BE)
2. Check current track state for BE
3. Classify pre-press relationship (direct/indirect/disconnected)
4. Apply toggle operation to BE track
5. Predict resulting track map and connectivity

## Retrieved Lessons
- **state-prediction-r05-h15**: Buttons toggle tracks between their inspection pairs. K3 toggles BE.
- **state-prediction-r05-h04**: Pre-press relationship determines edit type. Direct connections (existing tracks) trigger removal.
- **state-prediction-r05-h12**: Inspection pairs directly determine target tracks. K3 targets BE.

## Execution Checklist
1. **Verify current tracks**: Confirm BE exists in the initial state (it does).
2. **Classify relationship**: Since BE is present, relationship is **direct**.
3. **Apply toggle**: Pressing K3 removes BE.
4. **Update track map**: Remove BE from the current tracks.
5. **Verify connectivity**: After removal, check if B and E remain connected through other tracks (BC, BD, CE, DE).

## Cautions
- Assumes consistent button behavior (toggle effect).
- Requires accurate initial track state verification.
- If multiple paths exist, relationship classification depends on direct track presence.

Current observations and environment feedback always override this skill.