

# Synthesized Skill for Instance P03

---

## **Glyph g1**  
### **Rule**  
Clicking a **g1** cell toggles **itself** regardless of its value (0 ↔ 1).  
- **If the cell is 1**, it may also toggle the **cell to the right** (if within bounds) **or the cell below** (if within bounds), depending on position.  

### **Evidence**  
- **Toggle Self**:  
  - Step 3 (H01): Clicking I (g1, 1) → toggled to 0.  
  - Step 2 (H04): Clicking B (g1, 0) → toggled to 1.  
  - Step 5 (H18): Clicking H (g1, 1) → toggled to 0.  
- **Neighbor Effects (1 → 0)**:  
  - Step 3 (H04): Clicking B (g1, 1) → toggled E (below) to 0.  
  - Step 6 (H04): Clicking H (g1, 1) → toggled I (right) to 0.  
  - Step 1 (H07): Clicking H (g1, 1) → toggled I (right) and E (below).  

### **Application**  
1. Click a **g1** cell.  
2. **Always toggle itself**.  
3. **If the cell is 1**, **toggle the cell to the right** (if column < 3) **or the cell below** (if row < 3).  
   - **Example**: Clicking B (row 1, column 2) toggles E (row 2, column 2) if 1.  
   - **Example**: Clicking H (row 3, column 2) toggles I (column 3) if 1.  
4. **Clip at board boundaries** (no effect beyond row 3 or column 3).  

### **Uncertainty**  
- **Neighbor toggling** (right or below) is **partially supported** but **position-dependent**.  
- **No evidence** for g1 toggling both right and below simultaneously (e.g., H07 Step 1).  
- **Unconfirmed**: Behavior when g1 is 0 (no neighbor effects observed).  

---

## **Glyph g2**  
### **Rule**  
Clicking a **g2** cell toggles **itself** regardless of its value (0 ↔ 1).  

### **Evidence**  
- **Toggle Self**:  
  - Step 4 (H01): Clicking C (g2, 0) → toggled to 1.  
  - Step 8 (H05): Clicking A (g2, 0) → toggled to 1.  
  - Step 1 (H16): Clicking C (g2, 0) → toggled to 1.  
- **No Neighbor Effects**:  
  - All observed g2 clicks (H01, H05, H16) show **no changes to neighboring cells**.  

### **Application**  
1. Click a **g2** cell.  
2. **Toggle itself only** (0 ↔ 1).  
3. **No changes to neighbors**.  

### **Uncertainty**  
- **Unconfirmed**: Behavior when g2 is 1 (no evidence of neighbor effects).  
- **Unconfirmed**: Whether g2 toggles itself when 1 (only tested for 0).  

---

## **Glyph g3**  
### **Rule**  
Clicking a **g3** cell toggles **itself** regardless of its value (0 ↔ 1).  

### **Evidence**  
- **Toggle Self**:  
  - Step 1 (H03): Clicking G (g3, 0) → toggled to 1.  
  - Step 2 (H03): Clicking D (g3, 1) → toggled to 0.  
  - Step 5 (H05): Clicking E (g3, 0) → toggled to 1.  
- **No Neighbor Effects**:  
  - All observed g3 clicks (H03, H05, H16) show **no changes to neighboring cells**.  

### **Application**  
1. Click a **g3** cell.  
2. **Toggle itself only** (0 ↔ 1).  
3. **No changes to neighbors**.  

### **Uncertainty**  
- **Unconfirmed**: Behavior when g3 is 1 (only one observed example).  
- **Unconfirmed**: Potential for neighbor effects (e.g., H03 Step 6: clicking G (g3, 0) toggled D (above), but this is untested).  

---

## **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its pre-click value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - **g1**: Toggle itself. If value is 1, toggle right or below (clip at boundaries).  
   - **g2**: Toggle itself only.  
   - **g3**: Toggle itself only.  
4. **Apply all changes simultaneously** using the original board state.  
5. **Clip changes at board boundaries** (no out-of-bounds effects).  

---

## **Unresolved Cases**  
- **g1**:  
  - Neighbor toggling (right or below) is **position-dependent** but **not fully confirmed**.  
  - Behavior when g1 is 0 (no neighbor effects observed).  
- **g2**:  
  - Behavior when g2 is 1 (no evidence of toggling or neighbor effects).  
- **g3**:  
  - Behavior when g3 is 1 (only one observed example).  
  - Potential for neighbor effects (e.g., H03 Step 6) is **untested**.  

---

## **Notes**  
- Rules apply **independently of the goal** and **remaining clicks**.  
- **No chained clicks** are triggered.  
- **All changes are applied simultaneously** using the **original board state** before the click.