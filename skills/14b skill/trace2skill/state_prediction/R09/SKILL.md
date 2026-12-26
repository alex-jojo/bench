---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state using these rules:

### Rule Application Workflow
1. **Identify Inspection Pair**: Use `inspection_pairs` (e.g., K3 → BE).
2. **Evaluate Pre-Press Relationship**: Determine if the pair is *direct* (track exists), *indirect* (connected via other stations), or *disconnected* (no connection).
3. **Apply Rule Table**:
   - **Direct**: Remove the inspection pair's track *unless* it is required in the goal state.
   - **Disconnected**: Add the inspection pair's track.
   - **Indirect**: Add the inspection pair's track to create a direct connection.
4. **Goal-State Verification**: Ensure all goal-state tracks are present; add missing ones if they align with rules.
5. **Consistency Check**: Same button+relationship pair must always apply the same edit (e.g., K3+disconnected = add BE).

## Rule Table

Use the following rules to determine the edit:
- **K1 (AB)**:
  - If AB is *directly connected*: Remove AB.
  - If AB is *disconnected*: Add AB.
  - If AB is *indirectly connected*: Add AB.
- **K2 (CD)**:
  - If CD is *directly connected*: Remove CD.
  - If CD is *disconnected* or *indirectly connected*: Add CD.
- **K3 (BE)**:
  - If BE is *directly connected*: Remove BE.
  - If BE is *disconnected*: Add BE.
  - If BE is *indirectly connected* (e.g., via B-C-D-E): Remove a bypass track (e.g., AD) that enables the indirect path.

## Validation Checkpoints
- Cross-reference inspection pair with `inspection_pairs` mapping.
- Confirm relationship matches pre-press state (e.g., disconnected = no existing track).
- Ensure edits target only the inspection pair's track *unless* goal-state verification requires modifying another track.
- Verify consistency: Same button+relationship pair must always apply the same operation.
- Preserve goal-state tracks unless explicitly required to remove them.
