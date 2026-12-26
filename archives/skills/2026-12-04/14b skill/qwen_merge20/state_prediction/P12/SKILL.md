

# Synthesized Skill for Instance P12

## **Glyph Transition Rules**

### **Glyph g1 (Buttons: B, F, I)**
- **Rule:**  
  - **If the clicked cell is 0:** Toggle **itself** and the **cell directly below** (if within bounds).  
  - **If the clicked cell is 1:** Toggle **itself** and the **cell to the right** (if within bounds).  
- **Evidence:**  
  - Multiple sources (H04, H15, H17, H19, H20) confirm toggling the cell and its neighbor (below for 0, right for 1).  
  - H01 notes a row-1-specific effect (cell below-right), but this is inconsistent with other observations and likely an edge-case anomaly.  
- **Application:**  
  1. Check the clicked cell's value before the click.  
  2. If **0**, toggle the cell and the cell directly below (clip at board boundaries).  
  3. If **1**, toggle the cell and the cell to the right (clip at board boundaries).  
- **Unresolved:**  
  - No evidence for g1 behavior when clicking a **1** in the bottom row (no right neighbor) or row 1 (no below-right neighbor).  

---

### **Glyph g2 (Buttons: A, D, E)**
- **Rule:**  
  - **If the clicked cell is 0:** Toggle **itself** and the **cell to the right** (if within bounds).  
  - **If the clicked cell is 1:** Toggle **itself** and the **cell above** (if within bounds).  
- **Evidence:**  
  - H04 and H12 confirm that clicking g2 **0** toggles right, and **1** toggles above.  
  - H19 and H20 contradict this (e.g., clicking g2 **0** toggles above, **1** toggles left or has no effect).  
- **Application:**  
  1. Check the clicked cell's value before the click.  
  2. If **0**, toggle the cell and the cell to the right (clip at board boundaries).  
  3. If **1**, toggle the cell and the cell above (clip at board boundaries).  
- **Unresolved:**  
  - Inconsistent evidence for g2 **0** toggling right (H04) vs. above (H19).  
  - No evidence for g2 **1** toggling left or no effect.  

---

### **Glyph g3 (Buttons: C, G, H)**
- **Rule:**  
  - **Always toggle the clicked cell itself**, regardless of its value (0 or 1).  
- **Evidence:**  
  - H05, H13, H18, and H20 confirm that clicking g3 toggles only itself.  
- **Application:**  
  1. Toggle the clicked cell's value (0 ↔ 1).  
  2. No neighboring cells are affected.  
- **Unresolved:**  
  - No evidence for g3 behavior when clicking a **1** (all observations are for 0s).  

---

## **Application Procedure**

1. **Identify the clicked cell's glyph (g1, g2, or g3) and its value (0 or 1) before the click.**  
2. **Apply the corresponding rule for the glyph and value:**  
   - **g1:**  
     - 0 → Toggle cell and cell below.  
     - 1 → Toggle cell and cell to the right.  
   - **g2:**  
     - 0 → Toggle cell and cell to the right.  
     - 1 → Toggle cell and cell above.  
   - **g3:**  
     - Always toggle cell only.  
3. **Clip changes at board boundaries** (e.g., no wrap-around).  
4. **Apply all changes simultaneously** using the original board state.  
5. **Do not trigger chained clicks** (e.g., toggling a neighbor does not trigger further actions).  

---

## **Unresolved Cases**

- **g1 (1):** Behavior when clicking a **1** in the bottom row (no right neighbor) or row 1 (no below-right neighbor).  
- **g2 (0/1):** Inconsistent evidence for toggling **right** (H04) vs. **above** (H19) when **0**, and **above** (H04) vs. **left**/no effect (H19) when **1**.  
- **g3 (1):** No evidence for behavior when clicking a **1**.  

---

## **Notes**

- Rules apply **independently** of the goal or remaining clicks.  
- All changes are **applied simultaneously** using the original board state.  
- **Terminal reward** is determined only by the final state matching the goal, not by intermediate steps.  
- This skill is **provisional** and requires further testing to resolve conflicts and confirm edge cases.