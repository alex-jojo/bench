# Button Press Track Map Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the inspection pair's pre-press relationship based on connectivity.

## Possible Strategies
1. Identify the inspection pair for the button (K1 → AB)
2. Check pre-press connectivity of AB:
   - Direct: Track AB exists
   - Indirect: No direct track but alternate routes exist
   - Disconnected: No route connects A and B
3. Apply the button's toggle effect (remove AB if present, add if absent)
4. Verify new connectivity states after the edit

## Retrieved Lessons
- **K1 (AB)** toggles the AB track (from *state-prediction-r02-h06* and *button-toggle-inspection-track*)
- Pre-press relationship classification depends on track presence and alternate routes (*state-prediction-r02-h06*)
- Only the inspection pair track is modified (*button-toggle-inspection-track*)

## Execution Checklist
- **Current Tracks:** AB, AC, AD, AE, BD, BE, CE, DE
- **Inspection Pair:** K1 → AB
- **Pre-Press Check:**
  - AB exists → **Direct** relationship
- **Apply Toggle:**
  - Remove AB (no other track modifications)
- **Post-Press Tracks:** AC, AD, AE, BD, BE, CE, DE
- **Post-Press Relationship:**
  - A connected to D → D connected to B → **Indirect** relationship

## Cautions
- Assumes consistent button behavior (K1 always toggles AB)
- No other tracks are modified during this operation
- Alternate routes (like A-D-B) affect post-press classification but not the button's effect

Current observations and environment feedback always override this skill.