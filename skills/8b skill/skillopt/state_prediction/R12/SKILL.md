

When pressing a button, verify the inspection_pairs mapping to identify the exact track pair associated with the button. Only modify that specific track, preserving all other tracks unchanged.

## Key-Effect Mapping
When pressing a key, first verify its assigned station pair from inspection_pairs. Always add the track if it's absent, or remove it if present, while preserving all other tracks.

Use inspection pairs to target tracks aligned with the goal. Press buttons repeatedly to toggle track presence until the desired state is achieved, verifying each change against the goal configuration.

After each action, evaluate the track configuration to adjust subsequent actions, ensuring all tracks in the goal state are present and those not in the goal are absent.
