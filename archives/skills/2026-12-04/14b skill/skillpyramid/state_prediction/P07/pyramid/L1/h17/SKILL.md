---
name: state-prediction-p07-h17
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Purpose
Apply glyph-specific toggle rules for Instance P07, reusing a shared self-toggle operation for g1 and g2.

## When to Use
When executing a click on a cell in Instance P07's 3x3 grid, following glyph-specific rules for g1, g2, and g3.

## Inputs / Expected Context
- Current board state (cells A-I with values 0/1)
- Clicked cell's glyph (g1, g2, or g3)
- Clicked cell's value (0 or 1)

## Workflow
### Glyph g1
**Evidence:**  
- Clicking **C** (g1, value 1) toggled it to 0.  
- Clicking **C** (g1, value 0) toggled it to 1.  

**Rule:**  
Clicking a **g1** cell toggles its value (0 ↔ 1).  

**Application:**  
[reuse skill: cell-self-toggle | when: clicked cell is g1 | provides: toggle cell's value]

---

### Glyph g2
**Evidence:**  
- Clicking **A** (g2, value 0) toggled it to 1.  
- Clicking **H** (g2, value 0) toggled it to 1.  
- Clicking **F** (g2, value 1) toggled it to 0.  

**Rule:**  
Clicking a **g2** cell toggles its value (0 ↔ 1).  

**Application:**  
[reuse skill: cell-self-toggle | when: clicked cell is g2 | provides: toggle cell's value]

---

### Glyph g3
**Evidence:**  
- Clicking **E** (g3, value 1) toggled **E** and **D** (left neighbor).  
- Clicking **D** (g3, value 1) toggled **D** (no left neighbor).  

**Rule:**  
When a **g3** cell is clicked:  
- If its value is **1**, toggle **itself** and the cell to its **left** (if within bounds).  
- If its value is **0**, the effect is **untested**.  

**Application:**  
When a **g3** cell is clicked:  
- If its value is **1**, [reuse skill: cell-self-toggle | when: g3 cell is 1 | provides: toggle cell's value], then toggle the cell to its **left** (if within bounds).  
- If its value is **0**, the effect is **unknown** (no observations in this trajectory).  

---

## Verification
- For **g1** and **g2** clicks, confirm only the clicked cell's value has changed.  
- For **g3** clicks, verify toggling matches the rule (self + left neighbor if value is 1).  

## Constraints / Guardrails
- **g1** when clicked with value **1** (no evidence).  
- **g3** when clicked with value **1** in positions where the left neighbor is out of bounds (e.g., column 1).  
- [reuse skill: cell-self-toggle] assumes no glyph-specific behavior beyond value inversion.  

## Output
Board state updated according to glyph-specific rules, with self-toggle operations delegated to [reuse skill: cell-self-toggle] where applicable.
