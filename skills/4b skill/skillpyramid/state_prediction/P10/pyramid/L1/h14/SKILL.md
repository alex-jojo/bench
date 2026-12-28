---
name: state-prediction-p10-h14
description: |
  When to use state-prediction-p10-h14.
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### Glyph g1
- **Rule**: When clicked, the cell is flipped (0 → 1 or 1 → 0). No other neighbors are affected.
- **Evidence**: 
  - Clicking A (g1) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking D (g1) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking H (g1) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking H (g1) when it was 1 → flipped to 0 (no neighbor changes).

### Glyph g3
- **Rule**: When clicked, the cell is flipped (0 → 1 or 1 → 0). No other neighbors are affected.
- **Evidence**:
  - Clicking A (g3) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking I (g3) when it was 0 → flipped to 1 (no neighbor changes).

### Glyph g2
- **Rule**: When clicked, the cell is flipped. If the right neighbor is 0, it becomes 1. If the right neighbor is 1, it remains 1.
- **Evidence**:
  - Clicking E (g2) when it was 1 → flipped to 0, and right neighbor F (0) → flipped to 1.
  - Clicking F (g2) when it was 1 → flipped to 0, and right neighbor I (1) → remained 1 (no flip).

## Application Procedure

1. **For g1 and g3**:
   - Clicking any cell with glyph g1 or g3 flips the cell itself. No other cells are affected.
   - Example: Clicking a g1 cell with value 0 → flips to 1. Clicking a g1 cell with value 1 → flips to 0.

2. **For g2**:
   - Clicking a g2 cell flips the cell itself.
   - If the right neighbor is 0, it becomes 1. If the right neighbor is 1, it remains 1.
   - Example: Clicking a g2 cell with value 1 and right neighbor 0 → cell flips to 0, right neighbor flips to 1.
   - Example: Clicking a g2 cell with value 1 and right neighbor 1 → cell flips to 0, right neighbor remains 1.

## Unresolved Cases
- The rule for g2 when the clicked cell is 0 is not fully determined by the provided trajectories. Further data would be needed to confirm behavior for g2 when clicked on 0.

## Workflow
[reuse skill: cell-flip-operation | when: glyph is clicked | provides: flip and neighbor effects]

## Verification
- Confirm the cell's value has flipped (0↔1).
- Verify neighbor changes match the glyph's defined rules.

## Constraints / Guardrails
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).
- Clip at board boundaries; ignore out-of-bounds neighbors.
- Use the original board state for all calculations.

## Output
- The clicked cell's value flipped (0↔1).
- Neighbor values updated according to the glyph's rules.
