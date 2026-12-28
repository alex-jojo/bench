---
name: p03-next-state
description: Predict the complete state after one action.
---

## Transition rules

### g1
- Clicked cell is 0: Flip the clicked cell (0→1). Neighbors remain unchanged. Neighbor_table: (0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0.
- Clicked cell is 1: Flip the clicked cell (1→0). Neighbors remain unchanged. Neighbor_table: (0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0.

### g2
- Clicked cell is 0: Flip the clicked cell (0→1). Affects right and down neighbors (stencil: right_down). Neighbor_table: (0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0.
- Clicked cell is 1: Flip the clicked cell (1→0). Neighbors remain unchanged. Neighbor_table: (0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0.

### g3
- Clicked cell is 0: Flip the clicked cell (0→1). Affects right neighbor (stencil: right). Neighbor_table: (0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0.
- Clicked cell is 1: Flip the clicked cell (1→0). Neighbors remain unchanged. Neighbor_table: (0,0)→0, (0,1)→1, (1,0)→1, (1,1)→0.

## Key observations
- g1: Consistent neighbor behavior across all traces (H03, H19, H14).
- g3: Conflicting behavior for (0,0) (H12 vs. H03), but consistent for (1,1) (H19).
- g2: Resolved as (0,0)→flip+right_down, (1,1)→flip only (H05 vs. H15).
