

# **Synthesized Skill for Instance P09: Glyph Transition Rules**

---

## **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1) **before** clicking.  
3. **Apply the rule** for the glyph and its value:  
   - **g1**:  
     - If **0**, flip **itself** and its **right neighbor** (if within bounds).  
     - If **1**, flip **itself** and its **down neighbor** (if within bounds).  
   - **g2**:  
     - If **0**, flip **itself** and its **left neighbor** (if within bounds).  
     - If **1**, flip **itself** and its **down neighbor** (if within bounds).  
   - **g3**:  
     - Flip **itself** regardless of its value.  
4. **Simultaneously update** all affected cells using the **original board state** (before the click).  
5. **Clip at boundaries** (e.g., no neighbors for edge cells).  

---

## **Glyph-Specific Rules**  

### **Glyph g1**  
**Rule**:  
- **If clicked cell is 0**: Flip **itself** and the **right neighbor** (if exists).  
- **If clicked cell is 1**: Flip **itself** and the **down neighbor** (if exists).  

**Evidence**:  
- Clicking **E (g1, 0)** flipped **E** (0→1) and **F** (1→0).  
- Clicking **D (g1, 1)** flipped **D** (1→0) and **G** (1→0).  
- Clicking **I (g1, 0)** flipped **I** (0→1) only (no right/down neighbors).  

**Boundary Handling**:  
- Right/down neighbors outside the grid are ignored.  

---

### **Glyph g2**  
**Rule**:  
- **If clicked cell is 0**: Flip **itself** and the **left neighbor** (if exists).  
- **If clicked cell is 1**: Flip **itself** and the **down neighbor** (if exists).  

**Evidence**:  
- Clicking **C (g2, 0)** flipped **C** (0→1) and **B** (0→1).  
- Clicking **F (g2, 1)** flipped **F** (1→0) and **I** (1→0).  
- Clicking **A (g2, 1)** flipped **A** (1→0) only (no left neighbor).  

**Boundary Handling**:  
- Left/down neighbors outside the grid are ignored.  

---

### **Glyph g3**  
**Rule**:  
- **Always**: Flip **itself** regardless of its value.  

**Evidence**:  
- Clicking **G (g3, 0)** flipped **G** (0→1).  
- Clicking **H (g3, 1)** flipped **H** (1→0).  
- No neighbor interactions observed.  

---

## **Unresolved Cases**  
1. **g1 Rule for 1**:  
   - The rule assumes flipping the **down neighbor** when g1 is 1, but step 2 shows **G** (a down neighbor of D) remained unchanged. This may indicate an exception for certain cells or a misinterpretation of neighbor relationships.  
2. **g2 Rule for 0**:  
   - The rule for g2=0 assumes flipping the **left neighbor**, but no explicit evidence for this case exists beyond step 2.  
3. **g3 Neighbor Interactions**:  
   - No evidence of neighbor effects for g3, though the rule assumes no such interactions.  
4. **Boundary Behavior**:  
   - Rules assume neighbors exist; for edge cells, only the clicked cell is flipped.  

---

## **Example Predictions**  
- **Clicking E (g1, 0)**:  
  - Flip **E** (0→1) and **F** (1→0).  
- **Clicking C (g2, 1)**:  
  - Flip **C** (1→0) and **I** (1→0).  
- **Clicking G (g3, 1)**:  
  - Flip **G** (1→0).  

---

## **Notes**  
- Rules are derived from direct observations in the trajectory.  
- Neighbor interactions are **not explicitly defined** for g1, g2, or g3 beyond what is inferred.  
- **Boundary cases** must be handled explicitly (e.g., no right/down neighbors for edge cells).  

This skill provides a consistent framework for applying transitions based on the observed trajectory, while acknowledging unresolved edge cases.