---
name: state-prediction-p01-h03
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with Cell Toggle Reuse
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: When clicked, if the cell's value is **0**, apply the cell toggle rule.  
**Evidence**:  
- Clicking **A (g1, value 0)** toggled **A** from 0 → 1 (step 2).  
- No other changes occurred, suggesting no adjacent toggling.  
**Unresolved**: If g1 is clicked when it's **1**, the rule is not observed.  

---

## Glyph g2
**Rule**: When clicked, if the cell's value is **0**, apply the cell toggle rule.  
**Evidence**:  
- Clicking **E (g2, value 0)** toggled **E** from 0 → 1 (step 4).  
- No other changes occurred, suggesting no adjacent toggling.  
**Unresolved**: If g2 is clicked when it's **1**, the rule is not observed.  

---

## Glyph g3
**Rule**: When clicked, if the cell's value is **1**, toggle **itself** and the **cell to the left**.  
**Evidence**:  
- Clicking **D (g3, value 1)** toggled **D** from 1 → 0 (step 1). No left cell exists, so only D changed.  
- Clicking **C (g3, value 1)** toggled **C** from 1 → 0 and **B** from 1 → 0 (step 3).  
**Unresolved**: If g3 is clicked when it's **0**, the rule is not observed.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check its value before the click** (0 or 1).  
3. **Apply the rule**:  
   - For **g1** or **g2** (value 0):  
     [reuse skill: cell-toggle-rule | when: value is 0 | provides: self-toggle]  
   - For **g3** (value 1): Toggle **itself** and the **cell to the left** (if it exists).  
4. **Clip at boundaries** (e.g., no left cell for column 1).  
5. **Simultaneously update all cells** using the original board state.  

## Uncertainties
- Rules for **g1/g2 when value is 1** and **g3 when value is 0** remain untested.  
- No evidence confirms whether adjacent cells are toggled for other scenarios.
