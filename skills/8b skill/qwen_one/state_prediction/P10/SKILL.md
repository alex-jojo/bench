

# Reusable Skill for Glyph Transition Rules

## g1 Rule
**Rule:** Clicking a g1 cell toggles its value (0 → 1, 1 → 0).  
**Supporting Evidence:**  
- **H02:** Clicking H (g1, value 1) changed it to 0.  
- **H03:** Clicking H (g1, value 0) changed it to 1.  
- **H06:** Clicking F (g2, value 1) changed it to 0.  
- **H06:** Clicking A (g3, value 1) changed it to 0.  
**Application:** When a g1 cell is clicked, its value is flipped. No neighboring cells are affected.  

---

## g2 Rule
**Rule:** Clicking a g2 cell toggles its value (0 → 1, 1 → 0).  
**Supporting Evidence:**  
- **H06:** Clicking F (g2, value 1) changed it to 0.  
- **H03:** Clicking G (g2, value 0) changed it to 1.  
- **H06:** Clicking E (g2, value 1) changed it to 0.  
**Application:** When a g2 cell is clicked, its value is flipped. No neighboring cells are affected.  

---

## g3 Rule
**Rule:** Clicking a g3 cell toggles its value (0 → 1, 1 → 0).  
**Supporting Evidence:**  
- **H01:** Clicking I (g3, value 1) changed it to 0.  
- **H03:** Clicking I (g3, value 0) changed it to 1.  
- **H06:** Clicking A (g3, value 1) changed it to 0.  
**Application:** When a g3 cell is clicked, its value is flipped. No neighboring cells are affected.  

---

## Unresolved Cases
- **Neighboring Cell Interaction:** The problem mentions that clicking a 0 can affect neighboring cells differently from clicking a 1. However, all observed transitions only toggle the clicked cell, with no changes to adjacent cells. This discrepancy remains unresolved.  
- **Rule Consistency:** The rules for g1, g2, and g3 are identical (toggle the clicked cell). This suggests the glyph type may not influence the transition rule, contradicting the problem's initial statement. Further data is needed to confirm.  

## Application Procedure
1. **Identify Glyph:** Determine the glyph (g1, g2, g3) of the clicked cell.  
2. **Toggle Value:** Flip the clicked cell's value (0 → 1 or 1 → 0).  
3. **No Neighboring Changes:** Do not modify adjacent cells.  
4. **Simultaneous Updates:** Apply all changes based on the original board state before the click.  

This skill applies to any board configuration with the same glyph-to-cell mapping and transition rules.