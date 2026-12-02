# Track Classification Before K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the relationship classification between CD stations before toggling the track, using established toggle logic.

## Possible Strategies
1. Confirm the current presence of the CD track in the initial state
2. Analyze connectivity paths between C and D before any changes
3. Apply K2's toggle effect (removal of CD track) to determine pre-press classification

## Retrieved Lessons
- **state-prediction-r01-h01**: CD track presence directly determines classification (direct/indirect/disconnected)
- **state-prediction-r01-h04**: K2 toggles CD track state (removes if present)
- **state-prediction-r01-h02**: Direct track existence overrides indirect paths for classification

## Execution Checklist
- **Verify CD Track Presence**: Confirm CD is in the current track list
- **Check Connectivity**: Ensure no alternative paths exist between C and D
- **Apply Toggle Logic**: K2 removes CD track (since it's present)

## Cautions
- The same button press may have different effects based on current state
- Direct track existence must be confirmed before applying toggle
- Inspection pair mapping is critical for correct track modification

Current observations and environment feedback always override this skill.