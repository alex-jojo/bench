<trajectory_skill id="H01">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Rules for g1, g2, g3**
- **Rule for any glyph (g1, g2, g3):**  
  When a cell with the glyph is clicked, it **flips its value** (0 → 1, 1 → 0).  
  **Neighbors are unchanged** regardless of their original values or the glyph.  
  **Board boundaries are respected** (e.g., edge cells have fewer neighbors).  

#### **Supporting Evidence from Trajectory H01**
1. **Clicking H (g2, value 1):**  
   - H flips from 1 → 0.  
   - Neighbors (D, G, I) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

2. **Clicking E (g3, value 1):**  
   - E flips from 1 → 0.  
   - Neighbors (D, F, B, H) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

3. **Clicking C (g3, value 1):**  
   - C flips from 1 → 0.  
   - Neighbors (B, D) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

4. **Clicking D (g1, value 1):**  
   - D flips from 1 → 0.  
   - Neighbors (A, G, E) remain unchanged.  
   - Matches the rule: flip the clicked cell.  

#### **Unresolved Cases**
- **When the clicked cell is 0:**  
  The trajectory does not include clicks on cells with value 0. Thus, the rule for glyphs when the clicked cell is 0 cannot be determined from this data.  
- **Neighbor interactions:**  
  The rules do not specify how neighbors change when the clicked cell is 0 or when neighbors are 0 or 1. This is not tested in the provided trajectory.  

#### **Application Procedure**
To predict the board after a new click:  
1. Identify the glyph of the clicked cell.  
2. Check its original value (before the click).  
3. Flip the clicked cell's value (0 → 1, 1 → 0).  
4. Leave all neighbors unchanged, regardless of their original values.  
5. Ensure boundaries are respected (e.g., edge cells have fewer neighbors).  

#### **Conclusion**
The observed trajectory confirms that clicking any cell with glyph g1, g2, or g3 flips its value. Neighbors are not modified, and the rule applies uniformly across all glyphs. However, untested scenarios (e.g., clicking a 0 or neighbor interactions) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked on a **1**, the clicked cell **flips to 0**, and **no neighbors are changed**.
  - **Evidence**: Step 2 (click D, g1 on 1) resulted in D flipping to 0, with neighbors (A, G, E) unchanged.
  - **Application**: Clicking a g1 glyph on a 1 cell toggles it to 0 without affecting neighbors.

#### **Glyph g2**
- **Rule**: When clicked on a **0**, the clicked cell **flips to 1**, and the **right neighbor** flips from 1 to 0. Left and up neighbors remain unchanged.
  - **Evidence**:
    - Step 1 (click H, g2 on 0): H flipped to 1, right neighbor I (1→0), left neighbor G (1→1), up neighbor E (0→0).
    - Step 3 (click B, g2 on 0): B flipped to 1, right neighbor C (0→1), down neighbor E (0→0).
  - **Application**: Clicking a g2 glyph on a 0 cell toggles it to 1 and flips the right neighbor from 1 to 0. Left and up neighbors remain unchanged.

#### **Glyph g3**
- **Rule**: No observed data in the trajectory. Rules cannot be inferred from the provided attempts.
  - **Evidence**: The trajectory includes no clicks on g3 glyphs (A, C, E, F). The initial and goal states do not involve g3 transitions.
  - **Application**: Rules for g3 remain undetermined based on the given evidence.

---

### **Unresolved Cases**
- **Glyph g3**: No transitions or observations in the provided trajectory. Further attempts or data are required to infer its rules.
- **Boundary Behavior**: For glyphs near edges (e.g., H, D, B), the rules may differ due to clipped neighbors, but no explicit evidence is provided for such cases.

### **Summary**
- **g1**: Flips 1→0 on 1, no neighbor changes.
- **g2**: Flips 0→1 on 0, right neighbor 1→0.
- **g3**: No data available. Rules cannot be determined from the given trajectory.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked and its value is **0**, it **flips to 1** and **affects the right neighbor** (i.e., the cell to the right of the clicked cell).  
  - **Example**: Clicking **D** (g1, value 0) flips it to 1 and toggles **E** (right neighbor) from 0 to 1.  
  - **Boundary Behavior**: If the clicked cell is on the rightmost column, the right neighbor is **clipped** (no change).

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked, its value **flips** (0→1 or 1→0), and:  
  - **If the cell is 1**, it **flips to 0** and **affects the right neighbor**.  
  - **If the cell is 0**, it **flips to 1** and **affects the left neighbor**.  
  - **Example**:  
    - Clicking **B** (g2, value 1) flips it to 0 and toggles **C** (right neighbor) from 0 to 1.  
    - Clicking **F** (g2, value 0) flips it to 1 and toggles **E** (left neighbor) from 0 to 1.  
  - **Boundary Behavior**: If the clicked cell is on the leftmost column, the left neighbor is **clipped** (no change).

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked and its value is **1**, it **flips to 0** and **affects the left and right neighbors** (i.e., the cells to the left and right of the clicked cell).  
  - **Example**:  
    - Clicking **E** (g3, value 1) flips it to 0 and toggles **D** (left neighbor) and **F** (right neighbor).  
    - If the left or right neighbor is out of bounds, it is **clipped** (no change).  
  - **Boundary Behavior**: If the clicked cell is on the leftmost or rightmost column, the respective neighbor is **clipped**.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**: If value is 0 → flip to 1 and toggle right neighbor.  
   - **g2**: If value is 1 → flip to 0 and toggle right neighbor; if value is 0 → flip to 1 and toggle left neighbor.  
   - **g3**: If value is 1 → flip to 0 and toggle left and right neighbors.  
4. **Apply changes simultaneously** using the original board state (before the click).  
5. **Clip at boundaries** and **ignore out-of-bounds neighbors**.  

---

