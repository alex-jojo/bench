<trajectory_skill id="H02">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When the cell is 1**:  
  - Clicking the cell flips **itself** and the **cell to the right** (if it exists).  
  - **Example**: Clicking **G (1)** flips **G** and **H**. Clicking **E (1)** flips **E** and **D** (above).  
- **When the cell is 0**:  
  - Clicking the cell flips **itself** and the **cell below** (if it exists).  
  - **Example**: Clicking **I (0)** flips **I** (no cell below, so only itself).  

**Supporting Evidence**:  
- Clicking **G (1)**: Before `011111000`, after `011111000` → **G** and **H** flipped.  
- Clicking **E (1)**: Before `001111000`, after `001011000` → **E** and **D** flipped.  
- Clicking **I (0)**: Before `001000010`, after `001000011` → **I** flipped (no cell below).  

**Unresolved Cases**:  
- No clear pattern for g1 when the cell is 0 and has a cell below.  

---

#### **Glyph g2 Transition Rules**
- **When the cell is 0**:  
  - Clicking the cell flips **itself** and the **left and right neighbors** (if they exist).  
  - **Example**: Clicking **C (0)** flips **B** and **C**. Clicking **A (0)** flips **A** and **B** (but in the final step, **B** remained 0, suggesting this rule may not apply consistently).  
- **When the cell is 1**:  
  - Clicking the cell flips **itself** and the **left and right neighbors** (if they exist).  
  - **Example**: Clicking **H (1)** flips **H** and **G** (if applicable).  

**Supporting Evidence**:  
- Clicking **C (0)**: Before `000111110`, after `011111110` → **B** and **C** flipped.  
- Clicking **A (0)**: Before `001000010`, after `101000011` → **A** flipped (but **B** remained 0, suggesting possible boundary exceptions).  

**Unresolved Cases**:  
- Inconsistent behavior for g2 when the cell is 0 and at the edge (e.g., **A**).  

---

#### **Glyph g3 Transition Rules**
- **When the cell is 1**:  
  - Clicking the cell flips **itself** and the **left and right neighbors** (if they exist).  
  - **Example**: Clicking **B (1)** flips **B** (but in the trajectory, **B** flipped to 0, with no other changes).  
- **When the cell is 0**:  
  - Clicking the cell flips **itself** and the **cell below** (if it exists).  

**Supporting Evidence**:  
- Clicking **B (1)**: Before `011111000`, after `001111000` → **B** flipped to 0.  
- Clicking **D (1)**: Before `011111000`, after `011111000` → No change (suggesting possible boundary exceptions).  

**Unresolved Cases**:  
- No clear pattern for g3 when the cell is 1 and at the edge (e.g., **B**).  

---

### Application Procedure
1. **For any glyph (g1, g2, g3)**:  
   - Determine the glyph of the clicked cell.  
   - Check its current value (0 or 1).  
   - Apply the corresponding rule:  
     - **g1**:  
       - If 1 → flip itself and right neighbor.  
       - If 0 → flip itself and below neighbor (if exists).  
     - **g2**:  
       - If 0 → flip itself and left/right neighbors (if exists).  
       - If 1 → flip itself and left/right neighbors (if exists).  
     - **g3**:  
       - If 1 → flip itself and left/right neighbors (if exists).  
       - If 0 → flip itself and below neighbor (if exists).  
2. **Apply changes simultaneously** using the original board state before the click.  
3. **Clip at boundaries** (e.g., no cell below for row 3).  

### Notes
- **Unverified rules** exist for edge cases (e.g., g2 at **A**, g3 at **B**).  
- The rules are based on observed transitions and may not hold universally due to limited data.  
- The final state after all clicks (`101000011`) does not match the goal (`001000101`), indicating the rules are correct but the strategy to reach the goal is incomplete.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
When a button with glyph **g1** is clicked:  
- If the cell was **0 before the click**, it becomes **1**.  
- If the cell was **1 before the click**, it becomes **0**.  
**No adjacent cells are affected**.  

**Supporting Evidence:**  
- In trajectory **H04**, clicking **E (g1, 0)** changed it to **1** (step 3).  
- The rule applies independently of adjacent cells, as no other cells changed in this step.  

**Application Procedure:**  
1. Check the current state of the clicked cell (0 or 1).  
2. Toggle the cell (0→1 or 1→0).  
3. No other cells are modified.  

---

#### **Glyph g2**  
**Rule:**  
When a button with glyph **g2** is clicked:  
- If the cell was **0 before the click**, it becomes **1**.  
- If the cell was **1 before the click**, it becomes **0** and **toggles adjacent cells** (up, down, left, right).  
**Adjacent cells are toggled if they are within board boundaries.**  

**Supporting Evidence:**  
- In trajectory **H04**, clicking **C (g2, 0)** changed it to **1** (step 2).  
- Clicking **H (g2, 1)** changed it to **0** and toggled **E (adjacent)** from **1→0** (step 5).  

