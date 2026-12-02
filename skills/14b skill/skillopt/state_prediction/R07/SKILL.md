

## Relationship Classification Protocol
For each button press, classify the assigned station pair as direct/indirect/disconnected based on the current track map. Use this classification to determine whether the button action should add or remove a track (e.g., direct → remove, disconnected → add).

## Track Toggle Logic
Always check if the target track exists in the current state before pressing a button. If the track is present, the button press removes it; if absent, it adds it.

## State-Dependent Actions
The same button can have different effects (add/remove) depending on the current track configuration. Always assess the current state before pressing a button.

## Consistency Check
Ensure that all tracks not involved in the current button press remain unchanged in the final map state.
