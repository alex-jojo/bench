

# Skill for P02: Unified Transition Rules for Glyphs g1, g2, g3

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., A = g1, B = g3, etc.).  
2. **Check the original value** of the clicked cell (0 or 1) **before** the click.  
3. **Apply the rule for the glyph**:  
   - **For g1**:  
     - If the clicked cell is **1**, flip itself **and the cell directly below** (if it exists).  
     - If the clicked cell is **0**, flip only itself.  
   - **For g2**:  
     - Always flip the clicked cell (0 → 1 or 1 → 0).  
   - **For g3**:  
     - If the clicked cell is **1**, flip itself **and the cell directly to the right** (if it exists).  
     - If the clicked cell is **0**, flip only itself.  
4. **Simultaneously update** all affected cells using the **original board state** (pre-click values).  
5. **Clip at boundaries**: If a neighbor is out of bounds (e.g., no cell below a bottom-row g1), skip it.  

---

## **Conditional Rules**
### **Glyph g1**  
- **Rule**: Clicking a g1 cell toggles itself. If the clicked cell was **1**, it also toggles the cell directly below it (if within bounds).  
- **Evidence**:  
  - Clicking **A (g1, 1)** flipped A and D (step 4).  
  - Clicking **H (g1, 1)** flipped H and I (step 5).  
  - Clicking **F (g1, 0)** flipped F only (step 6).  
- **Unresolved**: No data for g1 cells at the bottom row (e.g., G, H, I) when clicked as 1.  

### **Glyph g2**  
- **Rule**: Clicking a g2 cell always toggles itself.  
- **Evidence**:  
  - Clicking **C (g2, 1)** flipped C (step 1).  
  - Clicking **D (g2, 1)** flipped D (step 4).  
  - Clicking **E (g2, 0)** flipped E (step 3).  
- **Unresolved**: No observed neighbor effects for g2.  

### **Glyph g3**  
- **Rule**: Clicking a g3 cell toggles itself. If the clicked cell was **1**, it also toggles the cell directly to the right (if within bounds).  
- **Evidence**:  
  - Clicking **B (g3, 1)** flipped B and C (step 2).  
  - Clicking **G (g3, 1)** flipped G and H (step 6).  
  - Clicking **I (g3, 0)** flipped I only (step 2).  
- **Unresolved**: No data for g3 cells at the rightmost column (e.g., C, F, I) when clicked as 1.  

---

## **Unresolved Cases**
1. **Boundary Behavior**:  
   - For g1 cells in the bottom row (G, H, I), the "below" neighbor does not exist.  
   - For g3 cells in the rightmost column (C, F, I), the "right" neighbor does not exist.  
   - These cases are handled by ignoring out-of-bounds neighbors.  
2. **Neighbor Interaction Consistency**:  
   - Some sources (e.g., H02, H11) suggest g1/g3 affect neighbors, while others (e.g., H05, H15) do not.  
   - The current rule assumes neighbor effects **only when the clicked cell is 1**, based on observed data.  
3. **Rule Conflicts**:  
   - No direct conflicts in the provided trajectory. All rules apply independently of the board state or goal.  

---

## **Example Predictions**
- **Clicking G (g3, 1)**: G flips to 0, and H flips to 0 (if H exists).  
- **Clicking E (g2, 0)**: E flips to 1 (no neighbor changes).  
- **Clicking A (g1, 1)**: A flips to 0, and D flips to 1 (if D exists).  

---

## **Notes**
- All rules are applied **simultaneously** using the **original board state**.  
- Neighbor interactions (e.g., flipping below/right) are **optional** and depend on the clicked cell's value.  
- This skill is derived from the provided trajectory and applies to all boards in the instance. Further testing is required to resolve unresolved cases.