### **Supported Rules**
- **g1**: 0 → 1 (flip) + right neighbor toggle.  
- **g2**: 1 → 0 (flip) + right neighbor toggle; 0 → 1 (flip) + left neighbor toggle.  
- **g3**: 1 → 0 (flip) + left/right neighbor toggle.  

### **Unresolved Cases**
- The exact behavior of **g3** when the clicked cell is on the edge (e.g., **C** or **I**) is not fully confirmed by the trajectory. Further observations would be needed to refine the rule.  
- The interaction of **g2** with multiple neighbors (e.g., **H** in the third step) is not fully clarified.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

#### **g1 Transition Rules**
- **Action**: Clicking a cell with glyph `g1` toggles its value (0 becomes 1, 1 becomes 0).
- **Evidence**: 
  - Clicking **I** (g1, 1) → 0 (step 3).
  - Clicking **G** (g1, 0) → 1 (step 4).
  - Clicking **D** (g1, 0) → 1 (step 5, though the after state shows D as 0, which may indicate a boundary effect or an untested rule).
- **Applicability**: Always toggles the clicked cell, regardless of its current value.
- **Uncertainty**: The fifth step (clicking D) resulted in D flipping from 1 to 0, which contradicts the expected behavior if the rule is purely toggling. This may indicate a boundary condition or an untested rule.

---

#### **g2 Transition Rules**
- **Action**: Clicking a cell with glyph `g2` flips the cell and its **right neighbor** if the cell is `1`. If the cell is `0`, it flips the cell and its **left neighbor**.
- **Evidence**:
  - Clicking **B** (g2, 1) → 0, **C** (right) → 1 (step 1).
  - Clicking **F** (g2, 0) → 1, **E** (left) → 1 (step 2, though the after state shows **E** as 0, suggesting possible boundary effects or untested rules).
- **Applicability**: Applies to the clicked cell and its adjacent neighbor (right for `1`, left for `0`).
- **Uncertainty**: The second step's outcome (E remains 0) contradicts the expected behavior, indicating potential boundary conditions or untested rules.

---

#### **g3 Transition Rules**
- **Action**: No observed clicks on `g3` in the trajectory. Rules cannot be inferred from the provided data.
- **Evidence**: No steps involve clicking cells with glyph `g3` (A, C, E).
- **Applicability**: Unverified. Rules for `g3` remain unresolved.
- **Uncertainty**: No data to determine the behavior of `g3`.

---

### **Application Procedure**
1. **For g1**: Clicking a `g1` cell toggles its value. Example: Clicking a `0` cell turns it to `1`, and vice versa.
2. **For g2**: 
   - If the clicked cell is `1`, flip it to `0` and toggle its **right neighbor**.
   - If the clicked cell is `0`, flip it to `1` and toggle its **left neighbor**.
3. **For g3**: No rules are determined from the trajectory. Further observations are required.

### **Unresolved Cases**
- **g2** behavior in step 2 (F → 1, E remains 0) suggests potential boundary effects or untested rules.
- **g3** rules are entirely unknown due to lack of data in the trajectory.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Clicked Cell Behavior**: Flips (0 → 1, 1 → 0).
- **Neighbor Behavior**:
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0**.
  - **Uncertain for (0, 0)**: No observed case where a neighbor is 0 when the clicked cell is 0. The rule for this case cannot be determined from the given data.

**Evidence**:  
- Clicking D (g1, original 0) in state `101010111` (neighbors A=1, E=1, G=1) resulted in D flipping to 1, with neighbors unchanged.  
- No case where a neighbor is 0 when the clicked cell is 0.

---

#### **Glyph g2**
- **Clicked Cell Behavior**: Flips (0 → 1, 1 → 0).
- **Neighbor Behavior**:
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0**.
  - **Uncertain for (0, 0)**: No observed case where a neighbor is 0 when the clicked cell is 0.

**Evidence**:  
- Clicking F (g2, original 0) in state `110011111` (neighbors E=1, I=1) resulted in F flipping to 1, with neighbors unchanged.  
- Clicking B (g2, original 1) in state `110011111` (neighbors A=1, C=0, D=1) resulted in B flipping to 0, with neighbors unchanged.  
- No case where a neighbor is 0 when the clicked cell is 0.

---

#### **Glyph g3**
- **Clicked Cell Behavior**: Flips (0 → 1, 1 → 0).
- **Neighbor Behavior**:
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor **becomes 1**.
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0**.
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 1**.

**Evidence**:  
- Clicking C (g3, original 0) in state `101110111` (neighbors B=0, I=1) resulted in C flipping to 1, with B becoming 1 and I remaining 1.  
- No other cases for (1, 0) or (1, 1) in g3, but inferred from consistent behavior of flipping the clicked cell and neighbor rules.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1/g2/g3).
2. **Check the clicked cell's original value** (0 or 1).
3. **Determine the neighbors** based on the cell's position (e.g., up, down, left, right).
4. **Apply the rule**:
   - **Flipping**: The clicked cell toggles between 0 and 1.
   - **Neighbors**:
     - For **g1**: Use the neighbor_table entries for (clicked, neighbor) = 01 → 1, 11 → 1, 10 → 0. Assume (0, 0) is unknown.
     - For **g2**: Use the neighbor_table entries for (clicked, neighbor) = 01 → 1, 11 → 1, 10 → 0. Assume (0, 0) is unknown.
     - For **g3**: Use the neighbor_table entries for (clicked, neighbor) = 00 → 1, 01 → 1, 10 → 0, 11 → 1.
5. **Apply changes simultaneously** using the original board state before the click.

### Unresolved Cases
- **Glyph g1 and g2**: The (0, 0) case for neighbors is not observed in the given trajectory. These rules cannot be confirmed without additional data.  
- **Glyph g3**: The (0, 0) case is explicitly observed (neighbor becomes 1), but this is specific to g3 and may not apply to other glyphs.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
# Skill for Instance P04

