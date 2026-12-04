# Track Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press that toggles a specific inspection pair (AB, CD, or BE), and classify the pair's connectivity state before the toggle.

## Possible Strategies
1. Check if the inspection pair has a direct track in the current state
2. Toggle the track presence (add if absent, remove if present)
3. Classify the pair's connectivity state before the toggle:
   - Direct: Track exists between the pair
   - Indirect: Connected through other stations
   - Disconnected: No route exists

## Retrieved Lessons
- The `track-toggle-inspection-pair` skill confirms that pressing a button toggles the track between its assigned inspection pair (AB for K1)
- Previous observations show that K1 affects only the AB track, not other connections
- Connectivity classification requires checking both direct tracks and indirect paths through other stations

## Execution Checklist
1. Verify the current track map state: [AC, AD, AE, BC, BD, CD, DE]
2. Check for direct AB track: Not present
3. Check for indirect AB connectivity:
   - A connected to C and B connected to C → Path A-C-B
   - A connected to D and B connected to D → Path A-D-B
   → Classification: indirect
4. Execute K1 button press:
   - Toggle AB track (add since absent)
5. Update track map: Add AB to the current tracks

## Cautions
- Same button may have different effects in different initial states
- Always verify pre-toggle classification before executing the toggle
- The toggle affects only the inspection pair's track (AB for K1)

Current observations and environment feedback always override this skill.