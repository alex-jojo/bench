# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the full track configuration after one button press (K1/K2/K3) by toggling the inspection pair's track based on its pre-press relationship state.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K2 → CD)
2. Classify the pre-press relationship between the pair (direct/indirect/disconnected)
3. Toggle the track between the pair (remove if direct, add if not direct)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From `track-toggle-inspection-pair`: Toggle CD track if direct (present) or disconnected (absent), but add if indirectly connected
- From `state-prediction-r04-h07`: K2 toggles CD track directly (present → absent or vice versa)
- From `state-prediction-r04-h06`: K2 removes AB if CD is directly connected (but this is trajectory-specific and not generalizable)

## Execution Checklist
1. Confirm inspection pair for K2 is CD
2. Check if CD track exists in the before state (current tracks include CD)
3. Since CD is directly connected, remove it from the track list
4. Ensure no other tracks are modified (AB, AC, AD, BD, BE, CE remain unchanged)

## Cautions
- Same button may have different effects in different initial states
- Always verify pre-press relationship before applying toggle
- Do not assume secondary track modifications unless explicitly documented in current trajectory

Current observations and environment feedback always override this skill.