# Track Toggle Prediction with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) and classify the inspection pair's relationship (direct/indirect/disconnected) before the press.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K2 → CD).
2. Check if the direct track between the pair exists in the current map.
3. Toggle the track's presence (add if absent, remove if present).
4. Classify the pair's relationship before the toggle by checking for direct connection or indirect paths.

## Retrieved Lessons
- **toggle-inspection-pair-track**: Provides the core mechanism for toggling direct tracks between inspection pairs.
- **state-prediction-r01-h18**: Highlights the need to verify track presence before toggling and notes potential inconsistencies in unrelated track modifications.
- **state-prediction-r01-h05**: Emphasizes handling edge cases where unrelated tracks might be modified, though this is not observed in the current task.

## Execution Checklist
1. **Identify Inspection Pair**: For K2, the pair is CD.
2. **Check Track Presence**: 
   - Current tracks: AB, AC, AE, BD, CE, DE.
   - CD is absent.
3. **Toggle Track**: Add CD to the track list.
4. **Classify Pre-Press Relationship**:
   - Direct: CD is absent.
   - Check for indirect paths: C is connected to E (CE), and E is connected to D (DE). Thus, C and D are indirectly connected.
   - Classification: **indirect**.

## Cautions
- The toggle operation only affects the direct track between the inspection pair (CD in this case). Other tracks remain unchanged.
- Indirect connectivity (e.g., via E) does not affect the "direct" classification but influences the "indirect" classification.
- Unresolved cases in retrieved skills (e.g., unrelated track modifications) are not observed here, but should be noted if they occur.

Current observations and environment feedback always override this skill.