# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by analyzing the pre-press relationship (direct, indirect, disconnected) of the assigned inspection pair and applying rule-based edits.

## Possible Strategies
1. Analyze current track configuration to determine connectivity between inspection pair stations
2. Classify relationship as direct, indirect, or disconnected
3. Apply rule-based edit based on button and relationship type
4. Maintain all other tracks unchanged

## Retrieved Lessons
- For K2 (CD) with indirect relationship: Remove BD (as observed in state-prediction-r04-h13 and state-prediction-r04-h19)
- Indirect relationship means stations are connected via other stations but no direct track exists
- The same button and relationship always select the same edit

## Execution Checklist
1. **Check current tracks**: AB, AC, AE, BD, CE, DE
2. **Evaluate CD relationship**:
   - Direct: CD exists? ❌
   - Indirect: Are C and D connected via other stations? ✅ (C-A-B-D and C-E-D)
   - Disconnected: No path exists? ❌
3. **Apply rule for K2 (CD) with indirect relationship**: Remove BD
4. **Maintain all other tracks**: AB, AC, AE, CE, DE remain
5. **Final track configuration**: AB, AC, AE, CE, DE

## Cautions
- Assumes consistent button-relationship mappings as observed in training data
- May fail if new states or relationships are encountered without explicit rules
- Requires explicit rule table for precise edit determination

Current observations and environment feedback always override this skill.