---
name: state-prediction-p01-h01
description: |
  Skill for Instance P01
---

# Skill for Instance P01

## Glyph g1
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1) regardless of its original state. No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicking H (g1, 0) flipped it to 1 (no other changes).  
- **Step 2:** Clicking A (g1, 1) flipped it to 0 (no other changes).  
**Application:** When a g1 cell is clicked, toggle its value alone.  

---

## Glyph g2  
**Rule:** Clicking a g2 cell with value 0 toggles it to 1. The effect when the cell is 1 is untested.  
**Evidence:**  
- **Step 3:** Clicking E (g2, 0) flipped it to 1 (no other changes).  
**Application:** If a g2 cell is 0 when clicked, flip it to 1. No changes to neighbors. For cells with value 1, the effect is unknown based on available data.  

---

## Glyph g3  
**Rule:** Clicking a g3 cell with value 1 toggles it to 0 and also toggles its immediate left neighbor (if within bounds). The effect when the cell is 0 is untested.  
**Evidence:**  
- **Step 4:** Clicking D (g3, 1) flipped it to 0 (no left neighbor to affect).  
- **Step 5:** Clicking B (g3, 1) flipped it to 0 and its left neighbor A (0 → 1).  
**Application:** When a g3 cell is clicked and is 1, flip the cell and its left neighbor (if exists). For cells with value 0, the effect is unknown.  

---

## Unresolved Cases  
- **g2 (0):** No observations of g2 cells being clicked when they are 0.  
- **g3 (0):** No observations of g3 cells being clicked when they are 0.  
- **g2 (1):** No observations of g2 cells being clicked when they are 1.  

The rules for glyphs **g2** and **g3** when clicked on 0 are untested. The rule for **g2** when clicked on 1 is also untested. These cases require further observation to confirm.
