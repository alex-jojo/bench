# Track State Prediction Before Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines the relationship between station pairs (direct, indirect, or disconnected) before a button press by analyzing current track states and connectivity.

## Possible Strategies
1. Check if the track for the button's assigned pair exists in the current state
2. If not present, determine if stations are connected through other tracks (indirect)
3. If no indirect path exists, classify as disconnected

## Retrieved Lessons
- From state-prediction-r04-h11: K2 (CD) is indirect when no direct track exists but stations are connected via other tracks
- From button-toggle-with-classifier: Classification is based solely on the map state before the button press
- From state-prediction-r04-h09: Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)

## Execution Checklist
1. Verify current track configuration: AB, AC, AD, BC, BD, CE, DE
2. Check if CD track exists: No
3. Evaluate indirect connectivity: 
   - C connected to A (AC)
   - A connected to D (AD)
   - Therefore, C-A-D path exists
4. Classify relationship: Indirect (no direct track but connected via A)

## Cautions
- Assumes consistent button behavior (K2 toggles CD)
- Requires accurate initial track state verification
- Does not account for button effects (toggling) or future state changes

Current observations and environment feedback always override this skill.