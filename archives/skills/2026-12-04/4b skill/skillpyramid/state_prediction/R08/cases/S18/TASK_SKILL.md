# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by determining the effect of the button press on the assigned station pair.

## Possible Strategies
1. Identify the button's assigned station pair (e.g., K1: AB).
2. Check if a direct track exists between the pair in the current map.
3. Apply the button's effect (remove if present, add if absent) based on the inspection_pairs.
4. Update the track map accordingly.

## Retrieved Lessons
- **Toggle Rule**: Pressing a button toggles the presence of the track between the assigned pair. If the track is present, it is removed; if absent, it is added.
- **Consistent Effect**: The same button always modifies the track for its assigned pair, regardless of the current state.
- **State Dependency**: The classification of the pair (direct, indirect, disconnected) depends on the map's state before the press.

## Execution Checklist
- **Step 1**: Confirm the button's assigned pair (K1: AB).
- **Step 2**: Check if AB is present in the current track map. If present, remove it; if absent, add it.
- **Step 3**: Update the track map by removing or adding AB.
- **Step 4**: Verify the updated track map includes all tracks except AB.

## Cautions
- Button effects may vary in inconsistent states, but the primary rule is that the button press modifies the track for the assigned pair.
- Ensure the track map is updated correctly based on the current state before the press.
- Always verify the final track map against the inspection_pairs and the button's effect.

Current observations and environment feedback always override this skill.