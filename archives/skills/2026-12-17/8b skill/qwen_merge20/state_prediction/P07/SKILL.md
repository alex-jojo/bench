

# Skill for Instance P07: Button Transition Rules

## Glyph-Specific Rules

### **g1 (Buttons: C, G, I)**  
**Rule**: Clicking a g1 cell **flips its value** (0 ↔ 1).  
- **Evidence**: Clicking G (1→0), C (0→1), and I (0→1) in the trajectory confirms this behavior.  
- **Application**: Toggle the clicked cell’s value. **No neighbor effects** observed.  

---

### **g2 (Buttons: A, F, H)**  
**Rule**: Clicking a g2 cell **flips its value** (0 ↔ 1).  
- **Evidence**: Clicking H (1→0), A (1→0), and F (0→1) in the trajectory confirms this behavior.  
- **Application**: Toggle the clicked cell’s value. **No neighbor effects** observed.  

---

### **g3 (Buttons: B, D, E)**  
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell **and its left neighbor** (if it exists).  
- **If clicked cell is 0**: Flip the clicked cell **only**.  
- **Evidence**:  
  - Clicking B (1→0) flipped B and A (0→1).  
  - Clicking D (1→0) flipped D only (no left neighbor).  
  - Clicking E (0→1) flipped E only.  
- **Application**:  
  - For g3, check the clicked cell’s value. If 1, flip the cell and its left neighbor (if within bounds). If 0, flip only the cell.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked button (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (before the click).  
3. **Apply the glyph-specific rule**:  
   - **g1/g2**: Flip the clicked cell.  
   - **g3**:  
     - If value is **1**: Flip the cell and its left neighbor (if exists).  
     - If value is **0**: Flip the cell only.  
4. **Simultaneously update all cells** using the **original board state** (before the click).  
5. **Clip at boundaries**: Ignore neighbors outside the grid (e.g., no left neighbor for column 1).  

---

## Unresolved Cases  
- **g3 Neighbor Effects**: The rule assumes flipping the left neighbor when the clicked cell is 1, but no evidence exists for other neighbors (e.g., right, up, down).  
- **g1/g2 Neighbor Rules**: No observed neighbor interactions for g1 or g2, but some sources suggest potential hidden rules.  
- **Boundary Conditions**: Rules assume valid neighbors exist; edge cells (e.g., A, I, D, G) are handled by clipping.  

---

## Example Predictions  
- **Clicking B (g3, 1)**:  
  - B flips to 0.  
  - A flips to 1.  
- **Clicking D (g3, 1)**:  
  - D flips to 0.  
  - No left neighbor, so only D changes.  
- **Clicking E (g3, 0)**:  
  - E flips to 1.  
  - No neighbor changes.  

---

## Notes  
- **Consistency**: Rules for g1 and g2 are well-supported by evidence.  
- **g3 Complexity**: The rule for g3 is inferred from observed interactions and assumes left neighbor behavior.  
- **Boundary Handling**: Neighbors outside the grid are ignored.  

This skill applies to the provided trajectory and generalizes to new boards with the same glyph rules. Unresolved cases require further experimentation.