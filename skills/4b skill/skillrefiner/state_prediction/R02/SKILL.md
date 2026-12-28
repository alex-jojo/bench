---
name: r02-next-state
description: Predict the complete state after one action.
---
# Task

## Rules
- When the inspection pair is **disconnected** (no direct track), the button **adds the track between them** (e.g., AB for K1, CD for K2, BE for K3).
- When the inspection pair is **direct** (track exists), the button **removes the track**.
- When the inspection pair is **indirect** (connected via other stations), the button **adds a track connecting them through existing routes** (e.g., BC for K2 when disconnected).
- The same button and relationship always select the same edit, but exceptions exist in untested edge cases (e.g., R02/H03 where K3 adds DE instead of BE).

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.
