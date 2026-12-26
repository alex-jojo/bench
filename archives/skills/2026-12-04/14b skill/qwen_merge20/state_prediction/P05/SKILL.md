

# Provisional Skill for Instance P05

## Glyph Transition Rules

### **Glyph g1 (Buttons B, F, H)**  
**Rule**:  
- **If the clicked cell is 0**: Toggle the clicked cell and the cell **directly below** (if within bounds).  
- **If the clicked cell is 1**: Toggle the clicked cell **only**.  

**Supporting Evidence**:  
- **Step 5 (H01)**: Clicking **F (g1, 0)** toggled **F** and **I** (below).  
- **Step 7 (H01)**: Clicking **H (g1, 1)** toggled **H** only.  
- **Step 2 (H07)**: Clicking **B (g1, 1)** toggled **B** and **E** (below).  

**Unresolved Cases**:  
- **g1 (1) neighbor behavior**: Conflicting evidence exists (e.g., H07 toggles below, H06 toggles right). No consensus on whether the neighbor is below, right, or undefined.  
- **g1 (0) in bottom row**: No evidence for behavior when the cell is in the last row (no cell below).  

---

### **Glyph g2 (Buttons A, C, G)**  
**Rule**:  
- **Toggle the clicked cell only**, regardless of its value (0 or 1).  

**Supporting Evidence**:  
- **Step 2 (H03)**: Clicking **G (g2, 0)** toggled **G** only.  
- **Step 4 (H03)**: Clicking **C (g2, 1)** toggled **C** only.  
- **Step 1 (H13)**: Clicking **A (g2, 1)** toggled **A** only.  

**Unresolved Cases**:  
- **g2 (1) neighbor behavior**: Some sources (e.g., H16) suggest toggling the left neighbor when value is 1, but this is unconfirmed. Most evidence supports self-only toggling.  

---

### **Glyph g3 (Buttons D, E, F, I)**  
**Rule**:  
- **If the clicked cell is 0**: Toggle the clicked cell and the cell **to the right** (if within bounds).  
- **If the clicked cell is 1**: Toggle the clicked cell **only**.  

**Supporting Evidence**:  
- **Step 1 (H01)**: Clicking **E (g3, 1)** toggled **E** only.  
- **Step 2 (H04)**: Clicking **D (g3, 0)** toggled **D** and **E** (right).  
- **Step 3 (H07)**: Clicking **I (g3, 1)** toggled **I** only.  

**Unresolved Cases**:  
- **g3 (1) in rightmost column**: No evidence for behavior (e.g., clicking **I** with value 1; does it toggle self only or another neighbor?).  
- **g3 (0) in rightmost column**: Only **I** is observed, which toggles itself (no right neighbor).  

---

## Application Procedure  

1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value (0 or 1)** before the click.  
3. **Apply the rule**:  
   - **g1**:  
     - **0**: Toggle self and the cell directly below (if in bounds).  
     - **1**: Toggle self only.  
   - **g2**: Toggle self only.  
   - **g3**:  
     - **0**: Toggle self and the cell to the right (if in bounds).  
     - **1**: Toggle self only.  
4. **Clip changes at board boundaries** (e.g., no cell below a bottom-row g1, no cell right of a rightmost-column g3).  
5. **Apply all changes simultaneously** using the original board state before the click.  

---

## Unresolved Cases  

- **g1 (1)**: Neighbor toggling (e.g., below, right, or undefined) is **unconfirmed** due to conflicting evidence.  
- **g2 (1)**: Possible neighbor interaction (e.g., left neighbor) is **untested**; self-only toggle is supported by most data.  
- **g3 (1)**: Behavior in rightmost column (e.g., **I**) is **untested**; self-only toggle is assumed.  
- **g3 (0)**: Behavior in edge positions (e.g., **F** or **E**) is **untested**; only **D** and **I** are observed.  

---

## Notes  
- Rules are derived from trajectories **H01–H20** and apply to this instance.  
- **No chained clicks** or **intermediate rewards** are considered.  
- **Unresolved cases** should be treated as exceptions unless further data confirms them.  

This skill is self-contained and generalizable to new tasks for Instance P05, with explicit conditions and limitations.