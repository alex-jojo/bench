---
name: state-prediction-p06-h02
description: |
  Provisional Skill for Instance P06
---

### Provisional Skill for Instance P06

#### **Glyph g1 (Buttons E, G, I)**
- **Observations**:  
  - Clicking **G** (g1) on value `1` toggles **G**, **H**, and **I** (from `111` to `000`).  
  - Clicking **E** (g1) on value `1` toggles **E**, **F**, and **I** (from `110` to `001`).  
  - Clicking **I** (g1) on value `0` (not observed in the trajectory) would require further data.  

- **Rule**:  
  When a **g1** button is clicked:  
  - If the clicked cell is `1`, toggle **itself**, the **cell to the right**, and the **cell diagonally down-right** (if within bounds).  
  - If the clicked cell is `0`, the rule is untested.  

- **Application**:  
  For a given g1 button, determine its value before the click. If it is `1`, toggle itself, the cell to the right, and the diagonally down-right cell (if valid).  

---

#### **Glyph g2 (Buttons A, C, H)**
- **Observations**:  
  - Clicking **C** (g2) on value `0` toggles **C** and **B** (from `00` to `11`).  
  - Clicking **H** (g2) on value `1` (not observed in the trajectory) would require further data.  

- **Rule**:  
  When a **g2** button is clicked:  
  - If the clicked cell is `0`, toggle **itself** and the **left neighbor**.  
  - If the clicked cell is `1`, the rule is untested.  

- **Application**:  
  For a given g2 button, determine its value before the click. If it is `0`, toggle itself and the left neighbor (if valid).  

---

#### **Glyph g3 (Buttons B, D, F)**
- **Observations**:  
  - Clicking **B** (g3) on value `1` toggles **B** only (from `1` to `0`).  
  - Clicking **D** (g3) on value `1` toggles **D** and **E** (from `11` to `00`).  
  - Clicking **F** (g3) on value `1` (not observed in the trajectory) would require further data.  

- **Rule**:  
  When a **g3** button is clicked:  
  - If the clicked cell is `1`, toggle **itself** and the **cell to the right** (if valid).  
  - However, **B** (g3) toggled only itself, while **D** (g3) toggled itself and the cell to the right. This inconsistency suggests the rule may depend on position or additional unobserved conditions.  

- **Application**:  
  For a given g3 button, determine its value before the click. If it is `1`, toggle itself and the cell to the right (if valid). Note that this rule is **partially supported** and requires further testing.  

---

### **Unresolved Cases**  
- **g1** and **g3** rules for `0` values are untested.  
- **g3**'s behavior on `1` (e.g., clicking **B** vs. **D**) is inconsistent, suggesting potential position-dependent rules or missing data.  

### **Summary**  
The rules for **g1** and **g2** are supported by the trajectory, while **g3**'s behavior requires additional observations to confirm. Apply the tested rules for `1` and `0` values, and note uncertainty where evidence is incomplete.
