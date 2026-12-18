---
name: r08-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (AB) edits
- **Direct (AB exists)**: Remove BD
- **Indirect (AB connected via other tracks)**: Add AB
- **Disconnected (no AB track)**: Add AB

## K2 (CD) edits
- **Direct (CD exists)**: Add AC
- **Indirect (CD connected via other tracks)**: Remove BE
- **Disconnected (no CD track)**: Remove BE

## K3 (BE) edits
- **Direct (BE exists)**: Remove BE
- **Indirect (BE connected via other tracks)**: Add CD
- **Disconnected (no BE track)**: Add BE

## Relationship determination
1. **Direct**: Track exists between the inspection pair stations.
2. **Indirect**: Stations are connected through other tracks (no direct track).
3. **Disconnected**: No route exists between the stations.

## Execution logic
- For each button press, evaluate the pre-press relationship of its inspection pair.
- Apply the corresponding edit: add/remove the specified track.
- Maintain all other tracks unchanged.

## Key observations
- **R08/H06**: K3 (BE) removes BE when direct, adds CD when indirect.
- **R08/H19**: K1 (AB) removes BD when direct, adds AB when indirect.
- **R08/H16**: K3 (BE) toggles BE directly, K2 (CD) adds AC when direct.
- **R08/H18**: K3 (BE) toggles BE, K2 (CD) toggles CD via indirect edits.

