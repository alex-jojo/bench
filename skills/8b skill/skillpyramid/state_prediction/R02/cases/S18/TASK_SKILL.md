# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing pre-press relationships and applying toggle rules to inspection pair tracks.

## Possible Strategies
1. Identify the inspection pair for the button (AB for K1)
2. Classify the pre-press relationship (direct/indirect/disconnected) based on current tracks
3. Apply the toggle rule for the button (add/remove the inspection pair track)
4. Predict the resulting track map configuration

## Retrieved Lessons
- **K1 (AB)** toggles the AB track. If AB is present, pressing K1 removes it; if absent, it adds it.
- Pre-press relationship classification: 
  - **Direct**: Track exists (AB is present in current tracks)
  - **Indirect**: Track absent but stations connected via other routes
  - **Disconnected**: No route exists between stations
- Only modifies the inspection pair track (AB for K1)

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BC, BD, BE, DE
- **Button**: K1 (toggles AB)
- **Pre-Press Relationship**: Direct (AB track exists)
- **Action**: Remove AB track
- **Post-Press Tracks**: AC, AD, AE, BC, BD, BE, DE

## Cautions
- Assumes consistent toggle behavior for the same button/relationship pair
- Requires accurate pre-press relationship classification
- Does not account for unobserved interactions with non-inspection pair tracks

Current observations and environment feedback always override this skill.