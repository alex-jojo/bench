# Complete skill directory

## File SKILL.md

---
name: p06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Value-Dependent Transition Rules

Before applying a glyph's transition rule, **check the clicked cell's value (0 or 1)**. The same glyph may have different effects based on this value:

- **g1**:
  - Clicking a **0** toggles the clicked cell, its right neighbor (if exists), and its below neighbor (if exists).
  - Clicking a **1** toggles the clicked cell and its right neighbor (if exists).

- **g2**:
  - Clicking a **0** toggles the clicked cell, the cell directly above (if exists), and the cell directly to the left (if exists).
  - Clicking a **1** toggles only the clicked cell.

- **g3**:
  - Clicking a **0** or **1** toggles only the clicked cell.

### Boundary Handling
- Leftmost column cells have no left neighbor; rightmost column cells have no right neighbor.
- Topmost row cells have no above neighbor; bottommost row cells have no below neighbor.
- Changes apply simultaneously using the original board state before the click.
- Always verify the clicked cell's value (0/1) before applying rules.

### Position-Dependent Effects
Same-glyph buttons may affect different cells based on their position. Always verify:
1. The clicked cell's initial state (0/1)
2. The glyph's position (corner, edge, center)
3. Board boundaries when applying toggles

### Validation Checkpoints
Before applying rules:
- Cross-reference with recorded before/after states
- Clip changes at board boundaries
- Do not assume uniform behavior across same-glyph buttons
- Document unresolved effects explicitly

### Reference Files
For detailed transition examples, see:
- [references/transition-rule-evidence.md](references/transition-rule-evidence.md) (observed examples for g1, g2, g3 behaviors)

### Edge/Corner Prioritization
Prioritize clicking edge or corner cells to ensure boundary clipping does not disrupt patterns. Clicking H (a corner) toggles itself and its up/left neighbors without affecting out-of-bounds cells.

### Opposite-Value Correction
Use opposite-value clicks to neutralize unintended changes. Clicking a cell with the opposite value of the target state can reverse errors (e.g., clicking C=1 to correct B=0→1).


## File references/transition-rule-evidence.md

# Transition Rule Evidence

## g2 Behavior (H13-2)
- Clicking H (g2, 0) toggled H, E, and G.
- Boundary clipping: No out-of-bounds effects observed.

## g3 Behavior (H13-1/H13-4)
- Clicking B (g3, 0) flipped B to 1.
- Clicking F (g3, 1) flipped F to 0.

## g1 Undefined Status
- No recorded clicks on g1 buttons (E, G, I) in the analysis.

