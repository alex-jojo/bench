

# State-Transition Rules for Glyphs g1, g2, and g3 in Instance P04

## **Supported Rules**

### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0 ↔ 1).  
- **Neighbor Effects**: **No neighbors are affected**.  
- **Evidence**: Clicking g1 cells (A, G, I) always flips the cell independently of neighbors.  
- **Uncertainty**: No data for g1 when clicked on a cell with neighbors that change.

### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0 ↔ 1).  
- **Neighbor Effects**:  
  - If the clicked cell is **1**, flip the **right neighbor** (1 → 0).  
  - If the clicked cell is **0**, flip the **left neighbor** (1 → 0).  
- **Evidence**:  
  - Clicking B (g2, 1) → 0 and C (right neighbor) → 1.  
  - Clicking H (g2, 0) → 1 and G (left neighbor) → 0.  
- **Uncertainty**: No data for g2 when clicked on a cell with value 1 (only observed flipping 1 → 0 in Step 3).

### **Glyph g3**
- **Rule**: When clicked, the cell **flips** (0 ↔ 1).  
- **Neighbor Effects**:  
  - If the clicked cell is **1**, flip the **left neighbor** (1 → 0) and the **down neighbor** (1 → 0).  
  - If the clicked cell is **0**, flip the **left neighbor** (1 → 0).  
- **Evidence**:  
  - Clicking C (g3, 1) → 0, B (left) → 1, D (down) → 0.  
  - Clicking A (g3, 1) → 0, B (left) → 1, D (down) → 0.  
- **Uncertainty**: No data for g3 when clicked on a cell with value 0 (only observed flipping 1 → 0 in Step 1).

---

## **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Apply the rule for the glyph and cell value**:  
   - **g1**: Flip the clicked cell. No neighbors are modified.  
   - **g2**:  
     - If clicked cell is **1**: Flip the cell and the **right neighbor** (1 → 0).  
     - If clicked cell is **0**: Flip the cell and the **left neighbor** (1 → 0).  
   - **g3**:  
     - If clicked cell is **1**: Flip the cell, **left neighbor** (1 → 0), and **down neighbor** (1 → 0).  
     - If clicked cell is **0**: Flip the cell and the **left neighbor** (1 → 0).  
4. **Apply changes simultaneously** using the original board state before the click.  
5. **Clip at boundaries** (e.g., no cells beyond the grid).  

---

## **Unresolved Cases**

- **g2**:  
  - No data for g2 when clicked on a cell with value 1 (only observed flipping 1 → 0 in Step 3).  
  - Uncertainty about behavior at board edges (e.g., clicking a cell in the rightmost column with no right neighbor).  

- **g3**:  
  - No data for g3 when clicked on a cell with value 0 (only observed flipping 1 → 0 in Step 1).  
  - Uncertainty about behavior at board edges (e.g., clicking a cell in the top row with no down neighbor).  

- **g1**:  
  - No data for g1 when clicked on a cell with neighbors that change.  

---

## **Evidence from Trajectory**

- **g1**: Confirmed by steps 3, 6, and 7 (neighbors unaffected).  
- **g2**: Confirmed by steps 1, 2, and 5 (neighbors affected based on cell value).  
- **g3**: Confirmed by steps 1, 4, and 6 (neighbors affected based on cell value).  

---

## **Notes**

- Rules are derived from the observed trajectory and apply independently of the goal or remaining clicks.  
- The rules for g2 and g3 are based on the most consistent evidence from the sources.  
- Unresolved cases may depend on the clicked cell's position (e.g., corners vs. edges).  

This skill synthesizes the most supported rules from the provided sources and applies them to the instance P04.