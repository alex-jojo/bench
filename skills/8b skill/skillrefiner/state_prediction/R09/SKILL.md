name: r09-next-state
description: Predict the complete state after one action.

## Transition rules
When pressing a button, toggle the specific track between its assigned pair (e.g., K1 toggles AB) without affecting other tracks. Classification before the press depends on pre-press connectivity: direct (track exists), indirect (connected via other stations), or disconnected (no path). Verify all possible routes between stations when assessing connection status after any track modification.