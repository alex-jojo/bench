---
name: state-prediction-p05-h02
description: |
  Skill: State-Transition Rules for Glyphs in Instance P05
---

### Skill: State-Transition Rules for Glyphs in Instance P05

---

#### **Glyph g1**
- **Observed Rule**: When a **g1** button is clicked and the cell is **1**, it toggles **itself** and the **cell directly below** (if within bounds).  
- **Evidence**:  
  - In trajectory **H02**, clicking **B (g1)** (which was **1**) changed **B → 0** and **E → 1** (cell below B).  
- **Unresolved Cases**:  
  - The rule for **g1** when clicked on **0** is **untested**. No observations exist for this scenario.  
  - The rule does not specify behavior at board boundaries (e.g., clicking a bottom-row cell).  

---

#### **Glyph g2**
- **Observed Rule**: When a **g2** button is clicked and the cell is **1**, it toggles **itself**.  
- **Evidence**:  
  - In trajectory **H02**, clicking **C (g2)** (which was **1**) changed **C → 0**. No other cells were affected.  
- **Unresolved Cases**:  
  - The rule for **g2** when clicked on **0** is **untested**.  
  - No observations of boundary effects (e.g., corner or edge cells).  

---

#### **Glyph g3**
- **Observed Rule**:  
  - If the clicked **g3** cell is **0**, toggle **itself** and the **cell to the right** (if within bounds).  
  - If the clicked **g3** cell is **1**, toggle **itself** and the **cell diagonally above-right** (if within bounds).  
- **Evidence**:  
  - **Clicking I (g3)** (value **0**): I → 1 (no right neighbor, so only self).  
  - **Clicking D (g3)** (value **1**): D → 0 and **B (diagonally above-right)** → 0.  
  - **Clicking E (g3)** (value **0**): E → 1 and **F (right)** → 1.  
- **Unresolved Cases**:  
  - The rule for **g3** when clicked on **1** at the top-right corner (e.g., cell **I**) is **untested** (no diagonal above-right cell exists).  
  - No observations for **g3** clicked on **1** in the top row or rightmost column.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) **before** the click.  
3. **Apply the rule**:  
   - **g1**: If value is **1**, toggle self and the cell directly below.  
   - **g2**: If value is **1**, toggle self.  
   - **g3**:  
     - If value is **0**, toggle self and the cell to the right.  
     - If value is **1**, toggle self and the cell diagonally above-right.  
4. **Clip changes at board boundaries** (no out-of-bounds toggles).  
5. **Apply all changes simultaneously** based on the original board state.  

---

### **Notes on Uncertainty**
- Rules for **g1** and **g2** when clicked on **0** are **untested** in this trajectory.  
- **g3** rules at board edges (e.g., top-right corner) are **untested**.  
- The skill assumes the observed patterns generalize to other boards, but **no claims of "always" or "never"** are made for untested cases.
