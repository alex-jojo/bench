name: p10-next-state
description: Predict the complete state after one action.

## Transition rules

Apply these rules strictly: 
1. **g1**: Toggle itself always (0↔1)
2. **g2**: If 1 → toggle itself and right cell; if 0 → toggle only itself
3. **g3**: If 0 → toggle self and adjacent cells; if 1 → toggle only itself

Process: 
- Read cells in A B C D E F G H I order
- Apply all changes simultaneously using original board state
- Clip at boundaries, keep other cells unchanged
- No chained clicks