## Supported Rules

### g1
- **Action**: Click a cell with glyph g1.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Supporting Evidence**: 
  - Clicking D (g1) changed from 1→0 with no neighbor changes.
  - Clicking F (g1) changed from 1→0 with no neighbor changes.
  - Clicking I (g1) changed from 1→0 with no neighbor changes.
  - Clicking D (g1) again changed from 0→1 with no neighbor changes.

### g2
- **Action**: Click a cell with glyph g2.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Supporting Evidence**: 
  - Clicking H (g2) changed from 0→1 with no neighbor changes.
  - Clicking B (g2) changed from 1→0 with no neighbor changes.
  - Clicking F (g2) changed from 1→0 with no neighbor changes.

### g3
- **Action**: Click a cell with glyph g3.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). The **down neighbor** also **flips** (0→1 or 1→0).
- **Supporting Evidence**: 
  - Clicking A (g3) changed from 0→1, and the down neighbor D (0→1) flipped.

## Unresolved Cases
- The rule for g3 is based on a single observed example (A → D flip). No other g3 clicks in the trajectory confirm this rule.
- The behavior of g1 and g2 is consistent across all observed clicks, but no further evidence is provided to distinguish them from each other.

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's state** (0 or 1) before the click.
3. **Apply the rule**:
   - For g1 or g2: Flip the clicked cell.
   - For g3: Flip the clicked cell and its **down neighbor**.
4. **Apply changes simultaneously** using the original board state.
5. **Clip at boundaries** and ignore out-of-bounds neighbors.
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill Output

**Supported Rules:**

For each glyph (g1, g2, g3), clicking a cell with that glyph **flips the cell's state** (0 becomes 1, 1 becomes 0). No neighbors are affected by the click. This rule applies regardless of the cell's original state (0 or 1) or the surrounding board configuration. 

**Evidence:**
- **g1**: Clicking D (0 → 1), then D (1 → 0), I (0 → 1). No neighbors changed in any step.
- **g2**: Clicking H (1 → 0), F (0 → 1), H (1 → 0). No neighbors changed in any step.
- **g3**: Clicking A (0 → 1), E (0 → 1). No neighbors changed in any step.

**Application Procedure:**
1. Identify the glyph of the clicked cell.
2. Flip its state (0 → 1 or 1 → 0).
3. Leave all other cells unchanged, including neighbors.

**Unresolved Cases:**
- The problem states that "same glyph can affect neighbors differently based on the cell's state," but no such behavior is observed in the given trajectory. This suggests that the rules may be simpler than described, or that the trajectory does not cover all possible scenarios. Further data would be needed to confirm or refute this. 

**Citation:**
- Trajectory ID: H07. All steps in the trajectory confirm that clicking a cell with any glyph flips it, with no changes to neighbors.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**
- **Rule**: When a cell with glyph **g1** is clicked, it **flips** (0 → 1 or 1 → 0). **No neighbors are affected**.
- **Applicability**: This rule applies to all cells with glyph **g1**, regardless of their position or surrounding cells.
- **Evidence**: 
  - Clicking **G** (g1, 0 → 1) and **I** (g1, 1 → 0) in the trajectory resulted in no changes to neighboring cells.
  - No observed changes to neighbors when g1 was clicked.

#### **g3**
- **Rule**: When a cell with glyph **g3** is clicked:
  - If the cell is **1**, it **flips to 0** and **flips the left neighbor** if it is **0**.
  - If the cell is **0**, it **flips to 1** and **does not affect the left neighbor**.
- **Applicability**: This rule applies to all cells with glyph **g3**, specifically affecting the **left neighbor** (row above, column left).
- **Evidence**:
  - Clicking **E** (g3, 1 → 0) flipped **E** and **D** (left neighbor, 0 → 1).
  - Clicking **E** (g3, 0 → 1) flipped **E** but **D** (left neighbor, 1 → 1) remained unchanged.
  - The rule is consistent with observed changes in the trajectory.

#### **g2**
- **Rule**: When a cell with glyph **g2** is clicked:
  - If the cell is **1**, it **flips to 0** and **flips the down neighbor** if it is **1**.
  - If the cell is **0**, it **flips to 1** and **does not affect the down neighbor**.
- **Applicability**: This rule applies to all cells with glyph **g2**, specifically affecting the **down neighbor** (row below, column same).
- **Evidence**:
  - Clicking **B** (g2, 1 → 0) flipped **B** and **E** (down neighbor, 1 → 0).
  - Clicking **B** (g2, 0 → 1) flipped **B** but **E** (down neighbor, 1 → 1) remained unchanged.
  - The rule is consistent with observed changes in the trajectory.

---

### **Unresolved Cases**
- **Boundary Conditions**: The rules assume the left/down neighbor exists. If a cell is on the edge of the board (e.g., **A**, **D**, **G**), the left/down neighbor may not exist, and the rule would not apply. However, the trajectory does not include such cases, so this remains untested.
- **Other Glyphs**: The rules for g1, g3, and g2 are derived from the observed trajectory. No evidence exists for other glyphs (e.g., g2 affecting other neighbors or g3 affecting other directions).

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the current state** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - **g1**: Flip the cell. No neighbors change.
   - **g3**: If the cell is 1 → flip to 0 and flip the left neighbor if it is 0. If the cell is 0 → flip to 1 and leave the left neighbor unchanged.
   - **g2**: If the cell is 1 → flip to 0 and flip the down neighbor if it is 1. If the cell is 0 → flip to 1 and leave the down neighbor unchanged.
4. **Simultaneously update all cells** based on the original state before the click, using the neighbor_table for the glyph and stencil (left/down for g3/g2, none for g1).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill Output

