# Track State Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for button-press effects on a station network with five nodes (A-E), focusing on K2 (CD) button press effects.

## Possible Strategies
1. Verify initial presence/absence of CD track
2. Apply K2 button's toggle effect (remove if present, add if absent)
3. Maintain all non-CD tracks
4. Classify CD relationship before press (direct/indirect/disconnected)

## Retrieved Lessons
- From state-prediction-r06-h04: Button actions toggle specific tracks based on inspection pairs, with consistent effects for same button/relationship pairs
- From state-prediction-r06-h17: Same button/relationship pairs produce consistent edits (toggle CD track presence)
- From state-prediction-r06-h08: K3 (BE) reliably toggles BE track via atomic operation, suggesting similar consistency for K2 (CD)

## Execution Checklist
1. **Check initial CD track status** (present in before state: [AB, AC, AD, BD, BE, CD, DE])
2. **Apply K2 toggle** (remove CD as it is present)
3. **Preserve all other tracks** (AB, AC, AD, BD, BE, DE)
4. **Classify CD relationship before press** (direct - CD track exists)

## Cautions
- Button effects depend on initial state; must verify CD's presence before determining toggle direction
- Some trajectories show K2 affecting other tracks when CD was absent, but this contradicts the "same button/relationship always select same edit" constraint
- Always prioritize the explicit rule that K2 toggles CD track presence over inconsistent examples

Current observations and environment feedback always override this skill.