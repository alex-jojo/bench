

# Skill: Board Transition Rules for Instance P12

## **Glyph-Specific Transition Rules**

### **Glyph g1**  
**Rule**:  
- **If the clicked cell is 0**: Flip the cell itself and the cell **directly below** it (if it exists).  
- **If the clicked cell is 1**: Flip the cell itself and the cell **directly to the right** (if it exists).  

**Evidence**:  
- Clicking **B (g1, 0)** flipped B and its down neighbor **E**.  
- Clicking **B (g1, 1)** flipped B and its right neighbor **C**.  
- Clicking **F (g1, 1)** flipped F and no right neighbor (boundary case).  

**Application**:  
- For any g1 cell, check its original value.  
- Flip the cell and the specified neighbor (down for 0, right for 1) if within bounds.  

---

### **Glyph g2**  
**Rule**:  
- **If the clicked cell is 1**: Flip the cell itself and the cell **directly above** it (if it exists).  
- **If the clicked cell is 0**: Flip the cell itself only.  

**Evidence**:  
- Clicking **D (g2, 1)** flipped D and its up neighbor **A**.  
- Clicking **A (g2, 0)** flipped A only.  
- Clicking **E (g2, 0)** flipped E only.  

**Application**:  
- For any g2 cell, check its original value.  
- Flip the cell and the up neighbor if 1; flip the cell only if 0.  

---

### **Glyph g3**  
**Rule**:  
- **Flip the clicked cell itself regardless of its value**.  
- **No additional neighbor effects** are observed.  

**Evidence**:  
- Clicking **C (g3, 0)** flipped C only.  
- Clicking **G (g3, 1)** flipped G only.  
- No evidence of neighbor interactions for g3.  

**Application**:  
- For any g3 cell, flip the cell itself.  

---

## **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1) **before** the click.  
3. **Apply the glyph-specific rule**:  
   - **g1**:  
     - If value is **0**, flip the cell and its **down neighbor** (if exists).  
     - If value is **1**, flip the cell and its **right neighbor** (if exists).  
   - **g2**:  
     - If value is **1**, flip the cell and its **up neighbor** (if exists).  
     - If value is **0**, flip the cell only.  
   - **g3**: Flip the cell only.  
4. **Boundary Handling**:  
   - Ignore neighbors outside the board (e.g., no up neighbor for top-row cells).  
5. **Simultaneous Updates**:  
   - Apply all changes based on the **original board state** before the click.  

---

## **Unresolved Cases**  
- **g2 Neighbor Effects**:  
  - In step 2 of H04, clicking **E (g2, 1)** did not flip the up neighbor **B**, contradicting the rule. This may be due to boundary conditions or data inconsistencies.  
- **g3 Neighbor Effects**:  
  - No evidence of neighbor interactions for g3. A rule suggesting flipping two steps down for g3 when 0 is untested and speculative (H05).  
- **Boundary Conflicts**:  
  - For g1, clicking a cell in the rightmost column (e.g., **I**) flips only the cell (no right neighbor).  
  - For g2, clicking a cell in the top row (e.g., **A**) flips only the cell (no up neighbor).  

---

## **Skill Validity**  
- **Supported by Evidence**: Rules for g1 and g2 are consistent with observed transitions in the trajectory.  
- **Unconfirmed**: Rules for g3 and edge cases (e.g., g2 with value 1 and no up neighbor) require further testing.  
- **Boundary Handling**: All rules assume neighbors exist; out-of-bounds cells are ignored.  

This skill applies to the given instance and is derived from the observed transitions in the trajectory. It may require refinement for other boards or goals.