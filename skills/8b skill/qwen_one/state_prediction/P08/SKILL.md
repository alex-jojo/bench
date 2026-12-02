

# Reusable Skill: Cell Toggle Transition Rules for Glyphs g1, g2, g3

## Overview
The transition rules for each glyph (g1, g2, g3) are determined by the state of the clicked cell before the action. Clicking a cell toggles its value (0 ↔ 1) if it is **0**, and toggles its **neighbors** (up/down/left/right) if it is **1**. This rule applies uniformly across all glyphs, with the behavior depending on the original state of the clicked cell.

---

## Glyph-Specific Rules

### **g1**  
**Rule:**  
- If the clicked cell is **0**, toggle **itself**.  
- If the clicked cell is **1**, toggle its **neighbors** (up/down/left/right).  

**Supporting Evidence:**  
- **H01 (Step 2):** Clicking E (g1, value 1) toggles its neighbors (D, F, H).  
- **H02 (Step 2):** Clicking I (g1, value 0) toggles itself.  
- **H09 (Step 1):** Clicking B (g1, value 0) toggles itself.  

**Application:**  
When clicking a g1 cell:  
- If the cell is 0 → flip it to 1.  
- If the cell is 1 → flip its adjacent cells (up/down/left/right).  

---

### **g2**  
**Rule:**  
- If the clicked cell is **0**, toggle **itself**.  
- If the clicked cell is **1**, toggle its **neighbors** (up/down/left/right).  

**Supporting Evidence:**  
- **H01 (Step 1):** Clicking G (g2, value 1) toggles its neighbors (D, H).  
- **H01 (Step 3):** Clicking C (g2, value 0) toggles itself.  
- **H03 (Step 1):** Clicking F (g3, value 1) toggles its neighbors (E, G, I).  

**Application:**  
When clicking a g2 cell:  
- If the cell is 0 → flip it to 1.  
- If the cell is 1 → flip its adjacent cells (up/down/left/right).  

---

### **g3**  
**Rule:**  
- If the clicked cell is **0**, toggle **itself**.  
- If the clicked cell is **1**, toggle its **neighbors** (up/down/left/right).  

**Supporting Evidence:**  
- **H03 (Step 1):** Clicking F (g3, value 1) toggles its neighbors (E, G, I).  
- **H02 (Step 1):** Clicking C (g2, value 1) toggles its neighbors (B, D, E, F).  
- **H10 (Step 1):** Clicking E (g1, value 0) toggles itself.  

**Application:**  
When clicking a g3 cell:  
- If the cell is 0 → flip it to 1.  
- If the cell is 1 → flip its adjacent cells (up/down/left/right).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell (g1, g2, g3).  
2. **Check the cell's value** before the click:  
   - If **0**, toggle **itself**.  
   - If **1**, toggle its **neighbors** (up/down/left/right).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries** (no out-of-bounds neighbors).  

---

## Unresolved Cases  
- **Ambiguity in Neighbor Definition:** The problem does not explicitly define "neighbors" (e.g., diagonals or only orthogonals). All examples assume orthogonal neighbors (up/down/left/right).  
- **Boundary Cases:** Clicking cells at edges (e.g., A, C, G, I) may have fewer neighbors, but the rules still apply (e.g., A has neighbors B and D).  

---

## Conclusion  
The rules are consistent across glyphs: clicking a cell toggles itself if 0, or toggles neighbors if 1. This behavior is supported by all trajectories, with the exception of edge cases where neighbor definitions may vary.