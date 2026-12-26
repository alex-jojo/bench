

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

---

## **Glyph g1 (Buttons: B, H, I)**  
### **Rule**  
- **If the clicked g1 cell is 1**:  
  - Flip the clicked cell.  
  - Flip the **right neighbor** (if within bounds).  
  - Flip the **down neighbor** (if within bounds).  
- **If the clicked g1 cell is 0**:  
  - Flip the clicked cell only.  

### **Evidence**  
- **Step 3**: Clicking **B (g1, 1)** flipped **B** (1→0) and **E** (down neighbor, 0→1).  
- **Step 4**: Clicking **H (g1, 1)** flipped **H** (1→0) and **I** (right neighbor, 0→1).  
- **Step 5**: Clicking **I (g1, 1)** flipped **I** (1→0) only (no right/down neighbors).  

### **Application**  
- For **g1 cells with value 1**, flip the cell and its **right/down neighbors** (if they exist).  
- For **g1 cells with value 0**, flip the cell only.  

---

## **Glyph g2 (Buttons: A, C, F)**  
### **Rule**  
- **If the clicked g2 cell is 1**:  
  - Flip the clicked cell.  
  - Flip the **left neighbor** (if within bounds).  
  - Flip the **up neighbor** (if within bounds).  
- **If the clicked g2 cell is 0**:  
  - Flip the clicked cell only.  

### **Evidence**  
- **Step 2**: Clicking **C (g2, 1)** flipped **C** (1→0) and **B** (left neighbor, 0→1).  
- **Step 4**: Clicking **A (g2, 1)** flipped **A** (1→0) only (no left/up neighbors).  
- **Step 5**: Clicking **F (g2, 1)** flipped **F** (1→0) and **E** (left neighbor, 0→1).  

### **Application**  
- For **g2 cells with value 1**, flip the cell and its **left/up neighbors** (if they exist).  
- For **g2 cells with value 0**, flip the cell only.  

---

## **Glyph g3 (Buttons: D, E, G)**  
### **Rule**  
- **Regardless of the clicked g3 cell's value (0 or 1)**:  
  - Flip the clicked cell only.  

### **Evidence**  
- **Step 1**: Clicking **E (g3, 1)** flipped **E** (1→0).  
- **Step 2**: Clicking **D (g3, 1)** flipped **D** (1→0).  
- **Step 5**: Clicking **D (g3, 0)** flipped **D** (0→1).  

### **Application**  
- For **g3 cells**, flip the cell regardless of its value. No neighbor interactions.  

---

## **Application Procedure**  
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - **g1**:  
     - If the cell is **1**, flip itself and the **right/down neighbors** (if they exist).  
     - If the cell is **0**, flip only itself.  
   - **g2**:  
     - If the cell is **1**, flip itself and the **left/up neighbors** (if they exist).  
     - If the cell is **0**, flip only itself.  
   - **g3**: Flip only the clicked cell.  
4. **Simultaneously update all affected cells** using the original board state before the click.  
5. **Clip boundary interactions** (e.g., ignore out-of-bounds neighbors).  

---

## **Unresolved Cases**  
- **g1 on edge cells**:  
  - Clicking a g1 cell on the rightmost column or bottom row only flips itself (no right/down neighbors).  
- **g2 on edge cells**:  
  - Clicking a g2 cell in column 1 or top row only flips itself (no left/up neighbors).  
- **g3 on edge cells**:  
  - No evidence of neighbor interactions; rule applies universally.  

---

## **Example Predictions**  
- **Clicking B (g1, 1)**:  
  - B (1→0), E (down neighbor, 0→1).  
- **Clicking C (g2, 1)**:  
  - C (1→0), B (left neighbor, 0→1).  
- **Clicking E (g3, 1)**:  
  - E (1→0).  

---

## **Note**  
This skill synthesizes rules from multiple sources, prioritizing evidence of neighbor interactions for g1 and g2 based on the clicked cell's value. g3 follows a simpler rule of toggling the clicked cell only. All rules assume simultaneous updates using the original board state and clip at boundaries.