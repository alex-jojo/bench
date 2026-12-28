# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, focusing on the inspection pair CD's pre-press relationship and the rule that the same button and relationship always select the same edit.

## Possible Strategies
1. Analyze the current tracks to determine the pre-press relationship of CD.
2. Apply the edit based on the relationship (add CD if indirect, remove CD if direct).
3. Verify consistency with retrieved skills and trajectory evidence.

## Retrieved Lessons
- **Indirect relationship** (CD connected via B) → **add CD** (as per state-prediction-r10-h10).
- **Direct relationship** (CD present) → **remove CD** (as per state-prediction-r10-h16).
- Trajectory evidence shows K2 removes CD when present (state-prediction-r10-h14), but CD is not present here.

## Execution Checklist
- **Step 1**: Check if CD is present in the initial tracks. It is not (initial tracks: AB, AD, AE, BC, BD, BE, CE, DE).
- **Step 2**: Determine relationship between C and D. They are connected via B (BC and BD), so relationship is **indirect**.
- **Step 3**: Apply edit for K2 (indirect → add CD).
- **Step 4**: Confirm final tracks include all initial tracks plus CD.

## Cautions
- Ambiguity in retrieved skills about exact track targets; rely on relationship-based logic.
- Trajectory inconsistencies (e.g., K3 removing AD instead of adding BE) suggest the same button may target unrelated tracks, but this is not explicitly ruled out.
- Always prioritize the inspection pair's relationship over trajectory anomalies.

Current observations and environment feedback always override this skill.