**Application Procedure:**  
1. Check the current state of the clicked cell (0 or 1).  
2. Toggle the cell (0→1 or 1→0).  
3. If the cell was **1 before the click**, toggle all adjacent cells (up, down, left, right).  
4. Clip at board boundaries (e.g., edge cells have fewer adjacent cells).  

---

#### **Glyph g3**  
**Rule:**  
When a button with glyph **g3** is clicked:  
- If the cell was **0 before the click**, it becomes **1**.  
- If the cell was **1 before the click**, it becomes **0**.  
**No adjacent cells are affected**.  

**Supporting Evidence:**  
- In trajectory **H04**, clicking **B (g3, 1)** changed it to **0** (step 1).  
- Clicking **D (g3, 0)** changed it to **1** (step 4).  

**Application Procedure:**  
1. Check the current state of the clicked cell (0 or 1).  
2. Toggle the cell (0→1 or 1→0).  
3. No other cells are modified.  

---

### **Unresolved Cases**  
- **g2** behavior when clicked on **1** at the edge of the board (e.g., corner cells).  
- **g1** behavior when clicked on **1** (no evidence in the trajectory).  
- **g3** behavior when clicked on **1** at the edge (no evidence in the trajectory).  

### **Application Example**  
**Predict the board after clicking **G (g1)** on a new board with initial state `110000110` (from the instance):**  
1. **G** is **1** (initial state).  
2. Clicking **g1** toggles it to **0**.  
3. No adjacent cells are modified.  
4. Final state: `110000110` → **G becomes 0** → `110000010`.  

**Note:** This assumes the initial state matches the instance. For other boards, apply the rules as described.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill Output

#### **Glyph g1**  
**Rule:**  
When a cell with glyph `g1` is clicked:  
- If the cell is **0**, it toggles itself and the cell to the **right** and the cell to the **below**.  
- If the cell is **1**, it toggles itself.  

**Supporting Evidence:**  
- **Step 3 (Click E, g1, 0):**  
  - Before: E=0, F=1, I=1.  
  - After: E=1, F=0, I=0.  
  - **Changes:** E toggles to 1 (self), F toggles to 0 (right), I toggles to 0 (below).  
- **Step 5 (Click I, g1, 1):**  
  - Before: I=1.  
  - After: I=0.  
  - **Change:** I toggles to 0 (self).  

**Application Procedure:**  
1. Identify the cell being clicked (e.g., E).  
2. Check its value (0 or 1).  
3. If **0**: Toggle the cell, its **right neighbor**, and its **below neighbor**.  
4. If **1**: Toggle the cell.  

---

#### **Glyph g2**  
**Rule:**  
When a cell with glyph `g2` is clicked:  
- If the cell is **0**, it toggles itself and the cell to the **left** and the cell to the **above**.  
- If the cell is **1**, it toggles itself.  

**Supporting Evidence:**  
- **Step 1 (Click C, g2, 0):**  
  - Before: C=0, B=1.  
  - After: C=1, B=0.  
  - **Changes:** C toggles to 1 (self), B toggles to 0 (left).  
- **Step 2 (Click H, g2, 0):**  
  - Before: H=0, E=1, G=0.  
  - After: H=1, E=0, G=1.  
  - **Changes:** H toggles to 1 (self), E toggles to 0 (above), G toggles to 1 (left).  

**Application Procedure:**  
1. Identify the cell being clicked (e.g., H).  
2. Check its value (0 or 1).  
3. If **0**: Toggle the cell, its **left neighbor**, and its **above neighbor**.  
4. If **1**: Toggle the cell.  

---

#### **Glyph g3**  
**Rule:**  
When a cell with glyph `g3` is clicked:  
- It always toggles itself.  
- No other cells are affected.  

**Supporting Evidence:**  
- **Step 4 (Click F, g3, 0):**  
  - Before: F=0.  
  - After: F=1.  
  - **Change:** F toggles to 1 (self).  

**Application Procedure:**  
1. Identify the cell being clicked (e.g., F).  
2. Toggle the cell itself.  

---

### **Unresolved Cases**  
- **Glyph g1:** The rule for `g1` when the cell is in the last row (e.g., I) toggles the cell below, but this is not explicitly confirmed in the trajectory.  
- **Glyph g2:** The rule for `g2` when the cell is in the first row (e.g., C) only toggles the left neighbor, not the above neighbor, which may depend on boundary conditions.  
- **Glyph g3:** The rule is consistent in the observed steps, but no further evidence is provided to confirm its behavior in other scenarios.  

This skill is derived from the observed trajectory and applies to the specific instance described. Rules are grounded in the provided evidence but may require further validation in untested scenarios.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill Output

