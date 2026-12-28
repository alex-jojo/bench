---
name: state-prediction-p10-h10
description: |
  When to use state-prediction-p10-h10.
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### g1
- **Rule**: When clicked, if the cell is **1**, it becomes **0**; if the cell is **0**, it becomes **1**.
- **Evidence**: 
  - Clicking **B** (g1, initial state 1) → becomes 0.
  - Clicking **H** (g1, initial state 0) → becomes 1.
- **Applicability**: Applies to all cells with glyph g1, regardless of their original state.

### g2
- **Rule**: When clicked, if the cell is **1**, it becomes **0**; if the cell is **0**, it becomes **1**.
- **Evidence**: 
  - Clicking **F** (g2, initial state 1) → becomes 0.
- **Applicability**: Applies to all cells with glyph g2, regardless of their original state.

### g3
- **Rule**: When clicked, if the cell is **0**, it becomes **1**; if the cell is **1**, it becomes **0**.
- **Evidence**: 
  - Clicking **A** (g3, initial state 0) → becomes 1.
- **Applicability**: Applies to all cells with glyph g3, regardless of their original state.

## Unresolved Cases
- The rules for g1 and g2 are identical, which may indicate a design inconsistency in the environment. However, the given trajectory does not provide enough data to distinguish between alternative rules for these glyphs.
- The rule for g3 is based on a single observation (clicking A), which may not generalize to all cells with glyph g3.

## Application Procedure
1. **Identify the glyph** of the clicked button.
2. **Check the cell's original value** (0 or 1).
3. **Apply the rule**:
   - For **g1** or **g2**: Flip the cell (0 ↔ 1).
   - For **g3**: Flip the cell (0 ↔ 1).
4. **Apply changes simultaneously** to the clicked cell and its neighbors based on the original board state, using the neighbor_table_00_01_10_11 for stencil-defined neighbors.

## Cited Trajectory
- **Trajectory ID**: H10
- **Observations**: 
  - Clicking g1 (B, H) flips the cell regardless of its original state.
  - Clicking g2 (F) flips the cell regardless of its original state.
  - Clicking g3 (A) flips the cell regardless of its original state.

# Workflow
[reuse skill: cell-flip-operation | when: glyph is clicked | provides: cell flip and neighbor effects]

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
