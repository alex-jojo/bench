

**Glyph Transition Rules**

| Glyph | Clicked Value | Action | Neighbors | Evidence |
|-------|---------------|--------|-----------|----------|
| g1 | 1 | Flip self | Right neighbor flipped | Trajectory 3 step 1 |
| g1 | 0 | Flip self | No neighbors | Trajectory 3 step 2 |
| g2 | 1 | Flip self | Left/up neighbors flipped | Trajectory 1,4 |
| g2 | 0 | Flip self | No neighbors | Trajectory 4 |
| g3 | 1 | Flip self | No neighbors | Trajectory 1,2 |
| g3 | 0 | No change | No neighbors | Trajectory 3 step 6 |

**Implementation Notes**
- Updates apply simultaneously using original board state.
- Neighbors clipped at boundaries (e.g., no left neighbor for column 1).
- Rules apply independently of goal and remaining clicks.

**Rule Exceptions**
- g3: Contradicts failure group's self-flip on 0 (Trajectory 3 step 6 shows no change).
- g1: Overrides failure group's left neighbor rule with right neighbor flip (Trajectory 3 step 1).
- g2: Expands failure group's left-only rule to include up neighbor (Trajectory 1/4).