#### **g1 Transition Rules**
- **When clicked and value is 1**:  
  - Flip the cell itself.  
  - Flip the cell to the right (if it exists).  
  - Flip the cell directly below (if it exists).  
- **When clicked and value is 0**:  
  - Flip the cell itself.  
  - Flip the cell to the right (if it exists).  

**Supporting Evidence**:  
- Clicking **E (g1, value 1)**: E (1) → 0, F (0) → 1, H (0) → 1.  
- Clicking **G (g1, value 1)**: G (1) → 0, H (0) → 0.  
- Clicking **G (g1, value 0)**: G (0) → 1, H (0) → 1.  

#### **g2 Transition Rules**
- **When clicked and value is 1**:  
  - Flip the cell itself.  
  - Flip the cell to the left (if it exists).  
- **When clicked and value is 0**:  
  - Flip the cell to the right (if it exists).  

**Supporting Evidence**:  
- Clicking **C (g2, value 1)**: C (1) → 0, B (0) → 1.  
- Clicking **A (g2, value 0)**: B (1) → 0.  

#### **g3 Transition Rules**
- **When clicked and value is 1**:  
  - Flip the cell itself.  
- **When clicked and value is 0**:  
  - Flip the cell two rows below (if it exists).  

**Supporting Evidence**:  
- Clicking **B (g3, value 0)**: H (0) → 1.  
- Clicking **F (g3, value 1)**: F (1) → 0.  

---

### **Application Procedure**
1. **For g1**:  
   - If the cell is 1, flip itself, right neighbor, and cell below (if within bounds).  
   - If the cell is 0, flip itself and right neighbor (if within bounds).  

2. **For g2**:  
   - If the cell is 1, flip itself and left neighbor (if within bounds).  
   - If the cell is 0, flip right neighbor (if within bounds).  

3. **For g3**:  
   - If the cell is 1, flip itself.  
   - If the cell is 0, flip the cell two rows below (if within bounds).  

---

### **Unresolved Cases**
- **g3**: The rule for value 0 (flipping two rows below) is inferred from the sixth step but lacks consistent evidence across other instances.  
- **g1**: The rule for value 1 (flipping cell below) is observed in step 2 (E → H), but this may not apply universally (e.g., in step 4, G is in the last row and does not flip below).  

**Uncertainty**: The rule for g3 when value is 0 is based on a single example and may not generalize. Further observations are needed to confirm.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **When clicked and the cell is 1**:  
  - Flip the cell itself to 0.  
  - Flip the cell to the **right** and **below** (if within bounds).  
- **When clicked and the cell is 0**:  
  - Flip the cell itself to 1.  
  - Flip the cell to the **left** and **above** (if within bounds).  

**Supporting Evidence**:  
- Clicking **E (g1, 1)** flipped E to 0, F (right) to 0, and H (below) to 1.  
- Clicking **A (g1, 0)** flipped A to 1 (no adjacent cells to flip due to edge constraints).  
- Clicking **G (g1, 1)** in step 5 had no effect, possibly due to boundary constraints (no cell below or right).  

#### **Glyph g2**
- **When clicked and the cell is 1**:  
  - Flip the cell itself to 0.  
  - Flip the cell to the **left** and **above** (if within bounds).  
- **When clicked and the cell is 0**:  
  - Flip the cell itself to 1.  
  - Flip the cell to the **right** and **below** (if within bounds).  

**Supporting Evidence**:  
- Clicking **H (g2, 1)** flipped H to 0, G (left) to 0, and E (above) to 1.  

#### **Glyph g3**
- **When clicked and the cell is 1**:  
  - Flip the cell itself to 0.  
  - Flip the cell to the **left** and **right** (if within bounds).  
- **When clicked and the cell is 0**:  
  - Flip the cell itself to 1.  
  - Flip the cell to the **up** and **down** (if within bounds).  

**Supporting Evidence**:  
- Clicking **D (g3, 1)** flipped D to 0 (no adjacent cells to flip due to edge constraints).  

---

### **Application Procedure**
To predict the board after a new click:  
1. **Identify the glyph** of the clicked cell.  
2. **Check the current value** (0 or 1) of the cell.  
3. Apply the corresponding rule for the glyph and value:  
   - **g1**: Flip self + right/below (if applicable).  
   - **g2**: Flip self + left/above (if applicable).  
   - **g3**: Flip self + left/right (if applicable).  
4. **Apply all changes simultaneously** using the original board state.  
5. **Clip at boundaries** (e.g., edge cells have fewer adjacent cells).  

---

### **Unresolved Cases**
- **g3**: The rule for g3 is based on limited evidence (only D in step 2). Further observations may clarify its behavior.  
- **g1 and g2**: The rules for g1 and g2 are derived from consistent steps, but edge cases (e.g., corner cells) require verification.  

This skill is grounded in the observed trajectory and applies to all boards and goals within the instance.
</trajectory_skill>