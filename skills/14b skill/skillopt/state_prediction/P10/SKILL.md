

## Glyph Transition Rules

### g1
- **Clicked 0**:
  - Flip cell (0→1)
  - Set right neighbor to 1 (if exists)
- **Clicked 1**:
  - Flip cell (1→0)
  - Set right neighbor to 0 (if exists)

### g2
- **Clicked 0**:
  - Flip cell (0→1)
  - Set left neighbor to 1 (if exists)
- **Clicked 1**:
  - Flip cell (1→0)
  - Set right neighbor to 1 (if exists)

### g3
- When clicked, regardless of value (0 or 1), flip the clicked cell. No neighbors are affected.

**Neighbor Table for g2**
- (0,1) → 0 (clicked=0, neighbor=1 → set to 0)
- (1,0) → 1 (clicked=1, neighbor=0 → flip to 1)

**Unobserved Cases**
- g1 clicked=1: No data available in provided trajectories.