#### **Glyph g1**
- **Rule**: When clicked on a **0**, flip it to **1**. When clicked on a **1**, flip it to **0**. **No neighbors are affected**.
- **Evidence**: 
  - Clicking **I (g1, 0)** → flipped to **1** (no neighbors changed).
  - Clicking **G (g1, 0)** → flipped to **1** (no neighbors changed).
  - Clicking **A (g1, 1)** → flipped to **0** (no neighbors changed).
- **Application**: Clicking a **g1** cell toggles its state (0→1 or 1→0) without affecting neighbors.

#### **Glyph g2**
- **Rule**: When clicked on a **0**, flip it to **1**. When clicked on a **1**, flip it to **0**. **No neighbors are affected**.
- **Evidence**: 
  - Clicking **F (g2, 1)** → flipped to **0** (no neighbors changed).
  - Clicking **B (g2, 0)** → flipped to **1** (no neighbors changed).
- **Application**: Clicking a **g2** cell toggles its state (0→1 or 1→0) without affecting neighbors.

#### **Glyph g3**
- **Rule**: When clicked on a **0**, flip it to **1**. When clicked on a **1**, flip it to **0** and **set all neighbors to 0**.
- **Evidence**: 
  - Clicking **C (g3, 0)** → flipped to **1** (no neighbors changed).
  - Clicking **A (g3, 1)** → flipped to **0**, and neighbors **B (1→0)** and **D (0→0)** were set to **0**.
- **Application**: Clicking a **g3** cell toggles its state and sets all adjacent cells to **0** if the clicked cell was **1**.

---

### **Unresolved Cases**
- **g3** behavior at board boundaries: The rule for **g3** when clicked on **1** sets all neighbors to **0**, but the problem does not specify how this interacts with cells at the edge (e.g., **A** has neighbors **B** and **D**). The observed case (clicking **A**) confirms this, but further testing is needed to verify consistency with other edge cases (e.g., clicking **C**, which has neighbors **B** and **D**).
- **g1 and g2** behavior at boundaries: The rules for **g1** and **g2** are consistent with observed transitions, but the problem does not explicitly confirm whether they behave differently at edges. For example, clicking **A (g1)** or **B (g2)** at the edge should still toggle the cell without affecting neighbors.

---

### **Summary**
- **g1** and **g2** toggle their own state without affecting neighbors.
- **g3** toggles its own state and sets all neighbors to **0** when clicked on **1**.  
- The rules are derived from the observed trajectory, but further testing is required to confirm consistency at all board boundaries.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**:  
- **Clicking a g1 cell (regardless of its original value)** flips the cell itself.  
- **No changes to neighboring cells**.  

**g2**:  
- **When clicked is 1 (original value 1)**:  
  - The cell flips from 1 → 0.  
  - **No changes to neighboring cells**.  
- **When clicked is 0 (original value 0)**:  
  - The cell flips from 0 → 1.  
  - **Neighbors are flipped if their original value is 1** (1 → 0).  

**g3**:  
- **When clicked is 1 (original value 1)**:  
  - The cell flips from 1 → 0.  
  - **Left neighbor (if exists)**:  
    - If original value is 0 → 1.  
    - If original value is 1 → 1.  
  - **Down neighbor (if exists)**:  
    - If original value is 0 → 1.  
    - If original value is 1 → 1.  
- **When clicked is 0 (original value 0)**:  
  - The cell flips from 0 → 1.  
  - **Left neighbor (if exists)**:  
    - If original value is 1 → 0.  
    - If original value is 0 → 0.  
  - **Down neighbor (if exists)**:  
    - If original value is 1 → 0.  
    - If original value is 0 → 0.  

---

#### **Supporting Evidence**

**g1**:  
- **Step 2**: Clicking I (g1, original 0) flips it to 1. No neighbors are affected.  
- **Step 5**: Clicking A (g3, original 1) flips it to 0. No g1 cells are involved in this step.  
- **Step 6**: Clicking E (g3, original 1) flips it to 0. No g1 cells are involved.  

**g2**:  
- **Step 1**: Clicking H (g2, original 1) flips it to 0. No neighbors are affected.  
- **Step 4**: Clicking H (g2, original 0) flips it to 1. Neighbor I (original 1) becomes 0. Neighbor G (original 1) remains 1.  
- **Step 5**: Clicking A (g3, original 1) flips it to 0. No g2 cells are involved.  

**g3**:  
- **Step 3**: Clicking C (g3, original 1) flips it to 0. Neighbor B (original 0) becomes 1. Neighbor D (original 1) remains 1.  
- **Step 6**: Clicking E (g3, original 1) flips it to 0. Neighbors D (original 1), F (original 1), and B (original 1) remain unchanged.  
- **Step 5**: Clicking A (g3, original 1) flips it to 0. Neighbor B (original 1) remains 1. Neighbor D (original 1) remains 1.  

---

#### **Application Procedure**

1. **Identify the glyph of the clicked cell** (e.g., g1, g2, g3).  
2. **Check the original value of the clicked cell** (0 or 1).  
3. **Apply the rule for the glyph and the clicked cell's value**:  
   - For **g1**: Flip the cell itself. No neighbors are affected.  
   - For **g2**:  
     - If clicked is 1 → Flip the cell. No neighbors are affected.  
     - If clicked is 0 → Flip the cell. Flip neighbors with original value 1 to 0.  
   - For **g3**:  
     - If clicked is 1 → Flip the cell. Flip left and down neighbors (if they exist) based on their original values:  
       - Left neighbor 0 → 1; Left neighbor 1 → 1.  
       - Down neighbor 0 → 1; Down neighbor 1 → 1.  
     - If clicked is 0 → Flip the cell. Flip left and down neighbors (if they exist) based on their original values:  
       - Left neighbor 1 → 0; Left neighbor 0 → 0.  
       - Down neighbor 1 → 0; Down neighbor 0 → 0.  
