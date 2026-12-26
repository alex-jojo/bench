# Complete skill directory

## File SKILL.md

---
name: p02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Apply glyph-specific transition rules based on cell state (0/1) and position:

- **g1**: Clicking a `g1` cell:
  - If value is **1**: Toggle self and cell directly below (if in bounds)
  - If value is **0**: Toggle self only

- **g2**: Clicking a `g2` cell:
  - If value is **1**: Toggle self only
  - If value is **0**: No change

- **g3**: Clicking a `g3` cell:
  - If value is **1**: Toggle self and right neighbor (if in bounds)
  - If value is **0**: Toggle right neighbor (if in bounds)

### Application Constraints
- Changes apply simultaneously using the original board state before the click.
- Boundary clipping applies to all glyphs (e.g., rightmost column has no right neighbor).
- All changes occur **simultaneously** based on the pre-click state.

### Pre-Click Verification
- Before clicking a cell, verify its current value (0/1). Only click cells whose current value differs from the goal state to avoid toggling to the wrong state.

### Glyph Rule Consistency Check
Verify all instances of the same glyph follow identical transition rules. For example, if g2 toggles when clicked on 1, it must do so consistently for all g2 buttons.

### Glyph Coverage Requirement
Ensure all unique glyph types in the board are interacted with during analysis. If a glyph type is never clicked, its transition rules cannot be determined (e.g., g3 in this case).

### Execution Rules
1. Read cells in A→B→C→D→E→F→G→H→I order.
2. Apply all changes simultaneously using the original pre-click state.
3. Boundary checks: Do not flip cells outside the grid (e.g., bottom-row g1/g3 clicks only affect themselves).
4. Do not trigger chained clicks (e.g., flipping a cell that would cause another click).

### Strategic Workflows
- **Goal-Targeted Prioritization**: Click cells that directly align with the goal state first. For example, clicking `G` (which required 0 in the goal) when it was 1 achieved the objective in one step.
- **Repeated Clicks for Reversal**: Use double-clicks on the same cell to reverse its state if the glyph toggles the cell. This was successfully used on `B` to cycle 0→1→0 when intermediate steps were required.

### Handling Unobserved Glyphs
If a glyph was never clicked (e.g., g3 in this case), explicitly note that its rules remain unknown and cannot be assumed. For detailed glyph behavior examples, see [references/transition-rule-evidence.md](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Observed glyph behavior examples for P02
---

## Observed Glyph Rules

### g1 Behavior
- **Toggles self and below on 1** (e.g., F:1→0 in step 6)
- **Toggles self only on 0** (e.g., H:0→1 in step 3)

### g2 Behavior
- **Toggles self on 1** (e.g., E:1→0 in step 1)
- **No change on 0** in some cases (e.g., C:0→0 in step 4)

### g3 Behavior
- **Toggles self and right on 1** (e.g., B:1→0 in step 2)
- **Toggles right only on 0** (e.g., I:0→1 in step 5)

### Unobserved Cases
- **g3** in this instance has no recorded clicks; rules remain undefined until further observation.

