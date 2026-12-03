# Predict Track Relationship After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the relationship classification (direct/indirect/disconnected) for an inspection pair after a single button press that toggles its assigned track.

## Possible Strategies
1. Confirm the button press (K1) and its assigned station pair (AB).
2. Apply the toggle operation to the AB track (add if absent, remove if present).
3. Analyze the updated track state to classify AB's relationship:
   - **Direct**: AB track exists.
   - **Indirect**: AB track absent but stations connected via other tracks.
   - **Disconnected**: No path exists between stations.

## Retrieved Lessons
- **Button press effects**: Only the inspection pair track (AB) is modified. Other tracks (AC, AD, BC, BD, DE) remain unchanged.
- **Connectivity rules**: 
  - Direct: Track exists (AB).
  - Indirect: Track absent but stations connected via other tracks (e.g., A-C-B or A-D-B).
  - Disconnected: No path exists between stations.

## Execution Checklist
- **Initial state**: Tracks are AC, AD, BC, BD, DE. AB is absent.
- **Button press (K1)**: Toggle AB track (now present).
- **Post-toggle state**: AB is present, and existing tracks (AC, AD, BC, BD, DE) remain.
- **Classification**: AB has a direct track, so classification is **direct**.

## Cautions
- Assumes no unintended track modifications beyond the inspection pair.
- Connectivity analysis depends on the exact track state after the toggle.
- The same button always toggles the same track, regardless of prior state.

Current observations and environment feedback always override this skill.