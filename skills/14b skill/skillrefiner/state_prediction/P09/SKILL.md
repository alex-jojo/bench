## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific rules with state checks
- **g1**: If clicked cell is 0, toggle only itself. If 1, toggle itself, right neighbor, and down neighbor. Clip at board boundaries.
- **g2**: If clicked cell is 0, toggle only itself. If 1, toggle itself, up neighbor, and left neighbor. Clip at board boundaries.
- **g3**: Toggle only itself regardless of state.

### Implementation constraints
- Apply all changes simultaneously using original board state.
- Verify clicked cell’s value (0/1) before applying glyph-specific rules.
- Require at least two distinct observations for each glyph-state combination (0 and 1) before generalizing rules.
- Boundary cells only toggle valid neighbors (e.g., leftmost cell has no left neighbor).