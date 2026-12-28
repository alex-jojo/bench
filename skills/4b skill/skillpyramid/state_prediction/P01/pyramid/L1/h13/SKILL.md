---
name: state-prediction-p01-h13
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

- **g1**: Clicking a cell with glyph `g1` flips its state (0 becomes 1, 1 becomes 0). This applies regardless of the cell's original state.  
- **g2**: Clicking a cell with glyph `g2` flips its state (0 becomes 1, 1 becomes 0). This applies regardless of the cell's original state.  
- **g3**: Clicking a cell with glyph `g3` flips its state (0 becomes 1, 1 becomes 0). This applies regardless of the cell's original state.  

**Applicability and Uncertainties:**

- **g1, g2, g3**: All glyphs follow the same rule: clicking a cell flips its state. This is supported by the trajectory steps, where every click on any glyph results in a state flip.  
- **Unresolved Cases**: The problem states that rules may differ for the same glyph based on the cell's state, but the provided trajectory does not include cases where a glyph's effect depends on the cell's original state (e.g., g3 clicked on 0 affecting neighbors). Thus, the observed behavior cannot confirm or refute such nuanced rules.  

**Application Procedure:**

1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
[reuse skill: flip-cell | when: cell clicked | provides: flipped cell and neighbor updates]

**Evidence from Trajectory (H13):**  
- Clicking `E` (g2, 0) → flips to 1.  
- Clicking `I` (g1, 1) → flips to 0.  
- Clicking `B` (g3, 0) → flips to 1.  
- Clicking `D` (g3, 1) → flips to 0.  
- All clicks result in a single-cell flip, consistent with the above rules.  

**Unverified Assumptions:**  
- The rules for g1, g2, and g3 are identical in this instance.  
- No neighbor effects are observed in the trajectory, so rules involving neighbor interactions are not confirmed.  

**Terminal Reward:**  
- A recorded attempt earns a reward of 1 if the final board matches the goal (`001001111`). The trajectory's final state (`110010011`) does not match the goal, resulting in a reward of 0.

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
[reuse skill: flip-cell | when: cell clicked | provides: flipped cell and neighbor updates]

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
