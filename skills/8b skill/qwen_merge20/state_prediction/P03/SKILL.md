

# Skill for Instance P03: Glyph Transition Rules

## **Glyph Rules and Application**

### **Glyph g1**
**Rule**:  
- **Clicking a g1 cell with value 1**: Flips itself and toggles the **right neighbor** (if within bounds).  
- **Clicking a g1 cell with value 0**: Flips itself only.  

**Evidence**:  
- Clicking **B (g1, 1)** toggled **B** (1→0) and **C** (1→0).  
- Clicking **H (g1, 1)** toggled **H** (1→0) and **I** (0→1).  
- Clicking **B (g1, 0)** toggled **B** (0→1) only.  

**Application**:  
- For any g1 cell, check its value before the click.  
- If **1**, flip the cell and its right neighbor (if within bounds).  
- If **0**, flip the cell only.  

---

### **Glyph g2**
**Rule**:  
- **Clicking a g2 cell**: Flips the cell itself **regardless of its value**.  
- **No neighbor interactions** observed in the trajectory.  

**Evidence**:  
- Clicking **A (g2, 1)** toggled **A** (1→0).  
- Clicking **C (g2, 0)** toggled **C** (0→1).  
- No changes to neighbors observed.  

**Application**:  
- Flip the clicked g2 cell.  
- Ignore neighbors (no changes applied).  

---

### **Glyph g3**
**Rule**:  
- **Clicking a g3 cell**: Flips the cell itself **regardless of its value**.  
- **No neighbor interactions** observed in the trajectory.  

**Evidence**:  
- Clicking **E (g3, 1)** toggled **E** (1→0).  
- Clicking **D (g3, 0)** toggled **D** (0→1).  
- No changes to neighbors observed.  

**Application**:  
- Flip the clicked g3 cell.  
- Ignore neighbors (no changes applied).  

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., `g1`, `g2`, or `g3`).  
2. **Check the clicked cell's value** (0 or 1) **before** the click.  
3. **Apply the glyph-specific rule**:  
   - **For g1**:  
     - If the cell is **1**, flip itself and its **right neighbor** (if within bounds).  
     - If the cell is **0**, flip itself only.  
   - **For g2 or g3**:  
     - Flip the clicked cell regardless of its value.  
     - No changes to neighbors.  
4. **Simultaneously update all affected cells** using the **original board state** (before the click).  
5. **Clip at boundaries**:  
   - Ignore out-of-bounds neighbors (e.g., right neighbor for rightmost column).  

---

## **Unresolved Cases**
1. **g1 Neighbor Interactions**:  
   - Some sources suggest toggling **right and down neighbors** when g1 is **1**, but this is **not consistently observed** in the trajectory.  
   - The rule for g1 is **ambiguous** due to conflicting evidence.  

2. **g2/g3 Neighbor Effects**:  
   - The problem states neighbor rules depend on the clicked cell's value and neighbors' values, but **no neighbor changes** were observed in the trajectory.  
   - This could indicate either:  
     - **No neighbor effects** (rules are simpler than described), or  
     - **Unobserved neighbor interactions** (trajectory lacks sufficient data).  

3. **Boundary Cases**:  
   - For g1, clicking on edge cells (e.g., **I** in column 3) may have undefined neighbor interactions.  
   - For g2 and g3, edge cells are assumed to only affect themselves.  

---

## **Example Predictions**
- **Clicking B (g1, 1)**:  
  - B → 0, C → 0 (right neighbor).  
- **Clicking A (g2, 1)**:  
  - A → 0.  
- **Clicking E (g3, 0)**:  
  - E → 1.  

---

## **Note**
This skill is derived from the observed trajectory and applies to the instance's rules. **Unresolved cases** (e.g., g1's neighbor interactions) require further testing for generalization. Always apply changes based on the **original board state** and **clip at boundaries**.