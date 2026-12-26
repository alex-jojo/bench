name: r07-next-state

description: Predict the complete state after one action.

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action
When a button is pressed, the track between its two inspection_pair stations is toggled (present ↔ absent). This action does not affect other tracks.

### Classification
Classify the assigned pair based on the track map state before the press. A pair is:
- direct: if the track exists between the stations
- indirect: if the stations are connected via other tracks
- disconnected: if no route connects the stations

### Consistency
Same button/relationship always applies the same edit (add/remove) to the specified track. Button presses modify only the track between the two stations in the inspection pair, not other tracks.