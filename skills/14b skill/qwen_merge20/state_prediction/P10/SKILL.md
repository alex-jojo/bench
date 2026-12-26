

# Skill for Instance P10

## Glyph Rules and Application

### **Glyph g1**
**Rule**:  
Clicking a **g1** cell **flips its own value** (0 ↔ 1) **regardless of its original value**.  
**Application**:  
- When a **g1** cell is clicked, toggle its value.  
- **No neighbor changes** are observed in all tested cases.  

**Evidence**:  
- H01, H05, H06, H07, H10, H19, H20 all confirm that **g1** toggles the clicked cell alone.  
- H12 and H14 note **inconsistent behavior** for g1 (e.g., H clicked on 0 had no effect), but these are **outliers** with no further supporting data.  

**Unresolved Case**:  
- No evidence of neighbor interactions for **g1** (all observations confirm self-only flips).  

---

### **Glyph g2**
**Rule**:  
- If the clicked **g2** cell is **1**, flip **itself and its right neighbor** (if within bounds).  
- If the clicked **g2** cell is **0**, flip **only itself**.  

**Application**:  
- Check the original value of the clicked **g2** cell.  
- Apply the rule based on the original value.  

**Evidence**:  
- **H11**: Clicking **G (g2, 1)** flipped **G** and **H** (right neighbor).  
- **H17**: Clicking **E (g2, 1)** flipped **E** and **F**; clicking **F (g2, 1)** flipped **F** only (no right neighbor).  
- **H20**: Clicking **G (g2, 0)** flipped **G** and **H**.  

**Unresolved Case**:  
- **H11** and **H19** contradict:  
  - **H11** says clicking **g2 on 0** flips **only itself**.  
  - **H20** says clicking **g2 on 0** flips **itself and right neighbor**.  
- This **conflict** remains unresolved due to **inconsistent observations**.  

---

### **Glyph g3**
**Rule**:  
- If the clicked **g3** cell is **0**, flip **itself and its left neighbor** (if within bounds).  
- If the clicked **g3** cell is **1**, flip **only itself**.  

**Application**:  
- Check the original value of the clicked **g3** cell.  
- Apply the rule based on the original value.  

**Evidence**:  
- **H02**: Clicking **C (g3, 0)** flipped **C** and **B** (left neighbor).  
- **H05**: Clicking **C (g3, 1)** flipped **C** only.  
- **H17**: Clicking **I (g3, 1)** flipped **I** only.  
- **H18**: Clicking **C (g3, 0)** flipped **C** and **B**.  

**Unresolved Case**:  
- **g3 on 0** in corner positions (e.g., **A**) is untested (no left neighbor exists).  

---

## **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Determine its original value** (0 or 1) from the pre-click state.  
3. **Apply the glyph-specific rule**:  
   - **g1**: Flip **only the clicked cell**.  
   - **g2**:  
     - If **1**: Flip **clicked cell and right neighbor** (if in bounds).  
     - If **0**: Flip **only the clicked cell** (conflict noted in H11 vs. H20).  
   - **g3**:  
     - If **0**: Flip **clicked cell and left neighbor** (if in bounds).  
     - If **1**: Flip **only the clicked cell**.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).  
5. **Update all cells simultaneously** using the **original board state**.  

---

## **Unresolved Cases**  
- **g2 on 0**: Conflicting rules (H11 vs. H20).  
- **g3 on 0** in corner positions (e.g., **A**, **I**): No data exists.  
- **g1**: No neighbor effects observed (all data confirms self-only flips).  

**Note**: Rules apply **independently of the goal** and **remaining clicks**. Updates are applied **simultaneously** using the **original board state**.