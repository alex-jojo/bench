---
name: state-prediction-p04-h11
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g3 (Left Neighbor Flip)
**Rule**: Clicking a cell with glyph g3 flips the cell and its immediate left neighbor (same row, column-1). If the cell is in column 1 (no left neighbor), only the cell is flipped.

**Evidence**:
- **Step 1**: Clicking C (g3, value 0) flipped B (left neighbor) and C. Initial: `110111101` → After: `101111101`.
- **Step 2**: Clicking A (g3, value 1) flipped A (no left neighbor). Initial: `101111101` → After: `001111101`.
- **Step 3**: Clicking E (g3, value 1) flipped D (left neighbor) and E. Initial: `001111101` → After: `001001101`.

**Application**:
- For any g3 cell, flip itself and the cell to its immediate left (if within bounds). Apply changes simultaneously based on the original board state.

---

## Glyph g2 (Right Neighbor Flip)
**Rule**: Clicking a cell with glyph g2 flips the cell and its immediate right neighbor (same row, column+1). If the cell is in column 3 (no right neighbor), only the cell is flipped.

**Evidence**:
- **Step 4**: Clicking H (g2, value 0) flipped H and I (right neighbor). Initial: `001001101` → After: `001001110`.

**Application**:
- For any g2 cell, flip itself and the cell to its immediate right (if within bounds). Apply changes simultaneously based on the original board state.

**Uncertainty**:
- Only one observed example for g2. The rule is tentative and requires further validation.

---

## Glyph g1 (Self-Flip)
**Rule**: Clicking a cell with glyph g1 flips the cell itself.

**Evidence**:
- **Step 5**: Clicking I (g1, value 0) flipped I. Initial: `001001110` → After: `001001111`.

**Application**:
- For any g1 cell, flip the cell itself. Apply changes simultaneously based on the original board state.

**Uncertainty**:
- Only one observed example for g1. The rule is tentative and requires further validation.

---

## Summary
- **g3**: Confirmed rule based on multiple observations (left neighbor flip).
- **g2**: Tentative rule (right neighbor flip) based on one observation.
- **g1**: Tentative rule (self-flip) based on one observation.

**Unresolved Cases**:
- g2 and g1 rules require additional observations to confirm consistency across different cell values (0 vs. 1) and positions (e.g., edge cases).
