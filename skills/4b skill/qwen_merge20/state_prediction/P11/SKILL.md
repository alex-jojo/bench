

# Skill: State-Transition Rules for Glyphs g1, g2, g3 in Instance P11

## Overview
Clicking a cell with glyph `g1`, `g2`, or `g3` flips its value (0 ↔ 1). Neighbors may be affected based on the glyph and the original state of the clicked cell. Rules are derived from observed trajectories and may conflict in untested scenarios.

---

## **Rules for Each Glyph**

### **Glyph g1**
- **Cell Flip**: Flips the clicked cell (0 → 1 or 1 → 0).  
- **Neighbor Effects**:  
  - If the clicked cell is **0**, its **right neighbor** flips (0 → 1).  
  - If the clicked cell is **1**, its **right neighbor** remains unchanged (0 → 0).  
  - Other neighbors (up, down, left) are **not affected**.  
- **Evidence**: H03, H07, H14, H19, H20.

### **Glyph g2**
- **Cell Flip**: Flips the clicked cell (0 → 1 or 1 → 0).  
- **Neighbor Effects**: **No neighbors are affected**.  
- **Evidence**: H01, H02, H09, H18.

### **Glyph g3**
- **Cell Flip**: Flips the clicked cell (0 → 1 or 1 → 0).  
- **Neighbor Effects**:  
  - If the clicked cell is **0**, its **right neighbor** flips (0 → 1).  
  - If the clicked cell is **1**, its **right neighbor** remains unchanged (0 → 0).  
  - Other neighbors (up, down, left) are **not affected**.  
- **Evidence**: H03, H07, H14, H19, H20.

---

## **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Flip the clicked cell** (0 → 1 or 1 → 0).  
4. **Apply neighbor effects** based on the glyph and the clicked cell's original value:  
   - **For g1 and g3**:  
     - If the clicked cell is **0**, flip its **right neighbor** (0 → 1).  
     - If the clicked cell is **1**, leave the **right neighbor** unchanged (0 → 0).  
     - Other neighbors are not affected.  
   - **For g2**:  
     - No neighbor effects.  
5. **Apply all changes simultaneously** using the original board state before the click.  
6. **Clip at board boundaries** and ignore out-of-bounds neighbors.  

---

## **Unresolved Cases**

- **g1 and g3**: Neighbor effects depend on the **stencil** (e.g., "right", "down_right"), which is not fully tested in the provided trajectory.  
- **g1 and g3**: Behavior when clicked on 1 and neighbors are 1 is not fully confirmed.  
- **g2**: Rules are consistent with no neighbor effects, but this may not hold in all scenarios.  

---

## **Notes**
- **g1 and g3** rules are based on observed behavior where clicking a 0 flips the right neighbor, while clicking a 1 leaves it unchanged.  
- **g2** rules are consistent with no neighbor changes, as per multiple sources.  
- This skill synthesizes conflicting rules from the sources, prioritizing evidence from the provided trajectories. Further testing is needed for edge cases.