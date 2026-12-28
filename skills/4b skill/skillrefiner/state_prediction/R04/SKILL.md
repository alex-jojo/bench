---
name: r04-next-state
description: Predict the complete state after one action.
---
## Transition rules

### K1 (AB)
- If the inspection pair AB is **direct**, remove AB.
- If the inspection pair AB is **disconnected**, add AB.
- If the inspection pair AB is **indirect**, add AB.

### K2 (CD)
- If the inspection pair CD is **direct**, remove CD.
- If the inspection pair CD is **disconnected**, add CD.
- If the inspection pair CD is **indirect**, remove CD.

### K3 (BE)
- If the inspection pair BE is **direct**, remove BE.
- If the inspection pair BE is **disconnected**, add DE.
- If the inspection pair BE is **indirect**, add DE.

## Key observations
- **R04/H06**: BE disconnected → add DE (consistent with rule).
- **R04/H14**: BE disconnected → add DE (consistent with rule).
- **R04/H18**: BE disconnected → add DE (consistent with rule).
- **R04/H16**: BE disconnected → add AC (conflict; unresolved exception).
- **R04/H08**: AB indirect → add AB (consistent with rule).
- **R04/H13**: CD indirect → remove CD (consistent with rule).
- **R04/H09**: BE direct → remove BE (consistent with rule).

## Conflicts and exceptions
- **R04/H16**: When BE is disconnected, the edit targets AC instead of DE. This suggests an unresolved exception for tracks not directly connected to E, but the majority of cases support DE as the correct edit.
