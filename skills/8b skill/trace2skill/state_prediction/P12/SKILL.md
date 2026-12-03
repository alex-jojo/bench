# Complete skill directory

## File SKILL.md

---
name: p12-next-state
description: Predict the complete state after one action.
---

- [Transition Rule Evidence](references/transition-rule-evidence.md): For detailed glyph behavior and state transition analysis## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Toggle Rules
- **g1**: 0 → toggle self + adjacent cells; 1 → toggle self only
- **g2**: 0 → toggle self + adjacent cells; 1 → toggle self only
- **g3**: 0 → toggle adjacent cells; 1 → toggle self only

### Key Principles
1. Check original cell value (0/1) before transitions
2. Apply all changes simultaneously using pre-action state
3. Clip boundaries; edge cells only affect existing neighbors
4. Prioritize edge cells (A, C, D, G, I) first to minimize cascading effects

### Validation
- Record pre-click state
- Apply rules using original board
- Confirm only targeted cells change

[[references/transition-rule-evidence.md]]: For detailed glyph behavior and state transition analysis


## File references/transition-rule-evidence.md

---
title: Transition Rule Evidence
description: Detailed analysis of glyph behavior and state transitions

## Glyph Behavior
- g1: toggles adjacent cells when 0 (observed in H15)
- g3: toggles cell above when 1 (observed in H15)
- Boundary clipping prevents out-of-bounds toggles (observed in H15)

## State Check
Always verify clicked cell's state (0/1) before applying transitions. Use original board state for all calculations.

## Boundary Rules
Clip at edges; unchanged cells remain unaltered.
---

