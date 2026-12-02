

When pressing a button:
1. Check if the track between inspection_pair stations exists
2. If absent, add it; if present, remove it
3. Ensure all non-target tracks remain unchanged during this operation
4. Verify all goal tracks are present after each action

## Core Strategy
Evaluate the current state before each action to determine next steps. Use inspection_pairs to identify target tracks and apply buttons multiple times as needed, since effects depend on current track state. Always verify post-action state to guide subsequent actions.

### Rule: Relationship Classification
Classify the stations connected by the inspection pair as direct, indirect, or disconnected before taking action. This determines the appropriate track modification strategy.
