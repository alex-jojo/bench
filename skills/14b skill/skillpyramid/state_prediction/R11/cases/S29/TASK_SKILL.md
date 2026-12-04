# Track State Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (which toggles the AB track) and classify the AB relationship before the press.

## Possible Strategies
1. Identify the current presence of the AB track
2. Toggle AB's presence (add if absent, remove if present)
3. Classify AB's relationship before the press based on direct/indirect/disconnected status
4. List the final track configuration after the toggle

## Retrieved Lessons
- The K1 button toggles the AB track (add if absent, remove if present) according to the inspection_pairs mapping
- Before the press, AB's status must be determined by checking for a direct track and analyzing connectivity through other stations
- The same button press always affects the same inspection pair (AB for K1) consistently

## Execution Checklist
1. Check if AB track exists in the current state
2. Determine AB's classification before the press:
   - If AB track exists: classify as "direct"
   - If AB track does not exist but A and B are connected through other stations: classify as "indirect"
   - If AB track does not exist and A and B are not connected through other stations: classify as "disconnected"
3. Toggle AB track (add if absent, remove if present)
4. List all tracks from the original state plus the toggled AB track

## Cautions
- Ensure accurate interpretation of indirect connectivity (e.g., A connected to C and B connected to C creates an indirect path)
- Assume consistent toggle behavior for K1 (always affects AB pair)
- Do not assume other tracks change unless explicitly toggled

Current observations and environment feedback always override this skill.