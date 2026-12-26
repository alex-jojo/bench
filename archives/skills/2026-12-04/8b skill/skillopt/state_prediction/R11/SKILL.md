

## Track State Verification
Before pressing any button, check if the track exists in the current state. If it does, pressing the button will remove it; if not, it will add it.

## Goal Alignment Check
Only perform actions that contribute to the goal state. If a track is not in the goal, avoid adding it unless necessary for intermediate steps.

When pressing a button, only toggle the track specified by inspection_pairs. Verify the track's current state before modification.

## Systematic Approach
Always evaluate the current track configuration before pressing buttons. Use inspection_pairs to determine required modifications, and verify the state before each action to guide sequential button presses toward the goal state.
