

When pressing a button, check if the track between its inspection_pair stations exists. If it does, remove it; if it doesn't, add it. This ensures consistent track modification based on current state.

Always modify only the specific track associated with the pressed button, leaving all other tracks unchanged.

Before applying a button press, explicitly check the current state to determine whether the track should be added or removed based on the inspection_pairs mapping.

Prioritize adding tracks that connect disconnected components in the current map.
