---
name: state-prediction-p02-h03
description: |
  Provisional Skill for Instance P02
---

# Provisional Skill for Instance P02

## Glyph g1 (Buttons A, F, H)
**Rule:**  
- Clicking a `g1` cell toggles its value:  
  - If the cell is **0**, it becomes **1** (no other changes).  
  - If the cell is **1**, it becomes **0**, and the **cell directly below** (same column, next row) is toggled **if in bounds**.  

**Evidence:**  
- **Step 2 (click A, 0 → 1):** A changed from 0 to 1, no other changes.  
- **Step 4 (click A, 1 → 0):** A changed from 1 to 0, and D (below A) toggled from 0 to 1.  
- **Step 6 (click H, 0 → 1):** H changed from 0 to 1, no other changes (no cell below H).  

**Unresolved Cases:**  
- No evidence for clicking a `g1` cell that is **1** in a position with no cell below (e.g., row 3).  

---

## Glyph g2 (Buttons C, D, E)
**Rule:**  
- Clicking a `g2` cell toggles its value (0 → 1 or 1 → 0).  
- **No effect on neighboring cells.**  

**Evidence:**  
- **Step 3 (click E, 1 → 0):** E changed from 1 to 0, no other changes.  
- **Step 7 (click C, 0 → 1):** C changed from 0 to 1, no other changes.  

**Unresolved Cases:**  
- No evidence for clicking a `g2` cell that is **1** in a position adjacent to other `g2` cells (e.g., clicking D or E when they are 1).  

---

## Glyph g3 (Buttons B, G, I)
**Rule:**  
- Clicking a `g3` cell toggles its value:  
  - If the cell is **1**, it becomes **0** (no other changes).  
  - If the cell is **0**, it becomes **1** (untested).  

**Evidence:**  
- **Step 1 (click G, 1 → 0):** G changed from 1 to 0, no other changes.  

**Unresolved Cases:**  
- No evidence for clicking a `g3` cell that is **0** (e.g., clicking B or I when they are 0).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1) before the click.  
3. [reuse skill: glyph-state-conditional-toggle | when: glyph-specific neighbor effects needed | provides: conditional neighbor toggles based on pre-click value]  
4. **Clip changes at board boundaries** (e.g., no cell below row 3).  
5. **Apply all changes simultaneously** using the original board state.  

**Note:** Rules apply independently of the goal or remaining clicks. Unresolved cases (e.g., `g3` on 0, `g1` on row 3) require further testing.
