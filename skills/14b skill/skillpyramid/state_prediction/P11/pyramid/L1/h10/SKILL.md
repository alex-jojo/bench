---
name: state-prediction-p11-h10
description: |
  Skill for Instance P11
---

# Skill for Instance P11

## Purpose
Provide glyph-specific state prediction rules for Instance P11, delegating core cell toggling to a shared atomic operation.

## When to Use
When executing state transitions for Instance P11 based on glyph-specific rules, particularly when toggling cell values or affecting neighbors.

## Inputs / Expected Context
- A 3x3 grid with cells labeled 0 or 1 (A-I)
- A clicked cell identified by its position (A-I)
- Glyph-specific rules for neighbor interactions

## Workflow
1. Identify the clicked cell's glyph and current value.
2. [reuse skill: cell-toggle-self | when: glyph clicked | provides: toggle cell value]
3. Apply glyph-specific neighbor interaction rules (if any) using original board state values.
4. Update the board state with all changes applied simultaneously.

## Verification
- Confirm the clicked cell's value has been toggled (0↔1) via the shared operation.
- Verify neighbor changes match glyph-specific rules (e.g., g2 affects E when clicked cell is 0).

## Constraints / Guardrails
- Neighbor interaction rules are glyph-specific and not handled by the shared operation.
- Assumes simultaneous updates using original values before any changes.
- Does not handle chained clicks or boundary clipping beyond the board's 3x3 grid.

## Output
Board state with updated cell values based on glyph rules, including self-toggle via shared operation and any neighbor interactions.
