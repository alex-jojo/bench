

# State-Transition Rules for Instance P07

---

## **Glyph Rules and Application**

### **Glyph g1**
- **Rule**:  
  When a **g1** cell is clicked, it **toggles its own value** (0 ↔ 1).  
  - **No neighbors are affected**, regardless of the clicked cell's original value (0 or 1).  

- **Evidence**:  
  - Consistent across multiple trajectories (H01, H03, H04, H09, H10, H12, H17, H20).  
  - Example: Clicking **G** (g1, value 1) flipped it to 0 with no neighbor changes.  

- **Application**:  
  1. Click a **g1** cell.  
  2. Toggle its value (0 → 1 or 1 → 0).  
  3. Leave all other cells unchanged.  

- **Unresolved Cases**:  
  - No observed neighbor interactions (all sources confirm no neighbor effects).  

---

### **Glyph g2**
- **Rule**:  
  When a **g2** cell is clicked, it **toggles its own value** (0 ↔ 1).  
  - **No neighbors are affected**, regardless of the clicked cell's original value (0 or 1).  

- **Evidence**:  
  - Consistent across most trajectories (H02, H03, H04, H09, H10, H12, H17, H20).  
  - Example: Clicking **A** (g2, value 1) flipped it to 0 with no neighbor changes.  

- **Application**:  
  1. Click a **g2** cell.  
  2. Toggle its value (0 → 1 or 1 → 0).  
  3. Leave all other cells unchanged.  

- **Unresolved Cases**:  
  - No evidence for neighbor interactions (H06, H11, H12, H16 suggest potential exceptions, but data is insufficient).  

---

### **Glyph g3**
- **Rule**:  
  - If the **clicked g3 cell is 1**: Toggle it and its **left neighbor** (if within bounds).  
  - If the **clicked g3 cell is 0**: Toggle only the clicked cell (no neighbor effects).  

- **Evidence**:  
  - Confirmed in H05, H07, H08, H11, H12, H15, H19.  
  - Example: Clicking **B** (g3, value 1) flipped itself to 0 and its left neighbor **A** (value 0 → 1).  

- **Application**:  
  1. Click a **g3** cell.  
  2. If the cell was **1**:  
     - Toggle the clicked cell.  
     - Toggle its **left neighbor** (if column > 1).  
  3. If the cell was **0**: Toggle only the clicked cell.  
  4. Apply changes simultaneously using the original board state.  

- **Unresolved Cases**:  
  - **g3 on 0**: Inconsistent results in some trajectories (e.g., H16: step 6 had no effect; step 1 flipped the cell).  
  - **g3 on 1**: No evidence for other neighbor stencils (e.g., up, down, right).  

---

## **Application Procedure**

1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1) before the click.  
3. **Apply the rule** for the glyph and value:  
   - **g1/g2**: Toggle the clicked cell only.  
   - **g3**:  
     - If **1**: Toggle the clicked cell and its left neighbor (if exists).  
     - If **0**: Toggle only the clicked cell.  
4. **Clip at board boundaries** (e.g., no left neighbor for column 1).  
5. **Update all cells simultaneously** using the original state (no chained clicks).  

---

## **Unresolved Cases and Notes**

- **g3 on 0**:  
  - Conflicting observations (e.g., H16: step 1 flipped the cell, step 6 had no effect).  
  - No evidence for neighbor interactions when g3 is 0.  

- **g2 and g1 on 0**:  
  - All sources confirm toggling only the clicked cell. No neighbor effects observed.  

- **g3 on 1**:  
  - Only **left neighbor** is affected. No data for up, down, or right neighbors.  

- **Boundary Checks**:  
  - Neighbor toggles are ignored if out of bounds (e.g., no left neighbor for column 1).  

- **Terminal Reward**:  
  - Determined independently of transition rules (based on final state vs. goal).  

---

## **Summary Table**

| Glyph | Clicked Value | Effect | Neighbors Affected |
|-------|----------------|--------|---------------------|
| g1    | 0 or 1         | Toggle self | No |
| g2    | 0 or 1         | Toggle self | No |
| g3    | 1              | Toggle self + left neighbor | Yes (left) |
| g3    | 0              | Toggle self | No |  

**Note**: Rules apply **independently of the goal** and **without chained clicks**.