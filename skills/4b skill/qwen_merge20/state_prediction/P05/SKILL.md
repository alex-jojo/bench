

# Skill: State-Transition Rules for Glyphs g1, g2, and g3 (Instance P05)

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the corresponding rule** based on the glyph and the cell's value:  
   - **For g1**:  
     - If the cell is **0**: Flip the cell to 1 and flip the **down neighbor** (if exists).  
     - If the cell is **1**: Flip the cell to 0 with **no neighbor changes**.  
   - **For g2**:  
     - Flip the cell to the opposite value (0→1 or 1→0) **regardless of its original value**.  
     - **No neighbors are affected**.  
   - **For g3**:  
     - If the cell is **1**: Flip the cell to 0 and flip the **right neighbor** (if exists).  
     - If the cell is **0**: Flip the cell to 1 with **no neighbor changes**.  
4. **Update all cells simultaneously** using the original board state before the click.  
5. **Clip at board boundaries** and ignore non-adjacent cells.  

---

## Conditional Rules

### **g1**  
- **When clicked on 0**:  
  - The cell flips to 1.  
  - If the cell has a **down neighbor** (e.g., E for B, I for F), it flips to 1.  
- **When clicked on 1**:  
  - The cell flips to 0.  
  - No neighbors are affected.  

### **g2**  
- **When clicked on 0 or 1**:  
  - The cell flips to the opposite value (0→1 or 1→0).  
  - **No neighbors are affected**.  

### **g3**  
- **When clicked on 1**:  
  - The cell flips to 0.  
  - If the cell has a **right neighbor** (e.g., F for E, I for H), it flips to 0.  
- **When clicked on 0**:  
  - The cell flips to 1.  
  - No neighbors are affected.  

---

## Neighbor Table (for g1 and g3)

| (Clicked, Neighbor) | Final Neighbor Value |  
|---------------------|----------------------|  
| (0, 0)              | 1 (for g1)           |  
| (0, 1)              | 1 (for g1)           |  
| (1, 0)              | 0 (for g1)           |  
| (1, 1)              | 0 (for g1)           |  

| (Clicked, Neighbor) | Final Neighbor Value |  
|---------------------|----------------------|  
| (1, 0)              | 0 (for g3)           |  
| (1, 1)              | 0 (for g3)           |  
| (0, 0)              | 1 (for g3)           |  
| (0, 1)              | 1 (for g3)           |  

---

## Unresolved Cases

1. **g1** behavior when the down neighbor is 1:  
   - Some sources suggest the down neighbor flips, but others indicate no effect.  
   - **Uncertain** without further evidence.  

2. **g3** behavior when the right neighbor is 0:  
   - Some sources suggest the right neighbor flips, but others indicate no effect.  
   - **Uncertain** without further evidence.  

3. **g2** behavior when the cell is 0 or 1:  
   - All sources agree that g2 flips the cell regardless of its value, but no neighbor interactions are observed.  

4. **g1/g3** at board boundaries:  
   - Rules for cells with no down (g1) or right (g3) neighbors are not explicitly defined.  

---

## Notes

- **Rules are based on observed transitions in the trajectory** (H01–H20).  
- **Conflicting rules** are noted as unresolved cases.  
- **Terminal reward** is 1 for matching the goal state, 0 otherwise.  
- **No intermediate rewards** are provided.  

This skill synthesizes the majority of the sources while highlighting unresolved cases where rules may vary.