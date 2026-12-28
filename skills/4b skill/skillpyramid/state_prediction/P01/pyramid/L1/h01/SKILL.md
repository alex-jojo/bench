---
name: state-prediction-p01-h01
description: |
  Skill Output
---

### Skill Output

**Rules for Glyphs g1, g2, and g3:**

**g1:**
- **Rule:** Clicking a `g1` cell flips its state (0→1 or 1→0). Neighbors are unchanged.  
- **Supporting Evidence:**  
  - Clicking `H` (g1, 0) flips it to 1, with neighbors `E`, `G`, and `I` remaining unchanged.  
  - Clicking `A` (g1, 1) flips it to 0, with neighbors `B` and `D` unchanged.  
  - Clicking `E` (g2, 0) flips it to 1, with neighbors `B`, `D`, `F`, and `H` unchanged.  

**g2:**
- **Rule:** Clicking a `g2` cell flips its state. Neighbors are unchanged.  
- **Supporting Evidence:**  
  - Clicking `E` (g2, 0) flips it to 1, with neighbors `B`, `D`, `F`, and `H` unchanged.  

**g3:**
- **Rule:** Clicking a `g3` cell flips its state. Neighbors are unchanged.  
- **Supporting Evidence:**  
  - Clicking `D` (g3, 1) flips it to 0, with neighbors `A`, `G`, and `E` unchanged.  
  - Clicking `B` (g3, 1) flips it to 0, with neighbors `A`, `C`, and `E` unchanged.  

**Application Procedure:**
1. **Identify the glyph** of the clicked cell (e.g., `g1`, `g2`, `g3`).  
2. **Flip the clicked cell** using [reuse skill: flip-cell | when: cell clicked | provides: state flip and neighbor updates].  
3. **Apply the rule simultaneously** to all cells in the board, using the original state before the click.  

**Unresolved Cases:**
- The trajectory does not provide examples where a `g1`, `g2`, or `g3` cell is clicked when it is 0 and its neighbors are 0 or 1 in a way that would require different neighbor behavior. Thus, the rules inferred here may not account for all possible scenarios, but they are consistent with the observed transitions.  

**Citations:**
- Trajectory ID: `H01`  
- Observations: All steps show that clicking a cell flips its state, with no changes to neighbors.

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
3. **[reuse skill: flip-cell | when: cell clicked | provides: state flip and neighbor updates]**.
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