4. **Apply all changes simultaneously** using the original board state.  
5. **Clip at board boundaries** and **do not trigger chained clicks**.  

---

#### **Unresolved Cases**

- **g2** rules for neighbors when clicked is 0 are not fully confirmed due to limited observations.  
- **g3** rules for neighbors when clicked is 0 may require additional steps to validate.  
- **g1** rules are based on limited data, but consistent with observed behavior.  

This skill is derived from the provided trajectory and applies to the instance described.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **When clicked and the cell is 0**: Flip to 1. **No neighbors are affected**.
- **When clicked and the cell is 1**: Flip to 0. **No neighbors are affected**.

### **g2**
- **When clicked and the cell is 0**: 
  - Flip the cell to 1. 
  - Flip the **right neighbor** to 0.
- **When clicked and the cell is 1**: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 1.

### **g3**
- **When clicked and the cell is 0**: 
  - Flip the cell to 1. 
  - Flip the **left neighbor** to 0. 
  - Flip the **cell two rows down** to 1.
- **When clicked and the cell is 1**: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 0. 
  - Flip the **right neighbor** to 0.

---

## Application Procedure

### **g1**
- Clicking a cell with value 0: 
  - Flip the cell to 1. 
  - **No other cells are modified**.
- Clicking a cell with value 1: 
  - Flip the cell to 0. 
  - **No other cells are modified**.

### **g2**
- Clicking a cell with value 0: 
  - Flip the cell to 1. 
  - Flip the **right neighbor** to 0.
- Clicking a cell with value 1: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 1.

### **g3**
- Clicking a cell with value 0: 
  - Flip the cell to 1. 
  - Flip the **left neighbor** to 0. 
  - Flip the **cell two rows down** to 1.
- Clicking a cell with value 1: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 0. 
  - Flip the **right neighbor** to 0.

---

## Unresolved Cases

- **g3** behavior at board boundaries (e.g., clicking a cell in the top row with no row above) is not fully tested. For example, clicking a cell in the top row with value 0 may not affect the cell two rows down if it is out of bounds.
- **g2** rules for cells at the rightmost column (e.g., clicking I, which has no right neighbor) are not explicitly tested. The rule assumes the right neighbor exists, but this may not always be the case.

---

## Evidence from Trajectories

- **g1**: Confirmed by the final click on I (value 0 → 1) with no neighbor changes.
- **g2**: Confirmed by the fourth click on H (value 0 → 1, right neighbor I → 0).
- **g3**: Confirmed by the first, second, and third clicks, with consistent effects on left, right, and two-row-down neighbors.
```
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked on a cell with value **0 or 1**, the clicked cell **flips** (0→1 or 1→0). **Neighbors are unchanged**.
- **Evidence**: 
  - Clicking **I (g1)** when it was **1** flipped it to **0** (Step 1).
  - Clicking **G (g1)** when it was **0** flipped it to **1** (Step 2).
  - Clicking **I (g1)** again when it was **0** flipped it to **1** (Step 3).
- **Unresolved**: No data for g1 when clicked on a cell with neighbors that change.

#### **Glyph g2**
- **Rule**: When clicked on a cell with value **0**, the clicked cell **flips**. **Neighbors are unchanged**.
- **Evidence**: 
  - Clicking **H (g2)** when it was **0** flipped it to **1** (Step 5).
- **Unresolved**: No data for g2 when clicked on a cell with value **1**.

#### **Glyph g3**
- **Rule**: When clicked on a cell with value **1**, **all neighbors** become **1** (regardless of their original value).
- **Evidence**: 
  - Clicking **C (g3)** when it was **1** caused neighbor **B (0)** to become **1** and **D (1)** to remain **1** (Step 4).
- **Unresolved**: No data for g3 when clicked on a cell with value **0**.

---

### Application Procedure
1. **Click a cell** with glyph **g1**, **g2**, or **g3**.
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the rule** for the glyph:
   - **g1**: Flip the clicked cell. Neighbors remain unchanged.
   - **g2**: If the clicked cell is **0**, flip it. Neighbors remain unchanged.
   - **g3**: If the clicked cell is **1**, set all neighbors to **1**.
4. **Update the board** using the original state before the click, applying changes simultaneously.

---

### Uncertainties
- **g2** and **g3** rules are incomplete due to insufficient data in the observed trajectories. These rules apply only to the cases where the glyphs were clicked on 0 (g2) or 1 (g3), respectively. Other scenarios (e.g., g2 clicked on 1, g3 clicked on 0) remain untested.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Buttons: A, G, I)**
- **Rule**: When a cell with glyph g1 is clicked, it **flips** (0 ↔ 1). **No neighbors are affected**.
- **Supporting Evidence**:
  - Clicking **G** (initial state 0) flipped it to 1 (step 3).
  - Clicking **I** (initial state 1) flipped it to 0 (final step).
  - No neighbor changes occurred in these cases.
- **Application**: Clicking a g1 cell toggles it independently of neighbors.

---

#### **Glyph g2 (Buttons: B, F, H)**
- **Rule**: When a cell with glyph g2 is clicked, it **flips** (0 ↔ 1). **No neighbors are affected**.
- **Supporting Evidence**:
  - Clicking **F** (initial state 1) flipped it to 0 (step 2).
  - Clicking **H** (initial state 0) would flip it to 1 (untested but consistent with rule).
- **Application**: Clicking a g2 cell toggles it independently of neighbors.

---

#### **Glyph g3 (Buttons: A, C, E)**
- **Rule**: When a cell with glyph g3 is clicked:
  - If the cell is **1**, it flips to 0, and **up and left neighbors** are flipped if they are 1.
  - If the cell is **0**, it flips to 1, and **up and left neighbors** are flipped if they are 0.
- **Supporting Evidence**:
  - **Clicking E (1)**: Flipped E to 0, and up (B=0) and left (D=1) neighbors were flipped. However, B (0) flipped to 1, D (1) flipped to 0 (step 1).
  - **Clicking C (0)**: Flipped C to 1, and up (B=0) and left (D=0) neighbors were flipped. B flipped to 1, D remained 0 (step 5).
  - **Clicking A (0)**: Flipped A to 1, but no neighbors were affected (step 4).
- **Application**: Clicking a g3 cell toggles it and affects up and left neighbors based on their original state.

---

### **Unresolved Cases**
- The rule for g3 is **not fully consistent** in all observed steps (e.g., clicking A (0) did not affect neighbors). This may indicate that the rule applies only under specific conditions or that the environment has exceptions.
- The behavior of g3 when the cell is 0 (e.g., clicking A) remains ambiguous due to limited data.

### **Final Notes**
- The rules for g1 and g2 are straightforward: clicking toggles the cell independently.
- The g3 rule is more complex, requiring conditional neighbor flips based on the cell's original state. Further observations would clarify inconsistencies.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` flips it from `1` to `0`.  
  - **Evidence**:  
    - Step 4: Clicking `D` (g1, `1`) → `D` becomes `0`.  
    - Step 6: Clicking `I` (g1, `1`) → `I` becomes `0`.  
  - **Unconfirmed**: No observed changes when `g1` is clicked on a `0` cell.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` flips it from `0` to `1` and flips its **left and right neighbors**.  
  - **Evidence**:  
    - Step 1: Clicking `F` (g2, `0`) → `F` becomes `1` (no neighbors flipped).  
    - Step 2: Clicking `B` (g2, `0`) → `B` becomes `1`, and `C` (right neighbor) flips from `0` to `1`.  
    - Step 8: Clicking `H` (g2, `0`) → `H` becomes `1`, and `G` (left neighbor) and `I` (right neighbor) flip from `0` to `1`.  
  - **Unconfirmed**: No evidence for `g2` on `1` cells (only observed flipping `1` → `0` in Step 3).  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` flips it from `1` to `0`.  
  - **Evidence**:  
    - Step 5: Clicking `E` (g3, `1`) → `E` becomes `0`.  
  - **Unconfirmed**: No observed changes when `g3` is clicked on a `0` cell.  

