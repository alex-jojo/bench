

## Verify Glyph State Before Clicking
Always check the current glyph state (0/1) of a button before clicking, as it determines how the transition will affect neighboring cells.

## Prioritize Goal-Related Clicks
Evaluate how each potential click affects the goal state before executing. Prefer buttons whose glyph transitions directly contribute to matching the goal configuration.

Track remaining clicks and avoid actions that don't reduce the difference from the goal.

After each action, verify if current state matches goal. If yes, terminate immediately.
