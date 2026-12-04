---
name: state-prediction-p06-h06
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1 Rules
**Evidence**:  
- **Click I (g1, value 0)**: Changed I from 0→1 (no other changes).  
- **Click G (g1, value 1)**: Changed G from 1→0 and H from 1→0.  

**Rule**:  
- When a **g1 cell is 0** and clicked, it toggles to **1**. No other cells change.  
- When a **g1 cell is 1** and clicked, it toggles to **0**, and the **cell to the right** (if in bounds) toggles.  

**Application**:  
1. Check the clicked cell's value before the click.  
2. If **0**: Toggle the cell to 1.  
3. If **1**: Toggle the cell to 0, and toggle the cell to the right (if it exists).  

---

## Glyph g3 Rules  
**Evidence**:  
- **Click F (g3, value 0)**: Changed F from 0→1 (no other changes).  
- **Click D (g3, value 0)**: Changed D from 0→1 and E from 0→1.  

**Rule**:  
- When a **g3 cell is 0** and clicked, it toggles to **1**, and the **cell to the right** (if in bounds) toggles.  
- **Unobserved**: Behavior when clicking a **g3 cell with value 1** (no such case in this trajectory).  

**Application**:  
1. Check the clicked cell's value before the click.  
2. If **0**: Toggle the cell to 1, and toggle the cell to the right (if in bounds).  
3. If **1**: Rule not determined from this data.  

---

## Glyph g2 Rules  
**Evidence**:  
- No clicks on g2 cells in this trajectory.  

**Conclusion**:  
- **No evidence** to infer transition rules for **g2** from this data.  

**Application**:  
- Cannot determine rules for g2 based on current observations.  

---

### Notes  
- **Unresolved Cases**:  
  - g2's behavior is entirely untested.  
  - g3's behavior when clicking a **1** is unobserved.  
- **Boundary Handling**: Changes are clipped at board edges (e.g., clicking column 3 toggles only itself, not a non-existent right neighbor).  
- **Simultaneity**: All changes are applied based on the original board state before the click.
