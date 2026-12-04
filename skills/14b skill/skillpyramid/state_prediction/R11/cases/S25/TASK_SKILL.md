# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the presence of a direct track between two stations assigned to a button press (AB, CD, or BE) and classify their pre-press relationship as direct, indirect, or disconnected.

## Possible Strategies
1. Identify the inspection pair from the button press using the inspection_pairs mapping
2. Check if a direct track exists between the pair in the current state
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the pre-press relationship based on connectivity

## Retrieved Lessons
- The core toggle mechanism from "track-toggle-inspection-pair" handles direct track presence/absence (L0)
- "state-prediction-r11-h11" confirms K3 (BE) adds the track when disconnected and removes it when direct
- "state-prediction-r11-h14" notes potential anomalies but validates the core toggle logic for most cases

## Execution Checklist
1. Confirm the button press (K3) maps to inspection pair BE
2. Check current track state for BE:
   - If present: remove BE track
   - If absent: add BE track
3. Classify pre-press relationship:
   - direct: BE track exists
   - disconnected: no BE track and no alternative routes
   - indirect: no BE track but connected via other stations
4. Leave all other tracks unchanged

## Cautions
- Only affects the exact inspection pair track (BE for K3)
- Indirect connections through other stations are not considered for the toggle operation
- Anomalies like unintended track modifications (observed in some H04/H10 cases) may occur but are not accounted for in this core logic

Current observations and environment feedback always override this skill.