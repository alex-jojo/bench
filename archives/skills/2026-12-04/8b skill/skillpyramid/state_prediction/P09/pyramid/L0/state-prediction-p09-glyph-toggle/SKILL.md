---
name: state-prediction-p09-glyph-toggle
description: |
  Unified glyph-specific toggle rules for g1, g2, g3 with state-based adjacency logic and boundary handling
---

# Glyph-Specific Toggle Rules

## Purpose
Define state-dependent toggle mechanics for glyphs g1, g2, g3 with adjacency patterns and boundary constraints.

## When to Use
When interacting with a 3x3 board containing glyphs g1, g2, or g3. Applies to all cell states (0 or 1) and respects board boundaries.

## Inputs / Expected Context
- 3x3 board state (ABCDEFGHI)
- Glyph type (g1/g2/g3) of the clicked cell
- Cell value (0 or 1) before the click

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check State**: Note the cell's value (0 or 1) before the click.
3. **Apply Glyph Rule**:
   - **g1**:
     - If value is 0: Toggle itself, right, and down (if within bounds).
     - If value is 1: Toggle itself, left, and up (if within bounds).
   - **g2**:
     - If value is 0: Toggle itself and left neighbor (if within bounds).
     - If value is 1: Toggle itself and down neighbor (if within bounds).
   - **g3**:
     - If value is 0: Toggle itself.
     - If value is 1: Toggle itself and right neighbor (if within bounds).
4. **Simultaneous Update**: Apply all changes based on the original board state.
5. **Boundary Handling**: Ignore non-existent neighbors (e.g., no left neighbor for column 1).

## Verification
- Confirm toggles match observed patterns in trajectory H01-H20.
- Validate boundary behavior (e.g., corner cells toggle fewer neighbors).

## Constraints / Guardrails
- Rules apply only to the clicked cell and its defined neighbors.
- No cascading effects from chained clicks.
- Unresolved cases (e.g., g1 diagonal toggles) remain speculative.

## Output
- Updated board state with toggled cells based on glyph-specific rules.
