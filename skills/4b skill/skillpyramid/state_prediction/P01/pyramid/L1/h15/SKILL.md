---
name: state-prediction-p01-h15
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1 Rules**
- **Clicked cell is 0**: Flip to 1, no neighbors are changed.
- **Clicked cell is 1**: Flip to 0. **Right neighbor** is flipped if it is 1. **Down neighbor** remains unchanged if it is 1.

**Supporting Evidence**:
- **Step 1**: Clicking A (g1, value 1) flipped A to 0. Right neighbor B (1) flipped to 0; down neighbor D (1) remained 1.
- **Step 3**: Clicking H (g1, value 0) flipped H to 1. No neighbors changed.

**Application Procedure**:
1. [reuse skill: flip-cell | when: clicked cell is g1 | provides: flip and neighbor modifications]
2. Verify the clicked cell's value and neighbor updates match expected outcomes.

---

# Flip Cell

## Purpose
Flips the clicked cell's value (0↔1) and applies neighbor modifications based on the glyph and the cell's original state.

## When to Use
- When a cell is clicked and needs to be toggled.
- When the glyph and cell state determine neighbor interactions.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's original value** (0 or 1).
3. **Flip the clicked cell** (0 → 1 or 1 → 0).
4. **Apply neighbor modifications** based on the glyph and the original values of the clicked cell and its neighbors:
   - **g1**: No neighbors affected unless specified by a stencil.
   - **g2**: Right and down neighbors modified based on their original values.
   - **g3**: Up and left neighbors modified based on their original values.
5. **Update the board** simultaneously using the original state before the click.

## Verification
- Confirm the clicked cell's value has flipped.
- Verify neighbor values match the neighbor_table_00_01_10_11 based on the clicked cell's original value and neighbor's original value.

## Constraints / Guardrails
- Only apply neighbor modifications as defined by the glyph and cell state.
- Clip at board boundaries; ignore cells outside the board.
- Do not chain clicks; apply all changes simultaneously.

## Output
- The clicked cell's value flipped (0↔1).
- Neighboring cells updated according to the glyph-specific rules.
