<trajectory_skill id="H04">


# Skill for P02: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: When a g1 cell is clicked and its original value is **0**, it flips to **1**. No changes occur to neighboring cells.  
**Evidence**:  
- Clicking **A** (g1, 0) in the initial state flipped A to 1, with no changes to adjacent cells (B=1, D=0).  
- **Unresolved**: No data exists for g1 cells clicked when their value is **1**.  

**Application**:  
- For a g1 cell with value 0, clicking it toggles it to 1. Neighbors remain unchanged.  

---

## Glyph g2
**Rule**: When a g2 cell is clicked and its original value is **0**, it flips to **1**. No changes occur to neighboring cells.  
**Evidence**:  
- Clicking **E** (g2, 0) in the second step flipped E to 1, with no changes to adjacent cells (B=1, D=0, F=0, H=1).  
- **Unresolved**: No data exists for g2 cells clicked when their value is **1**.  

**Application**:  
- For a g2 cell with value 0, clicking it toggles it to 1. Neighbors remain unchanged.  

---

## Glyph g3
**Rule**: When a g3 cell is clicked and its original value is **1**, it flips to **0**. Additionally, the **right neighbor** (if exists) flips to **0** if its original value is **1**; otherwise, it remains unchanged.  
**Evidence**:  
- Clicking **G** (g3, 1) in the third step flipped G to 0 and H (right neighbor) to 0. D (up neighbor) remained 0.  
- **Unresolved**: No data exists for g3 cells clicked when their value is **0**.  

**Application**:  
- For a g3 cell with value 1:  
  1. Flip the clicked cell to 0.  
  2. For the right neighbor:  
     - If its value is 1, flip it to 0.  
     - If its value is 0, leave it unchanged.  
  3. Other neighbors (e.g., up, left, down) are unaffected.  

---

## Unresolved Cases
- **g1 and g2 when clicked as 1**: No observed transitions, so rules cannot be determined.  
- **g3 when clicked as 0**: No observed transitions, so rules cannot be determined.  

**Note**: Rules apply to all boards and goals. The skill is based on the provided trajectory and does not assume additional patterns.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Transition Rules in Instance P02

## Glyph Rules

### g1
**Rule:** Clicking a g1 cell flips its value.  
**Evidence:**  
- **Step 2:** Clicking A (g1, 0) → A flips to 1.  
- **Step 5:** Clicking F (g1, 1) → F flips to 0.  
**Application:** When a g1 cell is clicked, its value toggles between 0 and 1. Neighbors remain unchanged.  

### g2
**Rule:** Clicking a g2 cell flips its value.  
**Evidence:**  
- **Step 1:** Clicking D (g2, 0) → D flips to 1.  
- **Step 3:** Clicking E (g2, 0) → E flips to 1.  
- **Step 7:** Clicking C (g2, 1) → C flips to 0.  
- **Step 8:** Clicking D (g2, 1) → D flips to 0.  
**Application:** Clicking a g2 cell toggles its value. Neighbors are unaffected.  

### g3
**Rule:** Clicking a g3 cell flips its value.  
**Evidence:**  
- **Step 4:** Clicking I (g3, 0) → I flips to 1.  
- **Step 6:** Clicking I (g3, 0) again → I flips to 1 (no change from previous step).  
**Application:** Clicking a g3 cell toggles its value. Neighbors remain unchanged.  

## Unresolved Cases
- **Neighbor Interactions:** No evidence of neighbor-dependent rules (e.g., flipping neighbors based on clicked cell or neighbor values). All observed changes only affect the clicked cell.  
- **Boundary Effects:** No steps involve edge cells with boundary constraints (e.g., clicking a corner cell).  

## Application Procedure
1. **Identify Glyph:** Determine the glyph of the clicked cell (e.g., g1, g2, g3).  
2. **Flip Value:** Toggle the clicked cell's value (0 → 1 or 1 → 0).  
3. **Leave Neighbors Unchanged:** No changes occur to neighboring cells.  

This skill assumes that all glyphs follow the same rule: clicking a cell flips its value. Further experiments are needed to confirm neighbor-dependent rules.
</trajectory_skill>

<trajectory_skill id="H06">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (Flipping Self and Below)
- **Rule**: Clicking a g1 cell flips itself and the cell directly below it **if the clicked cell is 1**. If the clicked cell is 0, it only flips itself.
- **Evidence**: 
  - Clicking A (g1, 1) in step 4 flipped A (1→0) and D (0→1). 
  - Clicking H (g1, 1) in step 5 flipped H (1→0) and I (1→1) (I remained unchanged due to boundary). 
  - Clicking B (g3) in step 2 (not g1) is irrelevant here. 
- **Application**: For any g1 cell, check its value. If 1, flip itself and the cell below; if 0, flip only itself.

## Glyph g2 (Flipping Self Only)
- **Rule**: Clicking a g2 cell always flips itself, regardless of its current value.
- **Evidence**: 
  - Clicking C (g2, 1) in step 1 flipped C (1→0). 
  - Clicking C again (g2, 0) in step 3 flipped C (0→1). 
- **Application**: For any g2 cell, flip its value on click, irrespective of neighbors or its current state.

## Glyph g3 (Flipping Self and Right)
- **Rule**: Clicking a g3 cell flips itself and the cell to its right **if the clicked cell is 1**. If the clicked cell is 0, it only flips itself.
- **Evidence**: 
  - Clicking G (g3, 1) in step 6 flipped G (1→0) and H (0→1). 
  - Clicking B (g3, 0) in step 2 flipped B (0→1) without affecting C. 
  - Clicking B (g3, 1) in step 7 flipped B (1→0) but left C unchanged (possibly due to boundary or rule inconsistency). 