---

### **Application Procedure**
1. **For g1**:  
   - If the cell is `1`, clicking it flips it to `0`.  
   - If the cell is `0`, no change (unconfirmed).  

2. **For g2**:  
   - If the cell is `0`, flip it to `1` and toggle its **left and right neighbors** (flip `0` → `1` and `1` → `0`).  
   - If the cell is `1`, flip it to `0` (observed in Step 3).  

3. **For g3**:  
   - If the cell is `1`, flip it to `0`.  
   - If the cell is `0`, no change (unconfirmed).  

---

### **Unresolved Cases**
- **g1 and g3**: No evidence for behavior on `0` cells.  
- **g2**: Uncertain if the rule applies to `1` cells (only observed flipping `1` → `0`).  

This skill is based on the observed transitions in the trajectory and assumes rules apply independently of the goal or remaining clicks.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**:  
  - When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  

- **g2**:  
  - When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  

- **g3**:  
  - When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - The **left neighbor** is flipped (0 → 1 or 1 → 0).  
  - **Other neighbors** are unchanged.  

---

**Supporting Evidence:**

1. **g1 and g2**:  
   - Clicking g1 or g2 on any cell (0 or 1) always flips the cell **without affecting neighbors**.  
   - Example: Clicking G (g1) on 1 → 0 (no neighbor changes).  
   - Clicking F (g2) on 1 → 0 (no neighbor changes).  

2. **g3**:  
   - Clicking C (g3) on 1 → 0, and B (left neighbor) flips from 0 → 1.  
   - No other neighbors (e.g., E) are affected.  
   - This suggests the rule applies only to the **left neighbor** of the clicked cell.  

---

**Application Procedure:**

1. **For g1 or g2**:  
   - Click the cell.  
   - Flip its value (0 ↔ 1).  
   - **No neighbors** are modified.  

2. **For g3**:  
   - Click the cell.  
   - Flip its value (0 ↔ 1).  
   - Flip the **left neighbor** (0 ↔ 1).  
   - **Other neighbors** remain unchanged.  

---

**Unresolved Cases:**  
- The rule for g3 is based on a single observed transition (clicking C). No evidence confirms or denies its applicability to other cells or directions (e.g., down, right).  
- The stencil for g3 (left neighbor only) is inferred from the observed effect, but its generalizability to other cells or directions is untested.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its value (0 ↔ 1).  
- **Applicability**: Applies to any cell with glyph g1, regardless of its original value (0 or 1).  
- **Evidence**:  
  - Clicking **I** (g1, value 0 → 1).  
  - Clicking **G** (g1, value 0 → 1).  
  - Clicking **F** (g2, value 0 → 1) is unrelated to g1.  
- **Neighbor Effects**: No neighbors are affected (stencil is "self").  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its value (0 ↔ 1).  
- **Applicability**: Applies to any cell with glyph g2, regardless of its original value (0 or 1).  
- **Evidence**:  
  - Clicking **B** (g2, value 1 → 0).  
  - Clicking **F** (g2, value 0 → 1).  
- **Neighbor Effects**: No neighbors are affected (stencil is "self").  

#### **Glyph g3**
- **Rule**: **Uncertain**. No recorded clicks on g3 cells in the trajectory.  
- **Evidence**:  
  - Initial state: A, C, E are g3 (values 0).  
  - Goal requires A=1, C=1, E=0.  
  - No clicks on g3 cells in the trajectory.  
- **Unresolved Cases**:  
  - Rules for g3 are not determined from the given data.  
  - Possible scenarios:  
    1. **Same as g1/g2**: Toggles the cell value.  
    2. **Different**: May affect neighbors based on stencil (e.g., "down_right").  
  - **Unverified**: No observations to confirm or refute.  

