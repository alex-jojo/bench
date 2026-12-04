# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button once, based on the inspection pair and current connectivity state.

## Possible Strategies
1. Determine if the inspection pair's track exists in the current state
2. Toggle the presence of the inspection pair's track (add if absent, remove if present)
3. Classify the pair's relationship (direct/indirect/disconnected) before the toggle

## Retrieved Lessons
- From state-prediction-r10-h19: When the inspection pair is disconnected, the button press may add a track connecting one station in the pair to another. However, the problem statement specifies that the button press affects the assigned pair's track directly.
- From state-prediction-r10-h12: Button presses toggle the track between the assigned pair's stations. Conflicts in trajectory data suggest potential inconsistencies, but the problem statement clarifies that the same button and relationship always select the same edit.

## Execution Checklist
1. **Check current track list**: Confirm presence/absence of the inspection pair's track (CD for K2)
2. **Toggle track**: 
   - If CD is absent (as in this case), add CD to the track list
   - If CD is present, remove it
3. **Classify pair relationship before toggle**:
   - Check connectivity between C and D using existing tracks
   - C and D are connected via multiple paths (C-A-D, C-B-D, C-E-D) → classified as **indirect**

## Cautions
- Conflicting examples in retrieved skills suggest potential inconsistencies, but the problem statement explicitly states that the same button and relationship always select the same edit
- Ensure the toggle operation only affects the inspection pair's track (CD), not unrelated tracks

Current observations and environment feedback always override this skill.