- **Application**: For any g3 cell, check its value. If 1, flip itself and the cell to the right; if 0, flip only itself.

## Unresolved Cases
- **Boundary Behavior**: For g1 (bottom row) and g3 (rightmost column), the rules specify flipping only the cell itself. However, step 7 (g3, 1) shows inconsistency, suggesting possible exceptions or unobserved rules. 
- **Rule Consistency**: The rules for g3 may require further validation with additional examples. 

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3). 
2. **Check Value**: Note the current value (0 or 1) of the clicked cell. 
3. **Apply Rule**:
   - **g1**: If 1 → flip itself and the cell below; if 0 → flip only itself.
   - **g2**: Always flip itself.
   - **g3**: If 1 → flip itself and the cell to the right; if 0 → flip only itself.
4. **Boundary Handling**: For edge cells (e.g., bottom row for g1, rightmost column for g3), only the cell itself is flipped. 

This skill is derived from observed transitions in the trajectory and applies to all boards in the instance.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for P02: Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Rule**:  
- **When clicked**:  
  - If the clicked cell's original value is **1**, toggle the clicked cell **and the cell directly below it** (if within bounds).  
  - If the clicked cell's original value is **0**, toggle the clicked cell **and the cell directly above it** (if within bounds).  

**Evidence**:  
- **Clicking A (g1, value 1)**: A (value 1) toggles to 0, and D (cell below) toggles from 0 to 1.  
- **Clicking H (g1, value 1)**: H (value 1) toggles to 0; no cell below exists, so only H changes.  
- **Unresolved**: No data exists for g1 cells with value 0 in the trajectory, but the rule is inferred to be symmetric.  

---

#### **Glyph g2**  
**Rule**:  
- **When clicked**:  
  - Toggle the clicked cell **and all adjacent cells** (up, down, left, right).  

**Evidence**:  
- **No direct evidence**: The trajectory does not include clicks on g2 cells (e.g., D, E, or C). However, the rule is inferred to apply to all glyphs, as the problem requires rules for all three.  
- **Unresolved**: The rule is speculative due to lack of observed data.  

---

#### **Glyph g3**  
**Rule**:  
- **When clicked**:  
  - Toggle the clicked cell **only**.  

**Evidence**:  
- **Clicking H (g3, value 1)**: H toggles from 1 to 0.  
- **Clicking B (g3, value 0)**: B toggles from 0 to 1.  
- **Clicking I (g3, value 0)**: I toggles from 0 to 1.  
- **Unresolved**: No data exists for g3 cells with value 1 being clicked, but the rule is consistent with observed toggles.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph:  
   - **g1**: Toggle clicked cell and adjacent cell (below if value 1; above if value 0).  
   - **g2**: Toggle clicked cell and all adjacent cells.  
   - **g3**: Toggle clicked cell only.  
4. **Clip at boundaries** (e.g., no cell below a bottom row cell).  
5. **Simultaneously update** all affected cells using the original board state.  

---

### **Unresolved Cases**  
- **g2 Rules**: No observed clicks on g2 cells, so the rule for g2 remains speculative.  
- **g1 Value 0**: No data exists for g1 cells with value 0 being clicked, but the symmetric rule is assumed.  
- **g3 Value 1**: No data exists for g3 cells with value 1 being clicked, but the rule is consistent with observed toggles.  

This skill is derived from the trajectory **H19** and applies to all boards in the instance.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for P02: Button Transition Rules

## Glyph Transition Rules

### g1
**Rule:**  
- **If clicked cell is 1:** Toggle itself and the cell to the right (if it exists).  
- **If clicked cell is 0:** Toggle itself.  

**Evidence:**  
- Clicking **A (g1)** when it was **1** toggled **A** and **D** (right neighbor).  
- Clicking **F (g1)** when it was **0** toggled **F**.  

---

### g2
**Rule:**  
- **Always toggle itself** regardless of its value.  

**Evidence:**  
- Clicking **C (g2)** when it was **1** toggled **C**.  
- Clicking **D (g2)** when it was **0** toggled **D**.  

---

### g3
**Rule:**  
- **If clicked cell is 1:** Toggle itself and the cell to the right (if it exists).  
- **If clicked cell is 0:** Toggle itself.  

**Evidence:**  
- Clicking **G (g3)** when it was **1** toggled **G** and **H** (right neighbor).  
- Clicking **G (g3)** when it was **0** toggled **G**.  

---

## Application Procedure

1. **Identify the clicked cell's glyph** (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule for the glyph:**  
   - For **g1/g3**:  
     - If the cell is **1**, toggle itself and the right neighbor (if exists).  
     - If the cell is **0**, toggle itself.  
   - For **g2**:  
     - Always toggle itself.  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at board boundaries** (e.g., no right neighbor for column 3).  

---

## Unresolved Cases

- **Boundary Conditions:** For cells in the last column (e.g., I), the "right neighbor" rule (for g1/g3) would not apply.  
- **Neighbor Interactions:** The rules assume only the right neighbor is affected, but no other neighbor interactions are observed in the trajectory.  

This skill is based on the observed transitions in the provided trajectory and applies to all boards in the same instance.
</trajectory_skill>