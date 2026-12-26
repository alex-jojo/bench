

## Track Toggle Logic
When pressing a button, check if its assigned track exists in the current map:
- If the track is present, remove it
- If the track is absent, add it
This toggle behavior applies to all buttons and tracks.

## Button-Track Mapping Rules
Each button corresponds to exactly one track pair:
- K1 always affects track AB
- K2 always affects track CD
- K3 always affects track BE
Do not infer or modify this mapping based on other factors.

## Pair Classification Guidance
Classify the assigned pair (direct/indirect/disconnected) before pressing to determine if the track needs addition/removal for the goal state.

## Always Verify Goal Alignment
Before pressing any button, check if the current track state matches the goal. If it does, stop immediately.
