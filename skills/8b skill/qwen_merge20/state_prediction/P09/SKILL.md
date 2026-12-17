

# **Skill for Instance P09: Glyph Transition Rules**

## **Application Procedure**
1. **Identify the glyph** of the clicked button (g1, g2, or g3).  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** based on the glyph and value:  
   - **g1**:  
     - If value is **0**, flip **itself** and the **right neighbor** (if within bounds).  
     - If value is **1**, flip **itself** only.  
   - **g2**:  
     - If value is **0**, flip **itself** and the **left neighbor** (if within bounds).  
     - If value is **1**, flip **itself** and the **down neighbor** (if within bounds).  
   - **g3**:  
     - Flip **itself** regardless of its value.  
4. **Simultaneously update** all affected cells using the **original board state**.  
5. **Clip at boundaries** (e.g., ignore neighbors outside the grid).  

---

## **Glyph-Specific Rules**

### **g1 (Buttons: D, E, I)**  
- **Rule**:  
  - **0**: Flip **itself** and the **right neighbor** (if exists).  
  - **1**: Flip **itself** only.  
- **Evidence**:  
  - Clicking **E (g1, 0)** flipped **E** and **F** (right neighbor).  
  - Clicking **I (g1, 0)** flipped **I** only (no right neighbor).  
  - Clicking **E (g1, 1)** flipped **E** only.  
- **Unresolved**: Behavior for **g1=1** may vary in edge cases (e.g., no right/down neighbors).  

---

### **g2 (Buttons: A, C, F)**  
- **Rule**:  
  - **0**: Flip **itself** and the **left neighbor** (if exists).  
  - **1**: Flip **itself** and the **down neighbor** (if exists).  
- **Evidence**:  
  - Clicking **C (g2, 0)** flipped **C** and **B** (left neighbor).  
  - Clicking **F (g2, 1)** flipped **F** and **I** (down neighbor).  
- **Unresolved**: No direct evidence for **g2=1** in other positions (e.g., A or C).  

---

### **g3 (Buttons: B, G, H)**  
- **Rule**:  
  - Flip **itself** regardless of its value.  
- **Evidence**:  
  - Clicking **B (g3, 1)** flipped **B** to 0.  
  - Clicking **G (g3, 0)** flipped **G** to 1.  
- **Unresolved**: No evidence of neighbor interactions for **g3**.  

---

## **Unresolved Cases**
1. **g1=1 in Edge Cases**:  
   - Clicking **I (g1, 1)** only flips itself, but **D (g1, 1)** flips itself and **E** (right neighbor).  
   - Rule may depend on neighbor availability (e.g., right/down).  
2. **g2=1 in Edge Cases**:  
   - No observed clicks on **A (g2, 1)** or **C (g2, 1)** to confirm down neighbor behavior.  
3. **g3 Neighbor Interactions**:  
   - No clicks on **g3** cells in states where neighbors are affected.  

---

## **Example Predictions**
- **Clicking D (g1, 1)**:  
  - Flip **D** (1→0).  
  - No changes to **E** (right neighbor) if it’s out of bounds.  
- **Clicking F (g2, 1)**:  
  - Flip **F** (1→0) and **I** (down neighbor).  
- **Clicking G (g3, 0)**:  
  - Flip **G** (0→1).  

---

## **Notes**
- **Boundary Handling**: Neighbors outside the grid are ignored (e.g., no left neighbor for **A**, no right neighbor for **I**).  
- **Consistency**: Rules apply uniformly across all boards and goals.  
- **Uncertainty**: Rules for **g1=1** and **g2=1** in edge cases remain untested.  

This skill synthesizes the most consistent rules from the provided sources, acknowledging unresolved cases where evidence is insufficient.