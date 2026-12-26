

## Classification Check
Before pressing any button, analyze the current relationship between the pair:
1. Direct: Track exists or can be added directly
2. Indirect: Connected via other stations
3. Disconnected: No path exists
Use this classification to determine the correct button action.

## Observe current state before each action
Always check the track configuration before pressing buttons to determine the correct modification (add/remove track).

## Targeted Edits with Inspection Pairs
Use the inspection_pairs mapping to determine which station pair the button affects. Focus on pairs directly associated with the button being pressed to achieve precise state changes.

Before applying an action:
1. Check if the track defined by the inspection pair exists in the current state
2. If it exists, remove it; if not, add it
3. Ensure this operation doesn't disrupt required tracks in the goal state
