

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Overview**  
This skill defines the state-transition rules for the three glyphs (g1, g2, g3) based on observed trajectories. Each glyph has distinct behavior depending on the clicked cell's state (0 or 1) and its neighbors. The rules apply simultaneously to all cells, with neighbors updated based on the original state of the clicked cell and neighbor.

---

### **Glyph g1**  
**Rules:**  
- **If clicked cell is 0:**  
  - Flip the clicked cell to 1.  
  - Toggle the **right neighbor** (if exists).  
- **If clicked cell is 1:**  
  - Flip the clicked cell to 0.  
  - **No neighbors are toggled.**  

**Example:**  
- Clicking H (g1, 0) toggles H to 1 and toggles I (right neighbor).  
- Clicking H (g1, 1) toggles H to 0 and leaves neighbors unchanged.

---

### **Glyph g2**  
**Rules:**  
- **If clicked cell is 0 or 1:**  
  - Flip the clicked cell.  
  - Toggle **both left and right neighbors** (if exists).  

**Example:**  
- Clicking G (g2, 0) toggles G to 1 and toggles F (left) and H (right).  
- Clicking F (g2, 1) toggles F to 0 and toggles E (left) and G (right).

---

### **Glyph g3**  
**Rules:**  
- **If clicked cell is 0:**  
  - Flip the clicked cell to 1.  
  - Toggle the **left neighbor** (if exists).  
- **If clicked cell is 1:**  
  - Flip the clicked cell to 0.  
  - **No neighbors are toggled.**  

**Example:**  
- Clicking I (g3, 1) toggles I to 0 and leaves neighbors unchanged.  
- Clicking H (g3, 0) toggles H to 1 and toggles G (left neighbor).

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original state** (0 or 1).  
3. **Apply the rule** for the glyph and the clicked cell's state:  
   - For **g1/g3**: Flip the cell and toggle left/right neighbors as per the rule.  
   - For **g2**: Flip the cell and toggle both left and right neighbors.  
4. **Simultaneously update all affected cells** using the original states of the clicked cell and neighbors.  
5. **Clip at boundaries** (e.g., edge cells have fewer neighbors).  

---

### **Supporting Evidence**  
- **g1**: Trajectories H02, H03, H01 show toggling the right neighbor when the cell is 0 and no neighbors when it is 1.  
- **g2**: Trajectories H03, H06 demonstrate toggling both left and right neighbors regardless of the cell's state.  
- **g3**: Trajectories H01, H03 show toggling the left neighbor when the cell is 0 and no neighbors when it is 1.  

**Unresolved Cases:**  
- Some transitions in H06 and H07 suggest potential exceptions, but the rules above align with the majority of observed behavior.  

This skill is derived from the provided trajectories and applies to any board configuration with the same glyph rules.