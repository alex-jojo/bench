

```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## **Rules for Glyphs g1, g2, and g3**

### **General Rule**
- **Clicking any glyph** (g1, g2, or g3) **flips the clicked cell** (0 ↔ 1).  
- **Neighbors are generally unaffected**, unless specified by a stencil or the cell's original value (0 or 1).  
- **All changes are applied simultaneously** using the original board state before the click.

---

### **Glyph-Specific Rules**

#### **Glyph g1**
- **Rule**:  
  - Clicking a **g1** cell **flips its value** (0 ↔ 1).  
  - **No neighbors are affected** unless the cell is **1** (per some sources).  
- **Neighbor Table (if applicable)**:  
  - (0,0) → 0  
  - (0,1) → 1  
  - (1,0) → 0  
  - (1,1) → 1  
  - **Applicability**: Confirmed in H02, H07, and H15 for cases where the clicked cell is **1**.  
- **Evidence**:  
  - Clicking **H (g1, 0)** flips to **1** (no neighbor changes).  
  - Clicking **I (g1, 1)** flips to **0**, and **H (1)** flips to **0** (H07).  

#### **Glyph g2**
- **Rule**:  
  - Clicking a **g2** cell **flips its value** (0 ↔ 1).  
  - **Neighbors are affected** only if the cell is **1** (per H02 and H15).  
- **Neighbor Table (if applicable)**:  
  - (0,0) → 0  
  - (0,1) → 1  
  - (1,0) → 0  
  - (1,1) → 0  
  - **Applicability**: Confirmed in H02 (right neighbor), H15 (up, right, down neighbors).  
- **Evidence**:  
  - Clicking **G (g2, 1)** flips to **0**, and **H (0)** flips to **1** (H02).  
  - Clicking **E (g2, 1)** flips to **0**, and **F (0)** flips to **1**, **H (1)** flips to **0** (H15).  

#### **Glyph g3**
- **Rule**:  
  - Clicking a **g3** cell **flips its value** (0 ↔ 1).  
  - **Neighbors are affected** only if the cell is **1** (per H07 and H15).  
- **Neighbor Table (if applicable)**:  
  - (0,0) → 0  
  - (0,1) → 1  
  - (1,0) → 0  
  - (1,1) → 0  
  - **Applicability**: Confirmed in H07 (up and left neighbors), H15 (up and left neighbors).  
- **Evidence**:  
  - Clicking **D (g3, 1)** flips to **0**, and **C (0)** flips to **1**, **E (1)** flips to **0** (H07).  
  - Clicking **B (g3, 1)** flips to **0**, and **A (0)** flips to **1**, **C (0)** flips to **1** (H15).  

---

### **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
   - If **0**: Flip to **1**.  
   - If **1**: Flip to **0**.  
3. **Apply neighbor rules** based on the **clicked cell's original value** and the **neighbor's original value**:  
   - **g1**: If the cell is **1**, neighbors are updated according to the neighbor_table.  
   - **g2**: If the cell is **1**, right and down neighbors are updated.  
   - **g3**: If the cell is **1**, up and left neighbors are updated.  
4. **Update the board simultaneously** using the original state before the click.  
5. **Clip at boundaries**: If a neighbor is out of bounds, it is not affected.  

---

### **Unresolved Cases**

- **g1/g2/g3 Neighbor Rules**:  
  - The **neighbor_table** for g1, g2, and g3 is consistent in some sources (H02, H07, H15), but **conflicts exist** in others (H03, H05).  
  - The **problem statement** mentions that same glyphs may affect neighbors differently based on the cell's state, but **no clear consensus** exists in the provided trajectory.  

- **Boundary Behavior**:  
  - No evidence for corner cells (e.g., H, I, G) in the trajectory.  
  - Rules for edge cells (e.g., rightmost, bottommost) are **untested**.  

- **g3 Rule for 0**:  
  - Some sources (H03, H07) suggest that clicking a **g3** cell with value **0** has **no effect**, while others (H02, H15) imply it flips. This is **uncertain**.  

---

### **Terminal Reward**
- **1** if the final board matches the goal (e.g., "110010011").  
- **0** otherwise.  

---

### **Citations**
- **Trajectory ID**: H01–H20  
- **Key Observations**:  
  - All glyphs flip the clicked cell (0 ↔ 1).  
  - Neighbor effects are **context-dependent** (cell's original value and glyph type).  
  - No intermediate rewards or chained clicks are triggered.  

```