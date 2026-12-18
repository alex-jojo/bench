

# Skill for P07: Unified Transition Rules for Glyphs g1, g2, g3

## **Application Procedure**  
1. **Identify the glyph** of the clicked button (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1) before the click.  
3. **Apply the glyph-specific rule**:  
   - **g1**: Flip the clicked cell.  
   - **g2**: Flip the clicked cell.  
   - **g3**:  
     - If the clicked cell is **1**, flip the clicked cell and its **left neighbor** (if it exists).  
     - If the clicked cell is **0**, flip the clicked cell only.  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip boundary conditions**: Ignore out-of-bounds neighbors.  

---

## **Glyph-Specific Rules**  

### **g1 (Buttons: C, G, I)**  
- **Rule**: Clicking a g1 cell **flips its value** (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Clicking **G (1)** → flipped to 0.  
  - Clicking **C (0)** → flipped to 1.  
  - No observed neighbor interactions.  
- **Application**: Always flip the clicked g1 cell.  

### **g2 (Buttons: A, F, H)**  
- **Rule**: Clicking a g2 cell **flips its value** (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Clicking **H (1)** → flipped to 0.  
  - Clicking **F (0)** → flipped to 1.  
  - No observed neighbor interactions.  
- **Application**: Always flip the clicked g2 cell.  

### **g3 (Buttons: B, D, E)**  
- **Rule**:  
  - If the clicked cell is **1**, flip the cell and its **left neighbor** (if it exists).  
  - If the clicked cell is **0**, flip the cell only.  
- **Evidence**:  
  - Clicking **B (1)** → flipped B (1→0) and A (0→1).  
  - Clicking **D (1)** → flipped D (1→0) (no left neighbor).  
  - Clicking **E (0)** → flipped E (0→1).  
- **Application**: Flip the clicked cell; if value is 1, also flip the left neighbor (if exists).  

---

## **Unresolved Cases**  
1. **g3 Neighbor Interactions**:  
   - The rule for g3 assumes left neighbor flips when the cell is 1. However, no evidence confirms this for all cases (e.g., right neighbor flips or other directions).  
   - **Boundary Cases**: If a g3 cell is on the leftmost column (e.g., A), no left neighbor exists, so only the cell is flipped.  

2. **g1/g2 Neighbor Interactions**:  
   - Some sources suggest g1/g2 may flip neighbors under specific conditions (e.g., g1 flipping down-right, g2 flipping right), but these are not consistently supported by the trajectory.  
   - **Boundary Cases**: For edge cells (e.g., A, I), neighbor interactions are clipped.  

3. **g3 Rule Ambiguity**:  
   - The rule for g3 is partially supported by the trajectory but lacks full validation. Further experiments are needed to confirm neighbor behavior.  

---

## **Notes**  
- All rules apply **simultaneously** using the original board state.  
- **No chained clicks** or intermediate rewards are triggered.  
- The skill assumes **no neighbor interactions** for g1 and g2 unless explicitly stated.  

This skill synthesizes the most consistent rules from the provided sources while highlighting unresolved cases for clarity and future exploration.