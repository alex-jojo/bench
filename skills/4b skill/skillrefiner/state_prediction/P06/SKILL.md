---
name: p06-next-state
description: Predict the complete state after one action.
---
# Transition Rules

## g1
- When clicked as 0: Flip cell to 1 and affect right and down neighbors (clip at boundaries).
- When clicked as 1: Flip cell to 0 and affect right and down neighbors (clip at boundaries).

## g2
- When clicked as 0: Flip cell to 1 and affect up and left neighbors (clip at boundaries).
- When clicked as 1: Flip cell to 0 and affect up and left neighbors (clip at boundaries).

## g3
- When clicked: Flip cell only. No neighbor changes.

## Neighbor Table
For g1 and g2:
- (0,0): 1
- (0,1): 0
- (1,0): 0
- (1,1): 0
For g3:
- (0,0): 1
- (0,1): 1
- (1,0): 1
- (1,1): 1

## Key Observations
- H03: g1 (E) 1→0 affects right (F) and down (H) neighbors.
- H07: g1 (0) flips and affects right/bottom neighbors.
- H09: g2 (A) 0→1 affects up (E) and left (G) neighbors.
- H15: g3 (D) 1→0 flips only, no neighbors.
- H18: g3 (B) 1→0 flips only, no neighbors.
- H20: g1 (G) 1→0 no neighbors (boundary case).
