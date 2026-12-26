# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after button presses, focusing on toggling the inspection pair track based on pre-press connectivity

## Possible Strategies
1. Identify the button's assigned station pair (K1: AB, K2: CD, K3: BE)
2. Check if the pair has a direct track in the current state
3. If direct: Remove the track between the pair
4. If indirect/disconnected: Add the track between the pair
5. Maintain all other tracks unchanged

## Retrieved Lessons
- The core rule of toggling inspection pair tracks based on pre-press connectivity is established in "button-toggle-inspection-pair-track"
- Observed patterns from "state-prediction-r08-h01" confirm that K2 adds CD when disconnected and removes CD when direct
- Anomalies noted in other skills (e.g., K2 adding AC instead of CD) are considered unresolved but do not invalidate the core rule

## Execution Checklist
1. Identify the pressed button (K2 in this case)
2. Determine the inspection pair (CD for K2)
3. Check current track list for CD:
   - Direct: CD is present in the track list
   - Indirect/Disconnected: CD is absent but C and D are connected through other stations
4. For this case:
   - Current tracks: AB, AC, BC, BD, CE, DE
   - CD is absent but C-B-D forms an indirect connection
5. Apply toggle operation: Add CD track (since the pair is indirectly connected)
6. Maintain all other tracks (AB, AC, BC, BD, CE, DE remain unchanged)

## Cautions
- Same button may have different effects depending on pre-press connectivity state
- Always preserve non-target tracks
- Anomalies like unexpected track modifications (e.g., K2 adding AC instead of CD) may occur but are not part of the core toggle logic
- This skill assumes the button press strictly follows the inspection pair mapping

Current observations and environment feedback always override this skill.