

# Synthesized Skill for Instance P07: Glyph Transition Rules

---

## **Overview**  
This skill defines the transition rules for glyphs `g1`, `g2`, and `g3` based on observed trajectory data. Rules apply simultaneously using the original board state before the click, with no chained effects. Neighbor interactions are governed by glyph-specific rules and cell states (0 or 1).  

---

## **Glyph-Specific Rules**  

### **Glyph g1**  
**Rule**:  
- **Always toggles itself** (0 ↔ 1), regardless of its state.  
- **No neighbor effects** observed.  

**Evidence**:  
- Clicking **G (g1, 1)** → toggles to 0.  
- Clicking **I (g1, 0)** → toggles to 1.  
- Clicking **C (g1, 0)** → toggles to 1.  

**Application**:  
- Clicking any `g1` cell flips its value.  
- **No changes to adjacent cells**.  

---

### **Glyph g2**  
**Rule**:  
- **Always toggles itself** (0 ↔ 1), regardless of its state.  
- **No neighbor effects** observed.  

**Evidence**:  
- Clicking **F (g2, 0)** → toggles to 1.  
- Clicking **H (g2, 1)** → toggles to 0.  
- Clicking **A (g2, 1)** → toggles to 0.  

**Application**:  
- Clicking any `g2` cell flips its value.  
- **No changes to adjacent cells**.  

---

### **Glyph g3**  
**Rule**:  
- **If state is 0**: Toggles **itself** and the **left neighbor** (if exists).  
- **If state is 1**: Toggles **itself** only.  

**Evidence**:  
- Clicking **E (g3, 0)** → toggles **E** and **D** (left).  
- Clicking **D (g3, 1)** → toggles **D** only.  
- Clicking **B (g3, 0)** → toggles **B** and **A** (left).  

**Application**:  
- For `g3` cells:  
  - **State 0**: Toggle the cell and its left neighbor (if within bounds).  
  - **State 1**: Toggle the cell only.  

**Boundary Handling**:  
- If the cell is on the **leftmost column**, no left neighbor exists → toggle only the cell.  

---

## **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** (0 or 1) **before** the click.  
3. **Apply the rule**:  
   - **g1/g2**: Toggle the clicked cell.  
   - **g3**:  
     - If state is **0**: Toggle the cell and its left neighbor (if exists).  
     - If state is **1**: Toggle the cell only.  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at boundaries**: Ignore out-of-bounds neighbors.  

---

## **Unresolved Cases**  
1. **g3 State 1 Neighbor Effects**:  
   - No evidence confirms whether `g3` cells with state 1 toggle other neighbors (e.g., right, up, down).  
   - The rule for state 1 is inferred based on observed toggles for state 0.  

2. **Boundary Interactions for g3**:  
   - For cells on the **rightmost column**, no right neighbor exists.  
   - For cells on the **leftmost column**, no left neighbor exists (handled in the rule).  

3. **State-Dependent Neighbor Rules**:  
   - The problem statement implies state-dependent neighbor interactions, but the trajectory does not confirm this for all glyphs.  

---

## **Example Prediction**  
**Input Board**:  
- A=1 (g2), B=1 (g3), C=1 (g1), D=1 (g3), E=0 (g3), F=1 (g2), G=1 (g1), H=0 (g2), I=1 (g1)  
**Click**: E (g3, state 0)  
**Output**:  
- E toggles to 1, D toggles to 0.  
- New state: A=1, B=1, C=1, D=0, E=1, F=1, G=1, H=0, I=1.  

---

## **Notes**  
- All rules are derived from the observed trajectory and apply to any board configuration.  
- Neighbor effects for `g1` and `g2` are untested but not observed in the data.  
- The rule for `g3` assumes left-neighbor toggles for state 0 and no neighbor toggles for state 1.  

--- 

This skill provides a clear, executable framework for agents to interact with the board while acknowledging unresolved cases for further exploration.