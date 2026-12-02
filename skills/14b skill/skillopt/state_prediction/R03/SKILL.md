

## Relationship-Based Action Rule
Before pressing a button, determine the current relationship between the assigned pair:
- If **direct** (track exists), **remove** the track
- If **indirect** or **disconnected**, **add** the track
This rule applies consistently for the same button and relationship across all states.

## Button-Track Mapping Rule
Each button press must exclusively affect the track pair specified in `inspection_pairs`. For example, K3 always affects BE, regardless of other tracks on the map. Do not infer or modify any other track pair based on the current state.

## Relationship Classification Focus
When classifying the relationship (direct/indirect/disconnected), always evaluate the specific track pair assigned to the button. For K3, this is BE. Ignore other track pairs when determining the action for the current button press.

## Goal-Oriented Track Modification
The agent systematically removes tracks not in the goal state and adds tracks that are required to achieve the goal, working incrementally toward the target configuration.
