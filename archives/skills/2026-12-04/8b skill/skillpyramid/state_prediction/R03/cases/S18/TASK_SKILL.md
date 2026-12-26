# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and connectivity classification for station pairs after a single button press, using deterministic track toggle rules and inspection pair relationships.

## Possible Strategies
1. Identify the track toggled by the button press using inspection_pairs (K1 → AB)
2. Apply the toggle operation to the current track state (remove AB if present)
3. Evaluate connectivity classification for the inspection pair before the press
4. Predict the complete track map after the toggle operation

## Retrieved Lessons
- **Track Toggle Mechanism**: K1 toggles AB track (removal if present). Current state shows AB is present, so it will be removed.
- **Connectivity Classification**: Before the press, AB has a direct track. After removal, check if alternative paths exist (e.g., A→C→B or A→D→B).
- **State Preservation**: All other tracks (AC, AD, AE, BC, BD, BE, DE) remain unchanged.

## Execution Checklist
- **Initial Track State**: AB, AC, AD, AE, BC, BD, BE, DE
- **Button Press Action**: K1 (toggles AB)
- **Post-Press Track State**: AC, AD, AE, BC, BD, BE, DE (AB removed)
- **Connectivity Classification Before Press**: Direct (AB track exists)
- **Connectivity Classification After Press**: Indirect (alternative paths like A→C→B exist)

## Cautions
- Ensure no unintended track modifications outside inspection_pairs
- Verify connectivity analysis accounts for multiple paths (e.g., A→C→B)
- The classification before the press is direct, but after removal, it becomes indirect due to existing alternative routes

Current observations and environment feedback always override this skill.