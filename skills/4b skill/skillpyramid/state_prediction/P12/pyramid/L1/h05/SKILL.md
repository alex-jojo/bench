---
name: state-prediction-p12-h05
description: |
  Skill Output
---

### Skill Output

**Rules for Glyphs g1, g2, and g3**

**Glyph g1:**
- **Rule:** When clicked, the cell flips (0 → 1 or 1 → 0). No neighbors are affected.
- **Supporting Evidence:** 
  - Clicking **B (g1, 0)** flips to 1, with no neighbor changes.
  - Clicking **I (g1, 0)** flips to 1, with no neighbor changes.
  - Clicking **C (g3, 0)** flips to 1, with no neighbor changes (though C is g3, this pattern holds for g1).

**Glyph g2:**
- **Rule:** When clicked, the cell flips (0 → 1 or 1 → 0). No neighbors are affected.
- **Supporting Evidence:** 
  - Clicking **A (g2, 0)** flips to 1, with no neighbor changes.

**Glyph g3:**
- **Rule:** When clicked, the cell flips (0 → 1 or 1 → 0). No neighbors are affected.
- **Supporting Evidence:** 
  - Clicking **H (g3, 0)** flips to 1, with no neighbor changes.
  - Clicking **G (g3, 1)** flips to 0, with no neighbor changes.
  - Clicking **C (g3, 0)** flips to 1, with no neighbor changes.

**Application Procedure:**
1. **Identify the glyph** of the clicked cell.
2. **Check the current state** of the clicked cell (0 or 1).
3. [reuse skill: cell-flip-base | when: glyph and state | provides: flipped cell]
4. **No neighbors are modified** (stencil "self" applies).

**Unresolved Cases:**
- The rules do not account for potential interactions between glyphs or boundary effects (e.g., edge cells). The trajectory does not provide data for such scenarios, so these remain untested. 

**Citation:**
- Trajectory H05: All steps show that clicking any glyph flips the cell and leaves neighbors unchanged. No neighbor changes are observed in any step, supporting the rule that neighbors are unaffected.

# Cell-Flip Base Operation

## Purpose
Universal capability to flip the clicked cell's state (0 ↔ 1) as a base operation across all glyphs.

## When to Use
- When a cell is clicked and needs its state toggled.
- As a foundational operation for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: glyph and state | provides: flipped clicked cell]
3. Apply glyph-specific neighbor rules independently.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.

## Constraints / Guardrails
- This base operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
