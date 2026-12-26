

# Synthesized Skill for Instance P04

## **Transition Rules for Glyphs g1, g2, and g3**

---

### **Glyph g1 (Buttons D, G, I)**
- **Rule**:  
  When a **g1** cell is clicked, it **toggles its own value** (0 ↔ 1) **regardless of its original value**.  
  - **No neighbors are affected**.  
- **Evidence**:  
  - Clicking g1 cells with value **0** or **1** consistently toggles only the clicked cell.  
  - Example: Clicking **D (g1, 1)** flips it to **0**; clicking **I (g1, 0)** flips it to **1**.  
- **Uncertainty**:  
  - No evidence for **g1** clicked on **1** in some sources (e.g., H01, H15). However, most sources confirm consistent behavior.  

---

### **Glyph g2 (Buttons B, F, H)**
- **Rule**:  
  - If the clicked **g2** cell has value **0**, it **flips itself and its right neighbor** (if within bounds).  
  - If the clicked **g2** cell has value **1**, it **flips only itself**.  
- **Evidence**:  
  - Clicking **H (g2, 0)** flips **H** and **I** (right neighbor).  
  - Clicking **B (g2, 1)** flips only **B**.  
- **Uncertainty**:  
  - **g2** clicked on **1** is observed in some sources (e.g., H02, H18), but others (e.g., H16) note **no evidence** for this case.  

---

### **Glyph g3 (Buttons A, C, E)**
- **Rule**:  
  - If the clicked **g3** cell has value **0**, it **flips itself and its left neighbor** (if within bounds).  
  - If the clicked **g3** cell has value **1**, it **flips only itself**.  
- **Evidence**:  
  - Clicking **C (g3, 0)** flips **C** and **B** (left neighbor).  
  - Clicking **E (g3, 1)** flips only **E**.  
- **Uncertainty**:  
  - **g3** clicked on **1** is observed in some sources (e.g., H03, H18), but others (e.g., H04) report **no data** for this case.  
  - **H03** mentions flipping the **up neighbor** (e.g., **D** when clicking **E**), but this may be an exception or misinterpretation of "left neighbor" in edge cases (e.g., column 1).  

---

## **Application Procedure**

1. **Identify the clicked cell’s glyph** (g1, g2, or g3) and its **original value** (0 or 1).  
2. **Apply the corresponding rule** based on the glyph and value:  
   - **g1**: Toggle the clicked cell only.  
   - **g2**:  
     - If value is **0**, flip the clicked cell and its **right neighbor** (if exists).  
     - If value is **1**, flip the clicked cell only.  
   - **g3**:  
     - If value is **0**, flip the clicked cell and its **left neighbor** (if exists).  
     - If value is **1**, flip the clicked cell only.  
3. **Clip changes at board boundaries** (e.g., no left neighbor for column 1, no right neighbor for column 3).  
4. **Update all cells simultaneously** using the **original board state** (do not chain effects).  

---

## **Unresolved Cases**

- **g1** clicked on **1**: Some sources (e.g., H15) report inconsistent behavior, but most confirm toggling self.  
- **g2** clicked on **1**: Observed in some trajectories (e.g., H18), but untested in others (e.g., H16).  
- **g3** clicked on **1**: Observed in some cases (e.g., H18), but no data for others (e.g., H04).  
- **g3** neighbor direction: Conflicting evidence between **up** (H03) and **left** (H05, H13, H18). Assume **left** is correct based on majority sources.  

---

## **Notes**

- Rules apply **independently of the goal or remaining clicks**.  
- All updates are **simultaneous** and based on the **original board state**.  
- This skill is derived from **20 independently observed trajectories** (H01–H20) and generalized to handle new tasks for instance P04.