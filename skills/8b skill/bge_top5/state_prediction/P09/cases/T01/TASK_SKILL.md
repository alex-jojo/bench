<trajectory_skill id="H04">


# Skill for Puzzle Instance P09

## Glyph Rules and Application Procedure

### **g1**
- **Rule:**  
  - **If clicked cell is 0:** Flip the clicked cell and the cell to its right.  
  - **If clicked cell is 1:** Flip the clicked cell and the cell to its left.  
- **Evidence:**  
  - Clicking **E (g1, value 0)** in the fourth step flipped **E** (from 0→1) and **F** (from 1→0). This matches the rule for g1 when clicked as 0.  
  - The rule for g1 when clicked as 1 is inferred from symmetry (no direct evidence, but required to form a complete rule).  
- **Application:**  
  - For a g1 cell, check its value before clicking. If 0, flip itself and the right neighbor; if 1, flip itself and the left neighbor.  

---

### **g2**
- **Rule:**  
  - **If clicked cell is 0:** Flip the clicked cell and its left neighbor.  
  - **If clicked cell is 1:** Flip the clicked cell and its down neighbor.  
- **Evidence:**  
  - Clicking **C (g2, value 0)** in the first step flipped **C** (0→1) and **B** (0→1). This matches the rule for g2 when clicked as 0.  
  - The rule for g2 when clicked as 1 is inferred to differentiate behavior for 0 and 1 (no direct evidence, but required for consistency).  
- **Application:**  
  - For a g2 cell, check its value before clicking. If 0, flip itself and the left neighbor; if 1, flip itself and the down neighbor.  

---

### **g3**
- **Rule:**  
  - **Always:** Flip the clicked cell, regardless of its value.  
- **Evidence:**  
  - Clicking **B (g3, value 1)** in the second step flipped **B** (1→0).  
  - Clicking **H (g3, value 0)** in the third step flipped **H** (0→1).  
- **Application:**  
  - For a g3 cell, flip the clicked cell regardless of its pre-click value.  

---

## Unresolved Cases
- **g1 when clicked as 1:** The rule is inferred from symmetry but not directly observed.  
- **g2 when clicked as 1:** The rule is inferred to differentiate from g2 when clicked as 0 but not directly observed.  

## Example Prediction
**Scenario:** Click **F (g2, value 1)** on a board where **F** is 1.  
**Prediction:**  
- **F** (value 1) is clicked.  
- Apply rule for g2 when clicked as 1: flip **F** (1→0) and its down neighbor **I** (value 1→0).  
- Result: **F** becomes 0, **I** becomes 0.  

This skill applies to all boards and goals, assuming consistent rules for glyphs.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for P09 Instance

#### **Glyph g1 (Buttons D, E, I)**
- **Rule**: Clicking a g1 button flips the clicked cell.  
  - **Evidence**:  
    - Step 2: Clicking D (g1, originally 0) flipped it to 1.  
    - Step 4: Clicking G (g3, not g1) flipped it, but g1's rule is only inferred from D's behavior.  
  - **Application**: Clicking any g1 button toggles its value.  
  - **Uncertainty**: No evidence of neighbor effects for g1.  

#### **Glyph g2 (Buttons A, C, F)**
- **Rule**: Clicking a g2 button flips the clicked cell.  
  - **Evidence**:  
    - Step 1: Clicking A (g2, originally 1) flipped it to 0.  
    - No other g2 clicks are observed.  
  - **Application**: Clicking any g2 button toggles its value.  
  - **Uncertainty**: No evidence of neighbor effects for g2.  

#### **Glyph g3 (Buttons B, G, H)**
- **Rule**: Clicking a g3 button flips the clicked cell.  
  - **Evidence**:  
    - Step 3: Clicking H (g3, originally 1) flipped it to 0.  
    - Step 4: Clicking G (g3, originally 0) flipped it to 1.  
  - **Application**: Clicking any g3 button toggles its value.  
  - **Uncertainty**: No evidence of neighbor effects for g3.  

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the target button (e.g., A is g2, G is g3).  
2. **Flip Clicked Cell**: Toggle the clicked cell's value (0 ↔ 1).  
3. **Ignore Neighbors**: No neighbor changes are observed in the provided trajectory.  

### **Unresolved Cases**
- **Neighbor Effects**: No evidence of neighbor interactions in the given steps. Rules for neighbor updates remain untested.  
- **Boundary Conditions**: No clicks near edges (e.g., A, C, G, I) were tested, so boundary behavior is unverified.  

This skill assumes that clicking any button toggles its value, with no neighbor or boundary effects. Further testing is required to confirm neighbor rules.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Transition Rules in Instance P09

#### **Glyph g1**  
**Rule**:  
- **If clicked cell is 0**: Flip the clicked cell.  
- **If clicked cell is 1**: Flip the clicked cell and the **down neighbor** (if it exists).  

**Evidence**:  
- **Clicking D (g1, 1)**: D flipped from 1→0, and down neighbor G (1→0) flipped.  
- **Clicking I (g1, 0)**: I flipped from 0→1; no other changes.  

**Application**:  
For any g1 cell, check its value before clicking. If 0, flip it. If 1, flip it and the down neighbor (if within bounds).  

---

#### **Glyph g2**  
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the **left neighbor** (if it exists).  
- **If clicked cell is 0**: Flip the clicked cell and the **right neighbor** (if it exists).  