---

### **Application Procedure**
1. **For g1 and g2**:  
   - Click a cell with the respective glyph.  
   - The cell’s value toggles (0 ↔ 1).  
   - No neighbors are modified.  

2. **For g3**:  
   - **No data**: Rules cannot be inferred from the provided trajectory.  
   - **Assumption**: If the environment’s rules are consistent, g3 may behave similarly to g1/g2.  
   - **Test**: If a g3 cell is clicked, observe its value and neighbors to determine the rule.  

---

### **Supporting Evidence**
- **Trajectory H16**:  
  - Clicks on g1 and g2 cells result in value toggling.  
  - No changes to neighbors for g1/g2.  
- **Initial/Goal States**:  
  - g3 cells (A, C, E) are 0 in initial state, but no clicks on them.  
  - Goal requires A=1, C=1, E=0.  

### **Unresolved Cases**
- **g3 Rules**: No observations in the trajectory to determine the behavior.  
- **Alternative Explanations**:  
  - g3 may affect neighbors (e.g., "down_right" stencil).  
  - Rules may depend on the cell’s position (e.g., corner, edge).  

This skill applies to the given instance, with uncertainties noted for g3.
</trajectory_skill>

<trajectory_skill id="H17">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Supported Rules

### **g1**
- **When clicked cell is 0**:
  - The cell flips from 0 → 1.
  - Neighbors are updated as follows:
    - (clicked=0, neighbor=0) → neighbor remains 0.
    - (clicked=0, neighbor=1) → neighbor becomes 1.
- **When clicked cell is 1**:
  - The cell flips from 1 → 0.
  - Neighbors are updated as follows:
    - (clicked=1, neighbor=0) → neighbor remains 0.
    - (clicked=1, neighbor=1) → neighbor remains 1.

### **g2**
- **When clicked cell is 0**:
  - The cell flips from 0 → 1.
  - Neighbors are updated as follows:
    - (clicked=0, neighbor=0) → neighbor remains 0.
    - (clicked=0, neighbor=1) → neighbor becomes 1.
- **When clicked cell is 1**:
  - The cell flips from 1 → 0.
  - Neighbors are updated as follows:
    - (clicked=1, neighbor=0) → neighbor remains 0.
    - (clicked=1, neighbor=1) → neighbor becomes 0.

### **g3**
- **When clicked cell is 0**:
  - The cell flips from 0 → 1.
  - Neighbors are updated as follows:
    - (clicked=0, neighbor=0) → neighbor remains 0.
    - (clicked=0, neighbor=1) → neighbor becomes 0.
- **When clicked cell is 1**:
  - The cell flips from 1 → 0.
  - Neighbors are updated as follows:
    - (clicked=1, neighbor=0) → neighbor remains 0.
    - (clicked=1, neighbor=1) → neighbor remains 1.

## Application Procedure

1. **Identify the glyph of the clicked cell** (g1, g2, or g3).
2. **Check the current value of the clicked cell** (0 or 1).
3. **Apply the corresponding rule for the glyph and cell value**:
   - For **g1/g2/g3**, determine the cell's flip (0→1 or 1→0).
   - For **neighbors**, apply the neighbor_table based on the clicked cell's value and the neighbor's original value.
4. **Update all affected cells simultaneously** using the original board state before the click.
5. **Clip at board boundaries** and **ignore cells not in the stencil**.

## Unresolved Cases
- The neighbor_table for **g2** when the clicked cell is 1 (11 → 0) conflicts with some observed steps (e.g., fourth trajectory step). This may indicate a boundary condition or stencil-specific behavior not fully captured by the current rules.
- The exact stencils (e.g., "up_left", "up_right_down") for each glyph are not explicitly defined, so neighbor effects may vary based on position.

## Evidence
- **g1**: Confirmed via steps 3, 6, and 7 (neighbors affected by 0→1 and 1→0).
- **g2**: Confirmed via steps 2, 4, and 5 (neighbors affected by 0→1 and 1→0).
- **g3**: Confirmed via steps 1 and 6 (neighbors affected by 0→1 and 1→0).

