---
name: p08-next-state
description: Predict the complete state after one action.
---

## Transition rules

### g1
- Clicking a 1: Flips to 0 with no neighbors.
- Clicking a 0: Flips to 1 and affects the right neighbor (if exists).

### g2
- Clicking any value: Toggles the cell (0↔1) with no neighbors affected.

### g3
- Clicking a 1: Flips to 0 and affects right and below neighbors (if exist).
- Clicking a 0: Flips to 1 with no neighbors.

## Effects

- **Clicked cell**: Always toggles (0↔1) for g1 and g2, flips to 1 for g3 when 0.
- **Neighbors**: Only affected for g1 (right) and g3 (right/below) based on pre-click values.
- **Boundaries**: No changes beyond board edges.
- **No-ops**: All other cells remain unchanged.

## Key Observations
- H07: g1 (0) affects right neighbor (E→1, F→0).
- H02: g1 (0) on I (no right neighbor) flips to 1.
- H06: g2 (1) flips to 0 with no neighbors.
- H18: g3 (0) flips to 1 with no neighbors.
- H12: g1 (0) on E (no change) may be an edge case.

