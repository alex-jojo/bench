

# Skill: State-Transition Rules for Glyphs g1, g2, and g3 in Instance P02

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the cell (0 or 1).  
3. **Apply the corresponding rule** based on the glyph and the cell's value.  
4. **Apply changes simultaneously** using the original board state before the click.  
5. **Clip at boundaries** (e.g., edge cells do not affect cells outside the grid).  

---

## **Glyph-Specific Rules**

### **Glyph g1**  
- **When clicked on a 1**:  
  - Toggle the cell itself and its **immediate neighbors** (left and right).  
  - **Example**: Clicking **F (g1, 1)** toggles **E, F, G**.  
- **When clicked on a 0**:  
  - No change.  
- **Boundary Notes**:  
  - For edge cells (e.g., **A**, **I**), only toggle the cell and its valid neighbor(s).  

### **Glyph g2**  
- **When clicked on any value**:  
  - Toggle the cell itself (0 ↔ 1).  
  - **Example**: Clicking **E (g2, 1)** toggles **E** to 0.  
- **No neighbor effects** observed in the trajectory.  

### **Glyph g3**  
- **When clicked on a 1**:  
  - Toggle the cell itself and the cell to the **right** (if within bounds).  
  - **Example**: Clicking **G (g3, 1)** toggles **G** and **H**.  
- **When clicked on a 0**:  
  - No change.  
- **Boundary Notes**:  
  - For rightmost cells (e.g., **I**), only toggle the cell itself.  

---

## **Unresolved Cases**  
- **g1 on 0**: No evidence of effect in the trajectory.  
- **g3 on 0**: No evidence of effect in the trajectory.  
- **g2 on 0 or 1**: All observed steps confirm toggling the cell itself, regardless of value.  
- **Boundary behavior**: Rules for edge cells (e.g., g1 on A, g3 on I) are not fully tested.  

---

## **Terminal Reward**  
- **1**: If the final state matches the goal (`010000101`).  
- **0**: Otherwise.  

---

## **Notes**  
- **Simultaneous Updates**: All changes are applied using the original board state before the click.  
- **No Chained Clicks**: Each click is processed independently.  
- **Rules Apply Independently**: The goal or remaining clicks do not influence the transition rules.  

---

## **Example**  
**Initial State**:  
- A: g1 (1), B: g3 (1), C: g2 (1), D: g2 (1), E: g2 (1), F: g1 (1), G: g3 (1), H: g1 (1), I: g3 (1)  

**Clicking G (g3, 1)**:  
- G toggles to 0, H toggles to 0.  
- Final state: G=0, H=0.  

**Clicking F (g1, 1)**:  
- F toggles to 0, E toggles to 0, G toggles to 1.  
- Final state: F=0, E=0, G=1.  

**Terminal Reward**: 0 (if final state ≠ `010000101`).  

--- 

**Conflicts and Uncertainties**:  
- The rules for g1 and g3 may vary based on the cell's value (0/1) and position.  
- The trajectory lacks sufficient data to confirm all edge cases.  
- The rules for g2 are consistent across all observed steps.