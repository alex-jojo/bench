---
name: state-prediction-p05-h08
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with g2 toggle reuse
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, g3 with reusable g2 toggle operation.

## When to Use
- Clicking any cell with glyph g1, g2, or g3.
- Requires knowing the clicked cell's state (0 or 1) before the click.

## Inputs / Expected Context
- Clicked cell identifier (A-I) and its state (0 or 1) before the click.
- Board layout for boundary checks.

## Workflow
1. Identify the clicked cell's glyph (g1, g2, or g3).
2. Check its value (before click) for state-dependent rules.
3. **For g1:**
   - Toggle itself.
   - If value is 0, toggle the cell to the left (if exists).
4. **For g2:**
   - [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell | provides: toggle g2 cell]
   - If original value was 0, toggle the cell two positions to the right (if exists).
5. **For g3:**
   - Toggle itself.
   - If value is 1, toggle the cell to the right (if exists).
6. Apply all changes simultaneously using the original board state.

## Verification
- Confirm g1 toggles follow left/right rules based on original state.
- Confirm g2 toggles use the shared g2-toggle skill with additional right-side toggle for 0 state.
- Confirm g3 toggles follow right-side rules based on original state.
- Ensure no unintended side effects from reused operations.

## Constraints / Guardrails
- Only applicable to glyphs g1, g2, g3.
- Boundary clipping enforced for all directions.
- No chained interactions or delayed effects.
- Reuse of g2-toggle skill must occur before additional g2 rules.

## Output
- Updated board state with applied transition rules.
