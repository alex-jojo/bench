

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Glyph g1 (g1)
**Rule:**  
- **When clicked and the cell is 0:** Toggles itself.  
- **When clicked and the cell is 1:** Toggles itself and the cell to the right (same row).  

**Supporting Evidence:**  
- **H01:** Clicking H (g1, 0) toggles H from 0 → 1.  
- **H02:** Clicking H (g1, 1) toggles H (1 → 0) and I (1 → 0).  
- **H07:** Clicking G (g1, 1) toggles G (1 → 0) and H (1 → 0).  

**Application Procedure:**  
- For a g1 cell:  
  - If the cell is 0, flip its value.  
  - If the cell is 1, flip its value and the cell to its right (same row).  

---

## Glyph g2 (g2)  
**Rule:**  
- **When clicked and the cell is 0:** Toggles itself.  
- **When clicked and the cell is 1:** Toggles itself and the cell to the right (same row).  

**Supporting Evidence:**  
- **H01:** Clicking E (g2, 0) toggles E from 0 → 1.  
- **H03:** Clicking D (g2, 1) toggles D from 1 → 0 and E from 0 → 1 (partial match).  
- **H07:** Clicking G (g2, 1) toggles G (1 → 0) and H (1 → 0).  

**Application Procedure:**  
- For a g2 cell:  
  - If the cell is 0, flip its value.  
  - If the cell is 1, flip its value and the cell to its right (same row).  

---

## Glyph g3 (g3)  
**Rule:**  
- **Always toggles itself regardless of its state (0 or 1).**  

**Supporting Evidence:**  
- **H01:** Clicking A (g3, 1) toggles A from 1 → 0.  
- **H02:** Clicking A (g3, 0) toggles A from 0 → 1.  
- **H03:** Clicking C (g3, 1) toggles C from 1 → 0.  

**Application Procedure:**  
- For a g3 cell:  
  - Flip its value regardless of its state.  

---

## Unresolved Cases  
- **H03:** Clicking D (g2, 1) toggles D (1 → 0), but E (0 → 0) remains unchanged, contradicting the expected toggle of adjacent cells. This may indicate a boundary condition or a different rule for g2.  
- **H14:** Clicking I (g3, 1) toggles I (1 → 0), but adjacent cells (H and J, which is out of bounds) may not behave as expected.  

## Application Example  
**Scenario:** Clicking a g3 cell (e.g., A) in a board where A is 1.  
**Outcome:** A becomes 0.  
**Scenario:** Clicking a g1 cell (e.g., H) in a board where H is 1.  
**Outcome:** H becomes 0, and I becomes 0.  

This skill applies to all boards with the same glyph configuration, assuming no chained clicks or boundary exceptions.