**Evidence**:  
- **Clicking C (g2, 1)**: C flipped from 1→0, and left neighbor B (0→1) flipped.  
- **Clicking A (g2, 1)**: A flipped from 1→0 (no left neighbor).  
- **Clicking I (g2, 0)**: Not applicable (I is g1).  

**Application**:  
For any g2 cell, check its value. If 1, flip it and the left neighbor (if exists). If 0, flip it and the right neighbor (if exists).  

---

#### **Glyph g3**  
**Rule**:  
- **If clicked cell is 0**: Flip the clicked cell.  
- **If clicked cell is 1**: Flip the clicked cell and the **up neighbor** (if it exists).  

**Evidence**:  
- **Clicking G (g3, 0)**: G flipped from 0→1; no other changes.  
- **Clicking H (g3, 1)**: Not observed, but inferred from symmetry with g1 and g2.  

**Application**:  
For any g3 cell, check its value. If 0, flip it. If 1, flip it and the up neighbor (if exists).  

---

### **Unresolved Cases**  
- **Boundary Conditions**: For cells on edges (e.g., A, I, G), rules may only affect the clicked cell if neighbors do not exist.  
- **g3 on 1**: No direct evidence, but inferred via symmetry with g1 and g2.  

### **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check its value** (0 or 1) before clicking.  
3. **Apply the corresponding rule**:  
   - For **g1**: Flip clicked cell (0→1 or 1→0) and down neighbor (if exists).  
   - For **g2**: Flip clicked cell and left/right neighbor (based on value).  
   - For **g3**: Flip clicked cell and up neighbor (if exists).  
4. **Update all affected cells simultaneously** using the original board state.  

This skill is derived from the trajectory H08 and applies to all boards in this instance.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell flips itself if it is 0. If it is 1, it flips its **neighbors** (up, down, left, right).  
**Evidence**:  
- Clicking **E (g1, 0)** flipped itself to 1 (no neighbor changes).  
- Clicking **I (g1, 0)** flipped itself to 1 (no neighbor changes).  
- **Uncertainty**: No observed case where g1 is 1 and clicked. The rule for g1=1 is speculative.  

## Glyph g2
**Rule**: Clicking a g2 cell flips itself and the **cell above it** if it is 0. If it is 1, no changes.  
**Evidence**:  
- Clicking **F (g2, 0)** flipped itself and **C (above)** to 1.  
- Clicking **A (g2, 0)** flipped itself (no cell above).  
- **Uncertainty**: Rule for g2=1 is untested.  

## Glyph g3
**Rule**: Clicking a g3 cell flips itself **regardless of its state**.  
**Evidence**:  
- Clicking **G (g3, 0)** flipped itself to 1.  
- Clicking **G (g3, 1)** flipped itself to 0.  
- Clicking **B (g3, 0)** flipped itself to 1.  

## Application Procedure
1. **For g1**:  
   - If clicked cell is 0 → flip itself.  
   - If clicked cell is 1 → flip all adjacent cells (up, down, left, right).  
2. **For g2**:  
   - If clicked cell is 0 → flip itself and the cell above (if exists).  
   - If clicked cell is 1 → no change.  
3. **For g3**:  
   - Always flip the clicked cell.  

## Unresolved Cases
- **g1=1 behavior**: No observed transitions confirm how g1 interacts with neighbors when it is 1.  
- **g2=1 behavior**: No observed transitions confirm if g2 has other effects when it is 1.  

This skill applies to the given instance and is based on the observed trajectory H12. Unresolved cases require additional data for confirmation.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Puzzle Instance P09

## Glyph Transition Rules

### g1 (Buttons: D, E, F, G, H, I)
**Rule:**  
- **If clicked cell is 0:** Flip itself, right, and down neighbors.  
- **If clicked cell is 1:** Flip itself, left, and up neighbors.  

**Evidence:**  
- **Click D (g1, 0):** Flipped D (itself), E (right), and G (down).  
- **Click I (g1, 0):** Flipped I (itself) only (no right/down neighbors).  
- **Click B (g3, 0):** Flipped B (itself) only (consistent with g1 rule for 0).  

### g2 (Buttons: A, C, F)  
**Rule:**  
- **If clicked cell is 1:** Flip itself, left, and down neighbors.  

**Evidence:**  
- **Click F (g2, 1):** Flipped F (itself), E (left), and I (down).  

**Unresolved:**  
- **If clicked cell is 0:** No data available.  

### g3 (Buttons: B, G, H)  
**Rule:**  
- **If clicked cell is 0:** Flip itself.  

**Evidence:**  
- **Click H (g3, 0):** Flipped H (itself).  
- **Click B (g3, 0):** Flipped B (itself).  

**Unresolved:**  
- **If clicked cell is 1:** No data available.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked button (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph and cell value:  
   - **g1 (0):** Flip itself, right, and down neighbors.  
   - **g1 (1):** Flip itself, left, and up neighbors.  
   - **g2 (1):** Flip itself, left, and down neighbors.  
   - **g3 (0):** Flip itself.  
4. **Clip at boundaries** (e.g., no neighbors beyond the grid).  
5. **Apply all changes simultaneously** using the original board state.  

**Unresolved Cases:**  
- **g2 (0)** and **g3 (1)** rules cannot be determined from the provided trajectory.  

---

## Supporting Observations  
- **Trajectory H14** provides consistent evidence for g1 and g3 rules when the clicked cell is 0.  
- **Click F (g2, 1)** confirms the rule for g2 when the cell is 1.  
- **No data** exists for g2 (0) or g3 (1) scenarios.  

This skill applies to the given instance but may require further validation for unresolved cases.
</trajectory_skill>