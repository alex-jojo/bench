# Complete skill directory

## File SKILL.md

---
name: p04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Transition Rules
- **g1**: Toggles self when 0; toggles self and left/down neighbors when 1
- **g2**: Toggles self and right neighbor when 0; toggles self only when 1
- **g3**: Toggles self and adjacent cells (left/right/down) when 0; toggles self only when 1

### Pre-click State Check
Always verify cell value before clicking. Glyph rules depend on pre-click state:
- 0: Toggle self and adjacent cells (N/E/S/W) respecting boundaries
- 1: Toggle self only for g2/g3; g1 always toggles self

### Validation Checklist
1. Confirm cell value (0/1) and glyph type before clicking
2. Apply rules based on pre-click state and glyph type
3. Simultaneously update all affected cells using original board state
4. Clip at boundaries; ignore chained effects
5. Prioritize cells aligning with goal state for efficiency

### Strategic Click Optimization
1. Prioritize g3 cells for broad ripple effects
2. Use sequential toggling to minimize redundancy
3. Leverage central cells (like E) for maximum influence
4. Focus on glyphs contributing most to goal configuration
5. Always validate neighbor interactions match glyph-state rules

### Reference
See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples and validation checks.


## File references/transition-rule-evidence.md

## Transition Rule Examples

### Glyph-State Behavior
- **g1(0)**: Toggles self and flips left/down neighbors (e.g., G toggles F/H)
- **g1(1)**: Toggles self only (e.g., D toggles to 0)
- **g2(0)**: Toggles self and right neighbor (e.g., B toggles C)
- **g2(1)**: Toggles self only (e.g., F toggles to 0)
- **g3(0)**: Toggles self and adjacent cells (e.g., C toggles B/D)
- **g3(1)**: Toggles self only (e.g., E toggles to 0)

### Boundary Handling
- Corner cells (A, C, G, I) only affect existing neighbors
- Clicking H (g2) toggles only I (right neighbor)
- Clicking G (g1) toggles self and flips F/H

### Validation Checklist
1. Record clicked cell's state (0/1) and glyph before toggling
2. Apply changes to all affected cells simultaneously
3. Verify neighbor toggles match glyph-state rules
4. Clip at board boundaries for edge cells

