---
name: state-prediction-p12-glyph-rules
description: |
  Unified glyph transition rules for g1, g2, and g3 with state-dependent toggling and boundary clipping
---

# Glyph Transition Rules for g1, g2, and g3

## Purpose
Define state-dependent toggle behaviors for glyphs g1, g2, and g3, applying simultaneous updates with boundary clipping.

## When to Use
When predicting board state changes after clicking a cell with a known glyph (g1, g2, or g3).

## Inputs / Expected Context
- Board state (0/1 values for cells A-I)
- Glyph type of the clicked cell (g1, g2, or g3)
- Cell position (A-I)

## Workflow
1. **Identify glyph** of clicked cell.
2. **Check its state** (0 or 1) before the click.
3. **Apply glyph-specific rules**:
   - **g1**:
     - *0*: Toggle itself and the cell **below** (if exists).
     - *1*: Toggle itself and the cell **right** (if exists).
   - **g2**:
     - *0*: Toggle itself and the cell **above** (if exists).
     - *1*: Toggle itself only.
   - **g3**:
     - *0*: Toggle itself only.
     - *1*: Toggle itself and the cell **left** (if exists).
4. **Clip at boundaries** (ignore non-existent neighbors).
5. **Apply all changes simultaneously** using the original board state.

## Verification
- Confirm toggles match observed outcomes in trajectory data (e.g., B→1, E→0 for g1).
- Validate boundary behavior (e.g., no left cell for B).

## Constraints / Guardrails
- **No chained clicks**: Only one click per step.
- **No diagonal interactions**: Only up/down/left/right neighbors.
- **Unresolved cases**: g2/3 behavior for state 1 and edge cases may vary.

## Output
Predicted board state after applying glyph-specific toggles based on pre-click state.
