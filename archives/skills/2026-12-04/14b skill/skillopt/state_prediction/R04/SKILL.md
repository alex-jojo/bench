

## Button-Track Mapping Rules
Each button press must only affect the exact track pair defined in inspection_pairs. For example, K1 always affects AB, K2 always affects CD, and K3 always affects BE. Never modify other tracks during a button press.

## Classification-Action Mapping
Before pressing a button, classify the target pair (direct/indirect/disconnected). If the pair is direct, press the button to remove the track. If indirect or disconnected, press the button to add the track. This ensures alignment with the task's add/remove logic.

## Connectivity Assessment Protocol
To determine the relationship between two stations:
1. Check if a direct track exists between them
2. If not, check if they are connected via other stations
3. If no connection exists, they are disconnected

Use this assessment to guide add/remove decisions for each button press.

## State Consistency Checks
After each action, cross-reference the current track set with the goal. If the goal contains a track not in the current set, ensure it is added through the correct button. If the current set contains a track not in the goal, ensure it is removed through the correct button.
