

When pressing a button, check if the track between its inspection_pair stations exists in the current map. Add it if absent, remove it if present, preserving all other tracks.

After each action, verify that all tracks in the final state are explicitly present in the goal set, removing any extraneous additions.

Prioritize maintaining existing tracks unless the button's inspection_pair directly contributes to the goal state.

When a track is required for the goal and not present, press the button corresponding to that track's station pair.
