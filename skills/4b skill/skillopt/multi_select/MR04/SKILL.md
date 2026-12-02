

Wait until all attribute-derived device states are confirmed before calling ready

Adjust each device's state based on its initial state and booking attributes to ensure it matches the target state.

Set devices one at a time to avoid conflicts and ensure each change is acknowledged.

Call 'ready()' exactly once when all required devices are on and all others are off, even if the initial state already matches the target.
