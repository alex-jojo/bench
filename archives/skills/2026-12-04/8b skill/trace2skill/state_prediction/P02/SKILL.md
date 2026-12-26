# Complete skill directory

## File SKILL.md

---
name: p02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific State Rules
- **g1**: Toggles self and cell below (if exists) when value=1; toggles only self when value=0
- **g2**: Toggles self and all adjacent cells (horizontal/vertical) when value=1; toggles only self when value=0
- **g3**: Toggles self and cell right (if exists) when value=1; toggles only self when value=0

### Universal Principles
- All clicks invert clicked cell's value using pre-click state
- Neighboring cells remain unchanged unless specified by glyph rules
- Apply changes simultaneously based on original board state
- Clip at boundaries (corner cells affect 2-3 neighbors, edge cells affect 2-3, center cells affect 4)

### Verification Checklist
1. Confirm cell state (0/1) and glyph type before clicking
2. Validate neighbor existence within boundaries
3. Ensure simultaneous state updates using pre-click values
4. Track clicked cells to prevent reversion

### Key Strategies
1. Prioritize 0→1 conversions for direct goal alignment
2. Process cells in A→I order using original state
3. Avoid double-clicking by tracking clicked cells
4. Use reference file for detailed glyph behavior patterns

See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed glyph behavior patterns and adjacency rules.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
---

## Observed Glyph Behaviors

### g1
- Value=1: Toggles self and cell below
- Value=0: Only toggles self

### g2
- Value=1: Toggles self and all adjacent cells
- Value=0: Only toggles self

### g3
- Value=1: Toggles self and cell right
- Value=0: Only toggles self

## Boundary Conditions
- Corner cells (A, C, G, I): 2-3 neighbors
- Edge cells: 2-3 neighbors
- Center cells (E): 4 neighbors

## Implementation Notes
- All changes apply simultaneously using original state
- Adjacency includes horizontal/vertical neighbors only
- Clip at boundaries to prevent out-of-bounds errors

## Best Practices
Always evaluate full board state (A-I) before actions. Track clicked cells to avoid reversion.

