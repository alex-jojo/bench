

Mandatory: Classify the relationship (direct/indirect/disconnected) of the inspection pair before executing any action.

When a button is pressed, use the inspection_pairs mapping to determine the exact track to modify. The button's key directly corresponds to the station pair that defines the track (e.g., K1=AB means the track AB is modified).

Before modifying a track, check its current presence in the map. If the track exists, remove it; if it doesn't, add it. This ensures the action toggles the track's state correctly.

Process inspection pairs in the order they appear in the inspection_pairs mapping to systematically resolve track discrepancies.
