# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration after pressing a button, including track additions/removals and relationship classifications between inspection pairs.

## Possible Strategies
1. Identify the inspection pair assigned to the pressed button (K2 → CD)
2. Classify pre-press relationship using current track state:
   - Check direct track existence (CD)
   - Analyze connectivity through other tracks (C-B-D path)
3. Apply toggle operation per rule table (add CD track)
4. Predict resulting track configuration with updated state

## Retrieved Lessons
- **button-toggle-track-relationship-classifier**: 
  - Direct relationship requires explicit track (CD)
  - Indirect relationship requires alternative paths (C-B-D)
  - Toggle operation adds/removes target track (CD)

## Execution Checklist
- **Input Validation**: Confirm current tracks [AB, AC, BC, BD, CE, DE] and action K2
- **Track Presence Check**: CD track is absent
- **Connectivity Analysis**: C connected to B (BC), B connected to D (BD) → indirect path
- **Toggle Operation**: Add CD track (no other tracks modified)
- **Post-Press State**: Tracks = [AB, AC, BC, BD, CE, DE, CD]
- **Relationship Classification**: Pre-press = indirect (path exists), Post-press = direct (track added)

## Cautions
- Assumes no other track modifications during toggle
- Connectivity analysis depends on static initial state
- Disconnected cases require explicit path verification (not needed here)
- Rule table ensures consistent toggle behavior for same button/relationship pairs

Current observations and environment feedback always override this skill.