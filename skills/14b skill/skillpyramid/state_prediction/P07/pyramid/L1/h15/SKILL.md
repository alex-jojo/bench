---
name: state-prediction-p07-h15
description: |
  Provisional Skill for Instance P07
---

# Provisional Skill for Instance P07

## Glyph g1
**Evidence:** No recorded clicks on buttons with glyph g1 (C, G, I) in trajectory H15.  
**Rule Status:** **Unresolved**.  
**Application:** Cannot determine transition rules from available data. Further observations required.

---

## Glyph g2
**Evidence:**  
- **Step 3:** Clicking H (g2, value 1) toggled only H (from 1 → 0).  
- **Step 4:** Clicking F (g2, value 0) toggled only F (from 0 → 1).  

**Rule:**  
[reuse skill: cell-self-toggle | when: clicking a g2 button | provides: toggle the clicked cell's value (0↔1) without affecting neighbors]  

**Application:**  
- For any click on a g2 button, delegate to [reuse skill: cell-self-toggle | when: clicking a g2 button | provides: toggle the clicked cell's value (0↔1) without affecting neighbors].  
- This operation flips the clicked cell's value (0 → 1 or 1 → 0) and leaves all other cells unchanged.  

---

## Glyph g3
**Evidence:**  
- **Step 1:** Clicking E (g3, value 1) toggled E (1 → 0) and D (0 → 1).  
- **Step 2:** Clicking D (g3, value 1) toggled D (1 → 0) (no left cell exists for D).  
- **Step 5:** Clicking B (g3, value 0) toggled B (0 → 1) and A (0 → 1).  
- **Step 6:** Clicking E (g3, value 0) toggled E (0 → 1) and D (0 → 1).  

**Rule:**  
When a **g3** button is clicked, **toggle itself and the cell to its left** (if that cell exists).  
**Application:**  
- For any click on a g3 button:  
  - Toggle the clicked cell.  
  - If the clicked cell has a cell to its left (e.g., column 2 or 3), toggle that left cell as well.  
- **Example:**  
  - Clicking E (column 2) toggles E and D.  
  - Clicking D (column 1) toggles D only (no left cell).  

---

## Unresolved Cases
- **g1** rules cannot be inferred from the provided trajectory.  
- **g3** behavior is consistent across observed clicks (regardless of the clicked cell's initial value), but further testing is needed to confirm if this holds universally.  

**Note:** This skill applies to the given instance and may require adjustment for other boards.
