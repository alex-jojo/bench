

## Button Action Rules
Each button press affects **only** the track pair assigned to that button (e.g., K1 → AB, K2 → CD, K3 → BE). Do not modify other tracks.

## Relationship Classification Rules
Always determine the relationship status (direct/indirect/disconnected) of the button's assigned pair **before** the press using the current track map state. This determines whether the action will add or remove the track.

## Toggle Logic
If the relationship is direct (track exists), the button press removes the track. If indirect or disconnected (no direct track), the button press adds the track. This applies to all button presses regardless of prior actions.

## Track State Management
Maintain a complete and up-to-date record of all track presence/absence in the map. After each button press, update this record immediately to reflect the new state before proceeding to the next step.
