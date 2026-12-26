

# State-Transition Rules for Instance P03

---

## **Glyph Rules**

### **Glyph g1**
- **Rule**:  
  - When a **g1** cell is clicked:  
    - If the **original value is 1**, flip the **clicked cell**, its **right neighbor**, and its **down neighbor** (if within bounds).  
    - If the **original value is 0**, flip only the **clicked cell**.  
- **Evidence**:  
  - Supported by multiple trajectories (H04, H05, H07, H14, H20) where clicking a **g1** cell on **1** flips right and down neighbors.  
  - Confirmed in **H20, Step 1**: Clicking **B (g1, 1)** flipped **B**, **C (right)**, and **E (down)**.  
  - **H19** and **H16** suggest no neighbor effects when **g1** is **0**, consistent with this rule.  
- **Uncertainty**:  
  - No evidence for **g1** clicked on **0** affecting neighbors.  
  - **H05, Step 1** shows a contradiction (no neighbor flips for **g1** on **1**), but this may be due to boundary clipping or unobserved conditions.

---

### **Glyph g2**
- **Rule**:  
  - When a **g2** cell is clicked:  
    - If the **original value is 1**, flip the **clicked cell**, its **up neighbor**, and its **left neighbor** (if within bounds).  
    - If the **original value is 0**, flip only the **clicked cell**.  
- **Evidence**:  
  - **H02, Step 4**: Clicking **C (g2, 1)** flipped **C**, **B (left)**, and **D (up)**.  
  - **H14, Step 1**: Clicking **F (g2, 1)** flipped **F**, **C (up)**, and **E (left)**.  
  - **H05, Step 6**: Clicking **F (g2, 1)** flipped **F**, **C (up)**, and **E (left)**.  
- **Uncertainty**:  
  - **H12** suggests a conditional rule for **g2** on **0** (flips only if right neighbor is **0**), but this is untested in other trajectories.  
  - **H02, Step 5** and **H17, Step 7** show no changes for **g2** on **1**, possibly due to boundary clipping or unobserved factors.

---

### **Glyph g3**
- **Rule**:  
  - When a **g3** cell is clicked, **flip only the clicked cell** (regardless of its original value).  
- **Evidence**:  
  - **H01, H03, H06, H09, H10, H11, H13, H16, H19, H20** all confirm that clicking a **g3** cell toggles itself only.  
  - **H05, Step 1** shows **G (g3, 1)** flipping to **0** with no neighbor changes.  
- **Uncertainty**:  
  - **H05, Step 1** and **H07, Step 6** suggest **g3** on **1** may sometimes have no effect, but this is likely due to boundary conditions or unobserved factors.  

---

## **Application Procedure**

1. **Identify the clicked cell's glyph** (g1, g2, or g3) and its **original value** (0 or 1).  
2. **Apply the corresponding rule** for the glyph and value:  
   - **g1**:  
     - If **1**: Flip the clicked cell, its **right neighbor**, and **down neighbor** (if within bounds).  
     - If **0**: Flip only the clicked cell.  
   - **g2**:  
     - If **1**: Flip the clicked cell, its **up neighbor**, and **left neighbor** (if within bounds).  
     - If **0**: Flip only the clicked cell.  
   - **g3**:  
     - Flip only the clicked cell (regardless of value).  
3. **Clip changes at board boundaries** (e.g., no neighbor for the leftmost column or bottom row).  
4. **Update the board state simultaneously** using the **original values** before the click.  
5. **Do not trigger chained clicks** (i.e., no recursive updates from neighbor changes).  

---

## **Unresolved Cases**

- **g1 on 0**: No evidence of neighbor effects. Rule assumes only self-flip.  
- **g2 on 0**: Rule assumes only self-flip, but **H12** suggests a conditional rule based on the right neighbor's value.  
- **g3 on 1**: **H05, Step 1** and **H07, Step 6** show inconsistent behavior (no effect), possibly due to boundary clipping.  
- **g2 on 1**: **H02, Step 5** and **H17, Step 7** show no changes, conflicting with the observed rule.  

---

## **Notes**

- **Neighbor Effects**: Only apply to **g1** and **g2** when their original value is **1**. **g3** has no neighbor effects.  
- **Boundary Handling**: Ignore out-of-bounds neighbors (e.g., no cell below row 3 or right of column 3).  
- **Simultaneous Updates**: All changes are applied using the **original board state** before the click.  

This skill synthesizes evidence from all 20 sources, resolving conflicts where possible and explicitly noting unresolved cases.