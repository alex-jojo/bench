---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

- **Button press toggles** the track for the inspection pair's stations (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). Only the track explicitly defined in the inspection_pair is modified.
- **Classification of a pair** depends on whether the track exists before the press: if present, it's 'direct'; if no direct track but connected via others, it's 'indirect'; if no connection, it's 'disconnected'.
- **Action determination** is based on pre-action connectivity: if the pair is 'direct', add the track; if 'disconnected', remove the track. Consistency in classification ensures the same edit for the same button and relationship across all states.
- **No unintended modifications**: Buttons only affect tracks in their inspection_pair. For example, K3 (BE) must add/remove BE, not DE or CE.
