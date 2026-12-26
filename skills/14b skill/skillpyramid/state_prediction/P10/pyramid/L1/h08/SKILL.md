---
name: state-prediction-p10-h08
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Purpose
Provide rules for toggling cell values and neighbor interactions for glyphs g1, g2, and g3 on Instance P10.

## When to Use
When executing clicks on cells with glyphs g1, g2, or g3 for Instance P10, following the board's transition rules.

## Inputs / Expected Context
- A 3x3 board with cells labeled 0 or 1.
- A clicked cell identified by its position (row, column) and glyph type (g1, g2, g3).
- Pre-click board state to determine original values.

## Workflow
### Glyph g1
- When a g1 cell is clicked:
  1. Toggle the clicked cell using the shared atomic operation:
     ```text
     [reuse skill: toggle-clicked-cell-value | when: g1 clicked | provides: toggle cell value only]
     ```
  2. No neighbor effects occur.

### Glyph g2
- When a g2 cell is clicked:
  1. Toggle the clicked cell using the shared atomic operation:
     ```text
     [reuse skill: toggle-clicked-cell-value | when: g2 clicked | provides: toggle cell value only]
     ```
  2. No neighbor effects occur. (Rule inferred from single observation; further validation needed.)

### Glyph g3
- When a g3 cell is clicked:
  1. Check its original value before the click.
  2. If the original value is **0**:
     a. Toggle the clicked cell using the shared atomic operation:
        ```text
        [reuse skill: toggle-clicked-cell-value | when: g3 clicked (value 0) | provides: toggle cell value only]
        ```
     b. Flip the **left neighbor** (if within bounds).
  3. If the original value is **1**:
     a. Toggle the clicked cell using the shared atomic operation:
        ```text
        [reuse skill: toggle-clicked-cell-value | when: g3 clicked (value 1) | provides: toggle cell value only]
        ```
  4. Apply changes simultaneously using the original board state.

## Verification
- For g1 and g2: Confirm only the clicked cell's value changed; no neighbor modifications.
- For g3:
  - If original value was 0: Verify self and left neighbor flipped.
  - If original value was 1: Confirm only self flipped.

## Constraints / Guardrails
- g2's rule is based on limited data (single observation).
- g3's behavior depends on original value; edge cases (e.g., column 1) require further testing.
- Neighbor interactions are only applied for g3 when original value is 0.

## Output
- Updated board state with toggled cells per glyph-specific rules.
- No unintended neighbor modifications for g1, g2, or g3 (except g3's 0-case).
