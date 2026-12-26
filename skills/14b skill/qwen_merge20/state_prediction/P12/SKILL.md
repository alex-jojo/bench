

# Unified Skill for Instance P12: State-Transition Rules for Glyphs g1, g2, and g3

---

## **Glyph g1 Transition Rules**

### **Rule Application**
- **When clicked on 0**:
  - **Flip the clicked cell**.
  - **Flip the cell directly below** (down neighbor) **if within bounds**.
- **When clicked on 1**:
  - **Flip the clicked cell**.
  - **Flip the cell to the right** (right neighbor) **if within bounds**.

### **Evidence & Inference**
- **Consistent Observations**:
  - Clicking **B (g1, 0)** flipped **B** and **E** (down neighbor) [H01, H06].
  - Clicking **F (g1, 0)** flipped **F** and **I** (down neighbor) [H06].
  - Clicking **B (g1, 1)** flipped **B** and **C** (right neighbor) [H09].
- **Uncertainty**:
  - No data for **g1 clicked on 1** with a **down neighbor** (e.g., does it flip both right and down?).

### **Application Procedure**
1. Check the clicked **g1** cell's original value (0 or 1).
2. If **0**: Flip the cell and its **down neighbor** (if exists).
3. If **1**: Flip the cell and its **right neighbor** (if exists).
4. **Clip changes at board boundaries** (e.g., no flip for cells in the bottom row or rightmost column).

---

## **Glyph g2 Transition Rules**

### **Rule Application**
- **When clicked on 0**:
  - **Flip the clicked cell**.
  - **Flip the up neighbor** (if exists).
- **When clicked on 1**:
  - **Flip the clicked cell**.
  - **Flip the left neighbor** (if exists).

### **Evidence & Inference**
- **Consistent Observations**:
  - Clicking **D (g2, 0)** flipped **D** and **A** (up neighbor) [H01, H19].
  - Clicking **E (g2, 1)** flipped **E** and **D** (left neighbor) [H19].
  - Clicking **A (g2, 0)** flipped **A** only (no up neighbor) [H04].
- **Uncertainty**:
  - **Conflicting data**: Some sources suggest flipping **up and left neighbors** when g2 is 0 [H19], while others suggest only up [H04, H17].

### **Application Procedure**
1. Check the clicked **g2** cell's original value (0 or 1).
2. If **0**:
   - Flip the cell and its **up neighbor** (if exists).
3. If **1**:
   - Flip the cell and its **left neighbor** (if exists).
4. **Clip changes at board boundaries** (e.g., no flip for top-row or leftmost-column cells).

---

## **Glyph g3 Transition Rules**

### **Rule Application**
- **When clicked on 0 or 1**:
  - **Flip the clicked cell only**.
  - **No neighbor changes**.

### **Evidence & Inference**
- **Consistent Observations**:
  - Clicking **C (g3, 0)**, **G (g3, 0)**, and **H (g3, 1)** flipped only the clicked cell [H04, H05, H09].
- **Uncertainty**:
  - No data for **g3 clicked on 1** (behavior remains untested).

### **Application Procedure**
1. Clicking any **g3** cell:
   - **Flip the clicked cell only**, regardless of its original value (0 or 1).
   - **No neighbor changes**.

---

## **Application Procedure (General)**

1. **Identify the clicked cell's glyph** (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1) using the board state **before** the click.
3. **Apply the corresponding rule** for the glyph and value:
   - **g1**:
     - 0 → Flip clicked cell and down neighbor.
     - 1 → Flip clicked cell and right neighbor.
   - **g2**:
     - 0 → Flip clicked cell and up neighbor.
     - 1 → Flip clicked cell and left neighbor.
   - **g3**:
     - 0 or 1 → Flip clicked cell only.
4. **Clip changes at board boundaries** (ignore out-of-bounds neighbors).
5. **Update all cells simultaneously** using the original board state (no chained effects).

---

## **Unresolved Cases & Uncertainties**

1. **g1**:
   - **When clicked on 1**: No data confirms whether the **down neighbor** is also flipped (e.g., in H01, clicking B (1) flipped right neighbor C but not down neighbor E). This may be a boundary condition or untested rule.
2. **g2**:
   - **When clicked on 0**: Conflicting rules between flipping **up only** [H04] vs. **up and left** [H19]. Further testing needed to resolve.
3. **g3**:
   - **When clicked on 1**: No observed data; behavior remains unknown.
4. **g2 when clicked on 1 with non-1 neighbors**: No examples where left neighbor is 0 (e.g., would it flip?).

---

## **Notes**
- Rules are based on **observed transitions** in the provided trajectory. Unresolved cases require further testing.
- **Terminal reward** is evaluated only at the end of the episode, independent of intermediate steps.
- All changes are applied **simultaneously** using the **original board state** (no chained clicks).