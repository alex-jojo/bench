---
name: state-prediction-p06-h17
description: |
  Skill for Instance P06 using cell flipping with glyph-value neighbor interaction via shared operation
---

### Skill for Instance P06

#### **Purpose**
Apply cell flipping with glyph-value-based neighbor interactions by reusing the shared operation from `cell-flipping-with-glyph-value-neighbor-interaction`.

#### **When to Use**
- When interacting with cells in Instance P06.
- When glyph-specific flipping rules are required.

#### **Inputs / Expected Context**
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.

#### **Workflow**
1. **Delegate to Shared Operation**:
   ```text
   [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph and value known | provides: flip with neighbor interaction]
   ```

#### **Verification**
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate neighbor interactions match glyph-specific rules (handled by shared skill).

#### **Constraints / Guardrails**
- Relies on `cell-flipping-with-glyph-value-neighbor-interaction` for core logic.
- Requires valid glyph and value inputs.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

#### **Output**
- Updated board state with cell and neighbor modifications per glyph-value rules (via shared operation).