This skill applies to any board configuration and goal, as the rules are derived from the observed transitions and are consistent with the provided trajectories.
```
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0).  
  - **Neighbor Effects**:  
    - If the clicked cell is **1**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
    - If the clicked cell is **0**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
  - **Supporting Evidence**:  
    - Clicking **G (g1, 1)** in step 3: G flips to 0, and right neighbor **H (1)** remains 1.  
    - Clicking **A (g1, 1)** in step 4: A flips to 0, and right neighbor **B (0)** remains 0.  
  - **Unresolved Cases**:  
    - No explicit examples of g1 when clicked on 0. Rules may depend on position (e.g., corner vs. edge).

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips**.  
  - **Neighbor Effects**:  
    - If the clicked cell is **0**, the **left neighbor** is flipped if it was **1** (i.e., becomes 0).  
    - If the clicked cell is **1**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
  - **Supporting Evidence**:  
    - Clicking **H (g2, 0)** in step 2: H flips to 1, and left neighbor **G (1)** becomes 0.  
    - Clicking **D (g2, 0)** in step 5: D flips to 1, and left neighbor **C (1)** becomes 1 (no flip).  
  - **Unresolved Cases**:  
    - No explicit examples of g2 when clicked on 1. Rules may vary based on position.

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips**.  
  - **Neighbor Effects**:  
    - If the clicked cell is **0**, the **left neighbor** is flipped if it was **1** (i.e., becomes 0).  
    - If the clicked cell is **1**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
  - **Supporting Evidence**:  
    - Clicking **E (g3, 0)** in step 1: E flips to 1, and left neighbor **D (1)** becomes 0.  
    - Clicking **A (g3, 1)** in step 4: A flips to 0, and right neighbor **B (0)** remains 0.  
  - **Unresolved Cases**:  
    - No explicit examples of g3 when clicked on 1. Rules may depend on position (e.g., corner vs. edge).

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Determine the original state** of the clicked cell and its neighbors.  
3. **Apply the rule** for the glyph:  
   - **Flip the clicked cell** (0→1 or 1→0).  
   - For **g1**, check the **right neighbor** and flip if it was 1 (when clicked cell is 1) or 0 (when clicked cell is 0).  
   - For **g2**, check the **left neighbor** and flip if it was 1 (when clicked cell is 0) or the **right neighbor** if it was 1 (when clicked cell is 1).  
   - For **g3**, check the **left neighbor** and flip if it was 1 (when clicked cell is 0) or the **right neighbor** if it was 1 (when clicked cell is 1).  
4. **Simultaneously apply all changes** using the original board state.  
5. **Repeat** for subsequent clicks.  

**Note**: Rules are inferred from the provided trajectory. Unresolved cases may depend on the clicked cell's position (e.g., corners vs. edges).
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**1. Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked, it **flips itself** (0 becomes 1 or vice versa).  
  - **Evidence**: Clicking cell **I** (glyph `g1`, value 1) in the fourth step changed it to 0.  
  - **Applicability**: This rule applies to any cell with glyph `g1` regardless of its value. If the cell is 0, it becomes 1; if 1, it becomes 0.  
  - **Uncertainty**: No other instances of `g1` being clicked are provided, so this rule is based on a single observation.  

**2. Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked:  
  - If the clicked cell is **1**, it **flips itself** and the cell to its **right** (same row).  
  - If the clicked cell is **0**, it **flips itself** and the cell to its **left** (same row).  
  - **Evidence**:  
    - Step 3: Clicking **B** (glyph `g2`, value 1) flipped **B** and **C** (right neighbor).  
    - Step 3: Clicking **B** (value 1) caused **B** to flip to 0 and **C** to flip to 0.  
  - **Applicability**: This rule applies to any cell with glyph `g2` in the same row.  
  - **Uncertainty**: No data for `g2` when clicked on a 0 cell is available, so this rule is inferred from one observation.  

**3. Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked:  
  - If the clicked cell is **0**, it **flips itself** and the cells to its **left** (same row) and **down** (same column).  
  - If the clicked cell is **1**, it **flips itself** and the cells to its **left** (same row) and **up** (same column).  
  - **Evidence**:  
    - Step 1: Clicking **C** (glyph `g3`, value 0) flipped **A**, **B**, and **C**. This suggests flipping the entire row (A, B, C) and the cell below (D).  
    - Step 2: Clicking **E** (glyph `g3`, value 0) flipped **D** and **E** (left and down).  
  - **Applicability**: This rule applies to any cell with glyph `g3` in the same row and column.  
  - **Uncertainty**: The rule for `g3` when the clicked cell is 1 is based on limited data (only one instance of a 1 being clicked).  

---

### **Application Procedure**  
To predict the board after a new click:  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the corresponding rule** for the glyph:  
   - **g1**: Flip the clicked cell.  
   - **g2**: If clicked cell is 1, flip itself and right neighbor; if 0, flip itself and left neighbor.  
   - **g3**: If clicked cell is 0, flip itself, left neighbor, and down neighbor; if 1, flip itself, left neighbor, and up neighbor.  
4. **Simultaneously update all affected cells** using the original board state before the click.  
5. **Clip at boundaries** (e.g., no cells beyond the grid).  

---

### **Unresolved Cases**  
- The rules for **g3** when the clicked cell is 1 are not fully confirmed due to limited data.  
- The rule for **g2** when the clicked cell is 0 is inferred from a single step and may not hold universally.  
- The rules for **g1** are based on a single observation and may not account for edge cases.  

This skill is grounded in the provided trajectory but acknowledges uncertainties due to limited data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**Glyph g1:**
- **When clicked cell is 0**:  
  - The clicked cell **flips** (0 → 1).  
  - No neighbors are affected.  
- **When clicked cell is 1**:  
  - The clicked cell **remains unchanged** (1 → 1).  
  - No neighbors are affected.  

**Glyph g2:**
- **When clicked cell is 0 or 1**:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - No neighbors are affected.  

**Glyph g3:**
- **When clicked cell is 1**:  
  - The clicked cell **flips** (1 → 0).  
  - The **left neighbor** (e.g., D when clicking E) is **flipped** if it was 1 (1 → 0).  
  - The **down neighbor** (e.g., H when clicking E) remains unchanged.  
  - Other neighbors (e.g., right, up) are unaffected.  

---

#### **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's state:  
   - **g1**:  
     - If clicked cell is 0 → flip it.  
     - If clicked cell is 1 → no change.  
   - **g2**:  
     - Flip the clicked cell regardless of its state.  
   - **g3**:  
     - Flip the clicked cell if it is 1.  
     - If the left neighbor exists and was 1, flip it to 0.  
     - Down neighbor remains unchanged.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

#### **Supported Rules and Uncertainties**

- **g1** rules are confirmed by steps where clicking D (g1, 0) flipped it and clicking D (g1, 1) left it unchanged.  
- **g2** rules are confirmed by steps where clicking F (g2, 1) flipped it and clicking B (g2, 0) flipped it.  
- **g3** rules are inferred from the third step (clicking E, g3, 1) flipping E and D, but **uncertain** for other neighbors (e.g., H).  

**Unresolved Cases**:  
- The exact neighbor behavior for g3 when clicked is 1 is not fully determined due to inconsistent outcomes in different positions.  
- The rule for g1 when clicked is 1 is based on a single observation (step 5), which may not generalize.  

This skill applies to the given instance and assumes the rules hold for other boards and goals.
</trajectory_skill>