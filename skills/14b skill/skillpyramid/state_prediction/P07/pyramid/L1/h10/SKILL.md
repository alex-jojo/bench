---
name: state-prediction-p07-h10
description: |
  Provisional Skill for Instance P07
---

# Provisional Skill for Instance P07

## Purpose
Apply glyph-specific toggle rules for Instance P07, reusing a shared self-toggle operation for g1, g2, and g3 when applicable.

## When to Use
When executing a click on a cell in Instance P07's 3x3 grid, following glyph-specific rules for g1, g2, and g3.

## Inputs / Expected Context
- Current board state (cells A-I with values 0/1)
- Clicked cell's glyph (g1, g2, or g3)
- Clicked cell's value (0 or 1)

## Workflow
### Glyph g1
**Evidence:**  
- Clicking **C** (g1, value 0) toggled **C** (0→1).  
- Clicking **G** (g1, value 0) toggled **G** (0→1).  

**Rule:**  
When a **g1** cell is clicked and its value is **0**, it toggles **itself**. The effect of clicking a **g1** cell with value **1** is **untested** in this trajectory.  

**Application:**  
[reuse skill: cell-self-toggle | when: g1 cell clicked with value 0 | provides: toggle self]
- If the clicked cell is **0**, delegate to [reuse skill: cell-self-toggle] to toggle it.  
- If the clicked cell is **1**, **no evidence** is available to determine the effect.  

### Glyph g2  
**Evidence:**  
- Clicking **A** (g2, value 1) toggled **A** (1→0).  
- Clicking **H** (g2, value 1) toggled **H** (1→0).  

**Rule:**  
When a **g2** cell is clicked, it always toggles **itself**, **regardless of its value** (0 or 1).  

**Application:**  
[reuse skill: cell-self-toggle | when: g2 cell clicked | provides: toggle self]
- Delegate to [reuse skill: cell-self-toggle] to toggle the clicked cell **only**.  

### Glyph g3  
**Evidence:**  
- Clicking **B** (g3, value 1) toggled **B** (1→0) and **A** (0→1).  
- Clicking **D** (g3, value 0) toggled **D** (0→1).  

**Rule:**  
When a **g3** cell is clicked:  
- If its value is **1**, toggle **itself** and its **left neighbor** (if within bounds).  
- If its value is **0**, toggle **itself only**.  

**Application:**  
- Check the clicked cell’s value before the click.  
- If **1**, toggle itself and the **left neighbor** (clip at board boundaries).  
- If **0**, [reuse skill: cell-self-toggle | when: g3 cell clicked with value 0 | provides: toggle self].  

## Verification
- For **g1** and **g2** clicks, confirm only the clicked cell's value has changed.  
- For **g3** clicks, verify toggling matches the rule (self + left neighbor if value is 1).  

## Constraints / Guardrails
- **g1** when clicked with value **1** (no evidence).  
- **g3** when clicked with value **1** in positions where the left neighbor is out of bounds (e.g., column 1).  
- [reuse skill: cell-self-toggle] assumes no glyph-specific behavior beyond value inversion.  

## Output
Board state updated according to glyph-specific rules, with self-toggle operations delegated to [reuse skill: cell-self-toggle] where applicable.
