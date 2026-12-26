# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) that toggles the track between its assigned inspection pair (AB, CD, or BE) based on the pre-press relationship between the pair.

## Possible Strategies
1. Evaluate the pre-press relationship between the inspection pair stations (direct/indirect/disconnected)
2. Toggle the track between the pair: remove if direct, add if indirect/disconnected
3. Preserve all other tracks unchanged

## Retrieved Lessons
- `track-toggle-inspection-pair`: Core logic to toggle the inspection pair track based on pre-press relationship (direct → remove, indirect/disconnected → add)
- `state-prediction-r04-h06`: Observed that K2 (CD) removes AB if CD is directly connected, but this does not apply here as CD is not directly connected
- `state-prediction-r04-h07`: Confirmed that K2 toggles CD directly, with anomalies involving other tracks (like BD removal) not reproducible under standard logic

## Execution Checklist
1. Identify the inspection pair for the button press (K2 → CD)
2. Check if CD is directly connected in the current track map (current tracks: AB, AD, AE, BC, BD, BE, CE, DE → CD is absent)
3. Check if CD is indirectly connected:
   - C is connected to B (BC) and D is connected to B (BD) → path C-B-D
   - C is connected to E (CE) and D is connected to E (DE) → path C-E-D
   → CD is indirectly connected
4. Toggle CD: add CD to the track map
5. Preserve all other tracks (AB, AD, AE, BC, BD, BE, CE, DE remain unchanged)

## Cautions
- Same button may have different effects in different initial states; always assess pre-press relationship first
- Do not assume secondary track modifications unless explicitly documented in the current task context
- The toggle logic applies only to the inspection pair track (CD in this case)

Current observations and environment feedback always override this skill.