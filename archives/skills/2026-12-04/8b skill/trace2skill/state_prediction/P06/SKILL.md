# Complete skill directory

## File SKILL.md

---
name: p06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Glyph-Specific Transition Rules
- **g1**: Toggles itself (state flips regardless of value). If clicked cell is 0, also toggles right neighbor (e.g., E affects E and F).
- **g2**: Toggles itself and left neighbor (state flips) when cell is 0; toggles only itself when cell is 1 (e.g., B affects A and B).
- **g3**: Toggles adjacent cells (up/down/left/right) when cell is 1; toggles only itself when cell is 0 (e.g., D affects C and E).

### Core Principles
1. Always verify clicked cell's value (0/1) before applying transitions
2. Adjacent cell effects depend on glyph type and initial state
3. Apply changes simultaneously using original board state
4. Clip at boundaries; edge/corner cells have reduced neighbors

- [transition-rule-evidence](references/transition-rule-evidence.md)### Strategic Approaches
- Prioritize value-based targeting (0/1 state) for propagation impact
- Use g1 for broad state changes, g2 for cascading effects, g3 for precise adjustments
- Systematically test and refine based on observed transitions

> *See [transition-rule-evidence.md](#transition-rule-evidence) for detailed tables*


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
---

## Glyph Transition Tables

| Glyph | State | Effect |
|-------|-------|--------|
| g1 | 0 → 1 | Toggles itself and right neighbor |
| g1 | 1 → 0 | Toggles itself |
| g2 | 0 → 1 | Toggles itself and left neighbor |
| g2 | 1 → 0 | Toggles itself |
| g3 | 0 → 1 | Toggles adjacent cells (up/down/left/right) |
| g3 | 1 → 0 | Toggles itself |

## Verification Process
1. Read cells in A B C D E F G H I order
2. Check target cell's pre-click state (0/1)
3. Apply glyph-specific rules using original board state
4. Clip boundary effects and leave other cells unchanged
5. Confirm all changes are simultaneous and non-chained

## Example Scenarios
- Clicking g1 (E) when 0: E and F toggle
- Clicking g2 (B) when 1: B toggles
- Clicking g3 (D) when 0: C, D, E, and F toggle

