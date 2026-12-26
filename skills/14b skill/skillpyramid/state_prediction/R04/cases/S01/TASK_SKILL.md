# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by evaluating the pre-press relationship (direct, indirect, disconnected) of the assigned inspection pair and applying rule-based edits.

## Possible Strategies
1. **Classify the inspection pair's relationship** (direct/indirect/disconnected) based on current tracks.
2. **Apply rule-based edits** for the specific button and relationship:
   - **K2 (CD):**
     - *Direct (CD exists)*: Remove CD (per state-prediction-r04-h16).
     - *Indirect (C-D connected via other stations)*: Remove BD (per state-prediction-r04-h12/h13).
     - *Disconnected (no route between C-D)*: Add CD (per state-prediction-r04-h12/h19).
   - **K3 (BE):** Remove BE if direct, add DE if disconnected (per state-prediction-r04-h12/h16).
   - **K1 (AB):** Add CE if disconnected (per state-prediction-r04-h19).

## Retrieved Lessons
- **button-action-relationship-based-abstract-pattern**: Relationship-based editing logic (direct → removal, disconnected → addition).
- **state-prediction-r04-h12**: K2 direct → no change (conflicting with h16).
- **state-prediction-r04-h16**: K2 direct → remove CD (supported by step 6 evidence).
- **state-prediction-r04-h19**: K2 direct → remove AB (conflicting with h16).

## Execution Checklist
1. **Classify CD relationship**:
   - Current tracks include CD → **direct**.
2. **Apply K2 rule for direct relationship**:
   - Based on **state-prediction-r04-h16** (strongest evidence), remove CD.
3. **Update track map**:
   - Remove CD from the list of tracks.
   - All other tracks remain unchanged.

## Cautions
- Conflicting rules for K2 direct (remove CD vs. no change/AB removal) may require further data.
- Ensure the relationship classification is accurate (e.g., verify indirect paths).
- Peripheral track edits (e.g., BD removal) depend on indirect path configuration, which may vary.

Current observations and environment feedback always override this skill.