

When a button is pressed, toggle the track between the two stations assigned to the button. If the track is present, remove it; if absent, add it.

When pressing a button, check if the track exists in current state: add if absent, remove if present

Maintain strict state consistency after each action by verifying track presence before modification

Before each button press, check the current state of the track map to determine the effect of the button press.
