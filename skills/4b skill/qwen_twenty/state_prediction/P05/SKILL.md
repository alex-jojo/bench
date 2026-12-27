<trajectory_skill id="H01">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- When a cell with glyph **g1** is clicked:  
  - The cell **flips** (0→1 or 1→0).  
  - If the cell has a **cell below it**, that cell **flips to 1**.  

**Applicability:**  
- Applies to all cells with glyph g1.  
- If the cell is at the bottom row (no cell below), only the cell itself flips.  

**Evidence:**  
- Clicking **F (g1)** in step 5: F (1→0) and I (0→1).  
- Clicking **H (g1)** in step 7: H (1→0) (no cell below).  

---

#### **Glyph g2**  
**Rule:**  
- When a cell with glyph **g2** is clicked:  
  - The cell **flips** (0→1 or 1→0).  
  - If the cell is in **row 3, column 1** (G), it **affects the cell two rows above and two columns to the right (C)**.  

**Applicability:**  
- Applies to all cells with glyph g2.  
- The special case for G (row 3, column 1) flips C (row 1, column 3).  

**Evidence:**  
- Clicking **G (g2)** in step 2: G (0→1).  
- Clicking **G (g2)** in step 4: G (1→0) and C (1→0).  
- Clicking **C (g2)** in step 3: C (1→0).  

---

#### **Glyph g3**  
**Rule:**  
- When a cell with glyph **g3** is clicked:  
  - The cell **flips** (0→1 or 1→0).  
  - The **right neighbor** **flips to 1** (regardless of its original state).  

**Applicability:**  
- Applies to all cells with glyph g3.  
- If the right neighbor is out of bounds, it is **not affected**.  

**Evidence:**  
- Clicking **E (g3)** in step 1: E (1→0) and F (0→1).  
- Clicking **D (g3)** in step 6: D (0→1) and E (0→1).  

---

### **Unresolved Cases**  
- **g2 Rule Ambiguity:** The rule for g2 depends on the cell's position (e.g., G in row 3, column 1). No general stencil-based rule is clear for all g2 cells.  
- **g1 Rule for Non-Adjacent Cells:** The rule for g1 assumes a cell below, but no explicit stencil is defined for all cases.  

### **Application Procedure**  
1. **For g1:**  
   - Click the cell.  
   - Flip the cell itself.  
   - If the cell has a cell below, flip that cell to 1.  

2. **For g2:**  
   - Click the cell.  
   - Flip the cell itself.  
   - If the cell is G (row 3, column 1), flip C (row 1, column 3).  

3. **For g3:**  
   - Click the cell.  
   - Flip the cell itself.  
   - Flip the right neighbor to 1.  

**Note:** Rules are based on observed transitions in trajectory H01. Unresolved cases may require further observations.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rules:**  
- **Clicked on 0:**  
  - The clicked cell **remains 0**.  
  - The **down neighbor** (e.g., E for B) is **flipped** from 0 → 1 if it was 0.  
  - Other neighbors (e.g., left, right) are **unchanged**.  
- **Clicked on 1:**  
  - No explicit evidence in the trajectory.  
  - **Unresolved** (requires further observations).  

**Supporting Evidence:**  
- Clicking **B (g1, 0)** caused **E (down)** to flip from 0 → 1.  
- No data for g1 when clicked on 1.  

---

#### **Glyph g2**  
**Rules:**  
- **Clicked on 1:**  
  - The clicked cell **flips to 0**.  
  - All **neighbors** (e.g., B and F for C) are **set to 0** regardless of their original value.  
- **Clicked on 0:**  
  - No explicit evidence in the trajectory.  
  - **Unresolved** (requires further observations).  

**Supporting Evidence:**  
- Clicking **C (g2, 1)** caused **C → 0**, **B → 0**, and **F → 0**.  
- Neighbors are always set to 0 when clicked on 1.  

---

#### **Glyph g3**  
**Rules:**  
- **Clicked on 0:**  
  - The clicked cell **flips to 1**.  
  - The **right neighbor** (e.g., F for E) is **flipped** from 0 → 1 if it was 0.  
  - Other neighbors (e.g., left, down) are **unchanged**.  
- **Clicked on 1:**  
  - The clicked cell **flips to 0**.  
  - All **neighbors** (e.g., C, E, G for D) are **set to 0** regardless of their original value.  

**Supporting Evidence:**  
- Clicking **I (g3, 0)** caused **I → 1** (no neighbor change).  
- Clicking **E (g3, 0)** caused **E → 1** and **F (right) → 1**.  
- Clicking **D (g3, 1)** caused **D → 0**, **E → 0**, and **G → 0**.  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the rule for the glyph and clicked value**:  
   - For **g1**:  
     - If clicked on 0, flip the **down neighbor** (if 0 → 1).  
     - If clicked on 1, no rule confirmed.  
   - For **g2**:  
     - If clicked on 1, flip the clicked cell to 0 and set all neighbors to 0.  
     - If clicked on 0, no rule confirmed.  
   - For **g3**:  
     - If clicked on 0, flip the clicked cell to 1 and flip the **right neighbor** (if 0 → 1).  
     - If clicked on 1, flip the clicked cell to 0 and set all neighbors to 0.  
4. **Apply changes simultaneously** using the original board state.  

### Unresolved Cases  
- **g1** and **g2** when clicked on 0: No evidence in the trajectory to confirm rules.  
- **g1** when clicked on 1: No observations provided.  
- **g2** when clicked on 0: No evidence to confirm rules.  

This skill is based on the observed transitions in the provided trajectory and cannot generalize beyond the given evidence.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g2**  
**Rules:**  
- **When clicked cell is 1:**  
  - The cell flips to 0.  
  - **Neighbors (up, right, down):**  
    - If the neighbor is 0, it remains 0.  
    - If the neighbor is 1, it remains 1.  
- **When clicked cell is 0:**  
  - The cell flips to 1.  
  - **Neighbors (up, right, down):**  
    - If the neighbor is 0, it becomes 1.  
    - If the neighbor is 1, it becomes 0.  

**Evidence:**  
- **Step 1:** Clicking A (g2, value 1) → A becomes 0. Neighbors B and D remain 0.  
- **Step 3:** Clicking C (g2, value 0) → C becomes 1. Neighbor D (0) becomes 1.  
- **Step 4:** Clicking E (g3, value 1) → E becomes 0. Neighbor F (0) becomes 1.  

**Application:**  
- For g2, the stencil affects up, right, and down neighbors. The neighbor_table is:  
  - (0,0) → 1  
  - (0,1) → 0  
  - (1,0) → 0  
  - (1,1) → 1  

---

#### **Glyph g3**  
**Rules:**  
- **When clicked cell is 0:**  
  - The cell flips to 1.  
  - **Right neighbor:**  
    - If the neighbor is 0, it becomes 1.  
    - If the neighbor is 1, it becomes 0.  
- **When clicked cell is 1:**  
  - The cell flips to 0.  
  - **Right neighbor:**  
    - If the neighbor is 0, it becomes 1.  
    - If the neighbor is 1, it becomes 0.  

**Evidence:**  
- **Step 2:** Clicking D (g3, value 0) → D becomes 1. Right neighbor E (0) becomes 1.  
- **Step 4:** Clicking E (g3, value 1) → E becomes 0. Right neighbor F (0) becomes 1.  
- **Step 5:** Clicking I (g3, value 1) → I becomes 0. No right neighbor.  

**Application:**  
- For g3, the stencil affects only the **right neighbor**. The neighbor_table is:  
  - (0,0) → 1  
  - (0,1) → 0  
  - (1,0) → 1  
  - (1,1) → 0  

---

#### **Glyph g1**  
**Rules:**  
- **Unverified:**  
  - No steps in the trajectory involve clicking g1 cells (B, F, H).  
  - The initial state and goal state for g1 cells (B: 0 → 0, F: 0 → 1, H: 0 → 0) suggest changes, but no direct evidence of transition rules.  
  - **Possible inference:**  
    - Similar to g2 or g3, but rules are not determined from the provided data.  

**Evidence:**  
- **Unconfirmed:**  
  - No clicks on g1 in the trajectory.  
  - Final goal state for F (g1) is 1, but this result is due to g3's effect (step 4).  

**Application:**  
- **Unresolved:**  
  - Rules for g1 cannot be inferred from the given trajectory. Further observations are required.  

---

### **Summary of Supported Rules**  
- **g2:** Flips the cell and affects up, right, and down neighbors based on the neighbor_table.  
- **g3:** Flips the cell and affects only the right neighbor based on the neighbor_table.  
- **g1:** No confirmed rules from the provided trajectory.  

### **Unresolved Cases**  
- **g1:** Rules are not determined due to lack of observed clicks.  
- **Boundary conditions:** Rules for g2 and g3 at edges (e.g., A, I) are consistent with the provided data.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

#### **Rule for g1**  
**Applicability:** When a cell with glyph `g1` is clicked, it flips its value (0 → 1 or 1 → 0). No other cells are affected.  
**Supporting Evidence:**  
- Clicking `F` (g1) in the third step: Cell `F` changes from 0 → 1. No other cells are modified.  
- Clicking `F` again in the fourth step: Cell `F` changes from 1 → 0. No other cells are modified.  

#### **Rule for g2**  
**Applicability:** When a cell with glyph `g2` is clicked, it flips its value (0 → 1 or 1 → 0). No other cells are affected.  
**Supporting Evidence:**  
- Clicking `G` (g2) in the second step: Cell `G` changes from 0 → 1. No other cells are modified.  
- Clicking `G` again in the fifth step: Cell `G` changes from 1 → 0. No other cells are modified.  
- Clicking `C` (g2) in the sixth step: Cell `C` changes from 0 → 1. No other cells are modified.  

#### **Rule for g3**  
**Applicability:** When a cell with glyph `g3` is clicked, it flips its value (0 → 1 or 1 → 0). Additionally:  
- If the clicked cell was **1**, the **right neighbor** is flipped if it was **1**.  
- If the clicked cell was **0**, the **right neighbor** is flipped if it was **1**.  
**Supporting Evidence:**  
- Clicking `E` (g3) in the first step: Cell `E` changes from 1 → 0, and right neighbor `F` changes from 1 → 0.  
- Clicking `E` (g3) in the fourth step: Cell `E` changes from 0 → 1, and right neighbor `F` changes from 1 → 0.  
- Clicking `G` (g3) in the fifth step: Cell `G` changes from 1 → 0, and right neighbor `I` changes from 1 → 0.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell:  
   - If it is **0**, flip it to **1** (for g1, g2, and g3).  
   - If it is **1**, flip it to **0** (for g1, g2, and g3).  
3. **For g3 only:**  
   - Check the **right neighbor** of the clicked cell.  
   - If the right neighbor was **1**, flip it to **0**.  
   - If the right neighbor was **0**, leave it unchanged.  
4. **Apply changes simultaneously** using the original board state before the click.  
5. **Do not trigger chained clicks** or modify other cells beyond the rules above.  

---

### **Unresolved Cases**  
- The rule for `g2` does not involve affecting neighbors, as observed in all steps.  
- The rule for `g3` consistently affects the right neighbor when the clicked cell is flipped, but this behavior is not explicitly defined in the problem description.  
- The rule for `g1` is strictly a flip of the clicked cell with no neighbor effects, as observed in all steps.  

This skill is derived from the observed transitions in the provided trajectory and applies to the given board configuration.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
# Skill for Instance P05

## Supported Rules

### g2
- **When clicked and the cell is 0**: Flips to 1, and the **left neighbor** flips.
- **When clicked and the cell is 1**: Flips to 0, and **no neighbors** are affected.

**Evidence**:  
- Clicking **C (g2, 0)** in the initial state (000101101) caused **C to flip to 1** and **B (left neighbor) to flip to 1**.  
- Clicking **C (g2, 1)** in the fourth step (001000101) caused **C to flip to 0** with **no changes to neighbors**.  
- Clicking **A (g2, 0)** in the fifth step (000000101) caused **A to flip to 1** with **no changes to neighbors** (since A is on the leftmost column).

### g3
- **When clicked and the cell is 1**: Flips to 0, and the **right neighbor** flips if it was 0.

**Evidence**:  
- Clicking **D (g3, 1)** in the second step (001101101) caused **D to flip to 0** and **E (right neighbor) to flip to 1**.  
- Clicking **E (g3, 1)** in the third step (001011101) caused **E to flip to 0** with **no changes to neighbors** (since the right neighbor, F, was 1).  

### g1
- **No evidence** in the recorded attempts to determine the rules.  
- The trajectory does not include any clicks on g1 (buttons B, F, H). Thus, the behavior of g1 remains untested and cannot be inferred from the given data.

## Application Procedure

1. **For g2**:  
   - If the clicked cell is 0, flip it to 1 and toggle the left neighbor.  
   - If the clicked cell is 1, flip it to 0 and leave neighbors unchanged.  
   - **Boundary cases**: If the cell is on the leftmost column, no left neighbor exists, so only the clicked cell is flipped.

2. **For g3**:  
   - If the clicked cell is 1, flip it to 0 and toggle the right neighbor if it was 0.  
   - If the clicked cell is 0, no rule is defined (no evidence in the trajectory).

3. **For g1**:  
   - No rules can be determined from the provided trajectory. Further observations are required to infer the behavior of g1.

## Unresolved Cases
- The rules for **g1** are not supported by the recorded attempts.  
- The behavior of g3 when the clicked cell is 0 is untested and cannot be inferred.  
- The rules for g1 may require additional data to be fully determined.
```
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). **No neighbors are affected** regardless of the cell's original value.
- **Supporting Evidence**:
  1. **Step 2**: Clicking **B (g1, 1)** flipped it to 0, with no changes to neighbors (A=0, C=1, D=1).
  2. **Step 4**: Clicking **H (g1, 0)** flipped it to 1, with no changes to neighbors (G=1, I=0).
- **Applicability**: This rule applies to all cells with glyph g1, regardless of their initial value (0 or 1).

---

#### **Glyph g3**
- **Rule**: 
  - **If clicked on 0**: The cell **flips** (0→1), and the **right neighbor** flips if it was 1 (1→0).
  - **If clicked on 1**: The cell **flips** (1→0), and **no neighbors are affected**.
- **Supporting Evidence**:
  1. **Step 1**: Clicking **D (g3, 0)** flipped it to 1 and caused **E (right neighbor)** to flip from 1→0.
  2. **Step 3**: Clicking **I (g3, 1)** flipped it to 0, with no changes to neighbors (H=0, G=1).
- **Applicability**: This rule applies to all cells with glyph g3. The right neighbor is the only affected cell when clicked on 0.

---

#### **Glyph g2**
- **Rule**: **Not determined** from the given trajectory. No clicks on g2 occurred in the recorded attempts. The initial state includes g2 cells (A, C, G) with values 0, 1, 1, but no transitions were observed for these cells. 
- **Uncertainty**: The rules for g2 cannot be inferred from the provided evidence. Further clicks on g2 cells are required to determine their behavior.

---

### Application Procedure
1. **For g1**:
   - Click any cell with glyph g1. The cell flips (0→1 or 1→0), and no neighbors are modified.
2. **For g3**:
   - If the cell is **0**, flip it and flip the **right neighbor** (if it was 1).
   - If the cell is **1**, flip it only.
3. **For g2**:
   - **No rules can be inferred** from the given trajectory. Further observations are needed.

---

### Resolved Cases
- **g1** and **g3** rules are fully determined based on the trajectory.
- **g2** remains unresolved due to lack of observed transitions.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Supported Rules:**
- **g1**: When clicked, the cell flips (0→1 or 1→0). Neighbors remain unchanged.
- **g2**: When clicked, the cell flips (0→1 or 1→0). Neighbors remain unchanged.
- **g3**: When clicked, the cell flips (0→1 or 1→0). Neighbors remain unchanged.

**Application Procedure:**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the current state** of the clicked cell (0 or 1).
3. **Flip the clicked cell** to the opposite value (0→1 or 1→0).
4. **Leave all neighbors unchanged** (no additional modifications to adjacent cells).
5. **Apply the rule simultaneously** to all affected cells using the original board state before the click.

**Supporting Evidence:**
- **Step 1 (g1, F=0→1):** Clicking F (g1) flipped it from 0 to 1. Neighbors (E=1, G=1) remained unchanged.
- **Step 2 (g2, A=1→0):** Clicking A (g2) flipped it from 1 to 0. Neighbor B (0) remained unchanged.
- **Step 3 (g3, I=1→0):** Clicking I (g3) flipped it from 1 to 0. Neighbor H (1) remained unchanged.
- **Step 4 (g2, C=0→1):** Clicking C (g2) flipped it from 0 to 1. Neighbors B (0) and D (1) remained unchanged.
- **Step 5 (g1, B=1→0):** Clicking B (g1) flipped it from 1 to 0. Neighbors A (0) and C (1) remained unchanged.

**Unresolved Cases:**
- The rules do not account for interactions between multiple clicks or boundary conditions (e.g., edge cells with no neighbors). However, the provided trajectory does not include such scenarios, so these cases remain untested.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked and its value is **1**, it **flips itself to 0** and **flips its neighbors that are 1** to 0.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking **A (g1, 1)**: A becomes 0, D (1→0), B (0→0).  
  - **Step 3**: Clicking **H (g1, 1)**: H becomes 0, G (0→0), I (0→0).  
  - **Step 4**: Clicking **I (g3, 1)**: I becomes 1, G (0→1).  
  - **Step 5**: Clicking **G (g2, 0)**: G becomes 1, D (1→0).  
- **Unresolved Cases**: The rule for g1 is consistent in steps 2 and 3, but step 4 involves g3, not g1. No evidence directly contradicts the rule for g1.  

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked and its value is **0**, it **flips itself to 1** and **flips its neighbors that are 1** to 0.  
- **Supporting Evidence**:  
  - **Step 5**: Clicking **G (g2, 0)**: G becomes 1, D (1→0), H (0→0).  
  - **Step 4**: Clicking **I (g3, 1)**: G (0→1).  
- **Unresolved Cases**: The rule for g2 is supported by step 5, but no other steps involve g2. No evidence contradicts this rule.  

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked and its value is **1**, it **flips itself to 0** and **flips its neighbors that are 1** to 0.  
- **Supporting Evidence**:  
  - **Step 1**: Clicking **E (g3, 1)**: E becomes 0, D (1→0), F (1→0).  
  - **Step 4**: Clicking **I (g3, 1)**: I becomes 1, G (0→1).  
- **Unresolved Cases**: The rule for g3 is consistent in steps 1 and 4, but step 4 involves g3 and g2. No evidence contradicts this rule.  

---

### **Application Procedure**
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the current value** of the clicked cell and its neighbors.  
3. **Apply the rule** based on the glyph:  
   - **g1**: If the clicked cell is **1**, flip itself to 0 and flip neighbors that are 1 to 0.  
   - **g2**: If the clicked cell is **0**, flip itself to 1 and flip neighbors that are 1 to 0.  
   - **g3**: If the clicked cell is **1**, flip itself to 0 and flip neighbors that are 1 to 0.  
4. **Update all affected cells simultaneously** using the original board state before the click.  
5. **Clip at board boundaries** and ignore cells outside the 3x3 grid.  

---

### **Unverified Cases**
- The rules for g1, g2, and g3 are inferred from the provided trajectory but are not fully validated by other steps.  
- No evidence directly contradicts the inferred rules, but further steps or trials would be needed to confirm their universality.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: Clicking a cell with glyph `g1` flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
- **g2**: Clicking a cell with glyph `g2` flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
- **g3**: Clicking a cell with glyph `g3` flips its value (0 → 1 or 1 → 0). No neighbors are affected.  

**Supporting Evidence:**

- **g1**:  
  - Clicking `H` (g1, value 1) → flips to 0.  
  - Clicking `B` (g1, value 1) → flips to 0.  
  - Clicking `F` (g1, value 0) → flips to 1.  
  - All instances show a direct flip of the clicked cell, with no neighbor changes.  

- **g2**:  
  - Clicking `C` (g2, value 0) → flips to 1.  
  - Clicking `C` (g2, value 1) → flips to 0.  
  - No neighbor changes observed.  

- **g3**:  
  - Clicking `D` (g3, value 1) → flips to 0.  
  - No other instances of `g3` in the trajectory, but the rule is inferred to match `g1` and `g2` based on the consistent behavior of flipping.  

**Application Procedure:**  
1. **Identify the clicked cell's glyph** (e.g., `g1`, `g2`, or `g3`).  
2. **Check the cell's original value** (0 or 1).  
3. **Flip the cell's value** (0 → 1 or 1 → 0).  
4. **No neighbors are affected** unless additional rules are inferred from untested cases.  

**Unresolved Cases:**  
- The rules for `g3` are inferred from the single instance where clicking `D` (g3) flipped its value. No further evidence confirms whether `g3` interacts with neighbors.  
- The problem statement suggests that glyphs may affect neighbors differently based on the cell's value, but the given trajectory does not show such interactions. This remains untested and requires further observations.  

**Trajectory IDs:**  
- **H09**: All steps confirm that clicking any glyph flips its value without affecting neighbors.  

**Terminal Reward:**  
- The successful trajectory (H09) matches the goal by flipping cells to achieve `100001000`, confirming the rules apply to the goal.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule:**  
- **When clicked is 0:**  
  - The clicked cell flips from 0 to 1.  
  - All neighboring cells are set to 1, regardless of their original values.  

**Supporting Evidence:**  
- Clicking **F (g1, 0)** in the trajectory flipped it to 1 and set its neighbors (C, E, I) to 1.  
- The neighbor_table for (clicked=0, neighbor=0) and (clicked=0, neighbor=1) both result in the neighbor becoming 1.  

**Applicability:**  
- Applies to any g1 cell when clicked with value 0.  
- **Unresolved:** No evidence for g1 when clicked is 1.  

---

#### **g2**  
**Rule:**  
- **When clicked is 1:**  
  - The clicked cell flips from 1 to 0.  
  - Neighboring cells remain unchanged, regardless of their original values.  

**Supporting Evidence:**  
- Clicking **G (g2, 1)** flipped it to 0, and its neighbors (D, H) remained 1.  
- Clicking **A (g2, 1)** flipped it to 0, and its neighbors (B, D) remained 0.  

**Applicability:**  
- Applies to any g2 cell when clicked with value 1.  
- **Unresolved:** No evidence for g2 when clicked is 0.  

---

#### **g3**  
**Rule:**  
- **When clicked is 1:**  
  - The clicked cell flips from 1 to 0.  
  - Neighboring cells remain unchanged, regardless of their original values.  

**Supporting Evidence:**  
- Clicking **I (g3, 1)** flipped it to 0, and its neighbors (H, F) remained 1.  

**Applicability:**  
- Applies to any g3 cell when clicked with value 1.  
- **Unresolved:** No evidence for g3 when clicked is 0.  

---

### **Unresolved Cases**  
- **g1:** No data for when clicked is 1.  
- **g2 and g3:** No data for when clicked is 0.  
- **General:** Rules are inferred from the given trajectory, but other scenarios may require additional evidence.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the rule** for the glyph and the cell's value:  
   - For **g1 (0 → 1)**: Flip the cell and set all neighbors to 1.  
   - For **g2 (1 → 0)**: Flip the cell; neighbors remain unchanged.  
   - For **g3 (1 → 0)**: Flip the cell; neighbors remain unchanged.  
4. **Simultaneously update** all cells based on the original board state.  

**Note:** This skill is grounded in the observed trajectory (H10) and may not cover all edge cases. Further data would be needed to confirm rules for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
- **Rule**: Clicking a cell with value **1** flips it to **0**.  
  - If the cell is in an **even column**, the **cell to the right** (if exists) flips from **1** to **0**.  
  - If the cell is in an **odd column**, the **cell below** (if exists) flips from **1** to **0**.  
- **Example**:  
  - Clicking **B** (column 2, even) with value 1 → **B becomes 0**, and **C** (right) remains 1.  
  - Clicking **F** (column 3, odd) with value 1 → **F becomes 0**, and **I** (below) flips from 1 to 0.  

#### **Glyph g2**  
- **Rule**: Clicking a cell **flips its value** (0 → 1, 1 → 0).  
  - No neighbors are affected.  
- **Example**:  
  - Clicking **G** (value 1) → **G becomes 0**.  
  - Clicking **G** (value 0) → **G becomes 1**.  

#### **Glyph g3**  
- **Rule**: Clicking a cell with value **1** flips it to **0**.  
  - The **cell to the right** (if exists) flips from **1** to **0**.  
- **Example**:  
  - Clicking **D** (value 1) → **D becomes 0**, and **E** (right) flips from 1 to 0.  

---

### **Supporting Evidence**  
1. **g1**:  
   - Step 1: Clicking **B** (value 1) → **B becomes 0**, no neighbors change.  
   - Step 2: Clicking **F** (value 1) → **F becomes 0**, **I** (below) flips from 1 to 0.  
   - Step 8: Clicking **F** (value 0) → **F becomes 1** (flips).  

2. **g2**:  
   - Step 3: Clicking **G** (value 1) → **G becomes 0**.  
   - Step 5: Clicking **G** (value 0) → **G becomes 1**.  

3. **g3**:  
   - Step 4: Clicking **D** (value 1) → **D becomes 0**, **E** (right) flips from 1 to 0.  

---

### **Application Procedure**  
To predict the board after a click:  
1. **Identify the glyph** of the clicked cell.  
2. **Check its original value**:  
   - **g1**: If value is 1 → flip to 0. If in even column, flip right neighbor (1 → 0). If in odd column, flip down neighbor (1 → 0).  
   - **g2**: Flip the cell's value (0 → 1, 1 → 0).  
   - **g3**: If value is 1 → flip to 0. Flip right neighbor (1 → 0).  

3. **Apply changes simultaneously** using the original board state.  

---

### **Unresolved Cases**  
- **g1** behavior depends on column parity, but this is not explicitly confirmed in all steps.  
- **g3** rule may vary if the cell is at the edge (e.g., no right neighbor).  
- **g1** and **g3** may have additional neighbor rules not fully observed in the trajectory.  

This skill is based on the observed transitions and assumes consistent rules for each glyph.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**1. g1**  
- **When clicked on a cell with value 1:**  
  - The cell flips from **1 → 0**.  
  - **No neighbors are affected**.  
- **When clicked on a cell with value 0:**  
  - The cell flips from **0 → 1**.  
  - **No neighbors are affected**.  
  - **Uncertain** due to lack of observed examples.  

**2. g2**  
- **When clicked on a cell with value 1:**  
  - The cell flips from **1 → 0**.  
  - **No neighbors are affected**.  
- **When clicked on a cell with value 0:**  
  - The cell flips from **0 → 1**.  
  - **No neighbors are affected**.  
  - **Uncertain** due to lack of observed examples.  

**3. g3**  
- **When clicked on a cell with value 1:**  
  - The cell flips from **1 → 0**.  
  - **No neighbors are affected**.  
- **When clicked on a cell with value 0:**  
  - The cell flips from **0 → 1**.  
  - **No neighbors are affected**.  
  - **Uncertain** due to lack of observed examples.  

---

#### **Supporting Evidence**  
- **g1**: Clicking **B** (value 1) flipped it to 0, and neighbors (A=0, C=1, E=0) remained unchanged.  
- **g2**: Clicking **A** (value 1) flipped it to 0, and neighbors (B=1, D=1) remained unchanged.  
- **g3**: Clicking **I** (value 1) flipped it to 0, and neighbor **H** (value 0) remained unchanged.  
- **g3**: Clicking **D** (value 1) flipped it to 0, and neighbors (C=1, E=0, G=0) remained unchanged.  

**Unresolved Cases**:  
- The rules for clicking a cell with value **0** (e.g., g1 on 0, g2 on 0, g3 on 0) are **uncertain**. No observed examples in the trajectory provide data for these scenarios.  

---

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Flip the cell** to the opposite value (0 → 1 or 1 → 0).  
4. **Do not alter any neighboring cells**, as no evidence supports neighbor interactions.  
5. **Repeat** for subsequent clicks, ensuring all changes are applied simultaneously based on the original board state.  

**Note**: This skill is based solely on the observed trajectory. Rules for clicks on cells with value **0** remain unverified and may differ in untested cases.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a `g1` cell flips itself (0 ↔ 1). Neighbors are **unchanged** (remain as original values).  
- **Supporting Evidence**:  
  - **Step 5**: Clicking `B` (g1, original 0) flips `B` to 1. Neighbors `A` (0) and `C` (0) remain unchanged.  
  - **Step 6**: Clicking `H` (g1, original 0) flips `H` to 1. Neighbors `G` (0) and `I` (0) remain unchanged.  
  - **Step 4**: Clicking `A` (g1, original 1) flips `A` to 0. Neighbors `B` (0) and `D` (0) remain unchanged.  
- **Uncertainty**: No observed cases where a `g1` cell’s neighbor is 1. Rules for (0,1) and (1,1) are **untested**.

---

#### **Glyph g2**
- **Rule**: Clicking a `g2` cell flips itself (0 ↔ 1).  
  - **Neighbors**:  
    - If the neighbor is **0**, it flips to 1 (0 → 1).  
    - If the neighbor is **1**, it remains 1 (1 → 1).  
    - If the neighbor is **0** and the clicked cell is 1, it remains 0 (1 → 0).  
- **Supporting Evidence**:  
  - **Step 1**: Clicking `G` (g2, original 0) flips `G` to 1. Neighbor `D` (1) remains 1; neighbor `H` (0) flips to 1 (0 → 1).  
  - **Step 3**: Clicking `G` (g2, original 1) flips `G` to 0. Neighbors `D` (0) and `H` (0) remain 0.  
  - **Step 7**: Clicking `G` (g2, original 1) flips `G` to 0. Neighbors `D` (0) and `H` (0) remain 0.  
- **Uncertainty**: No observed cases where a `g2` cell’s neighbor is 1 and the clicked cell is 1. Rule for (1,1) is **untested**.

---

#### **Glyph g3**
- **Rule**: Clicking a `g3` cell flips itself (0 ↔ 1).  
  - **Neighbors**:  
    - If the neighbor is **0**, it remains 0 (1 → 0).  
    - If the neighbor is **1**, it remains 1 (1 → 1).  
- **Supporting Evidence**:  
  - **Step 2**: Clicking `D` (g3, original 1) flips `D` to 0. Neighbors `A` (1) and `G` (1) remain 1; neighbor `E` (0) remains 0.  
- **Uncertainty**: No observed cases where a `g3` cell’s neighbor is 0 and the clicked cell is 0. Rules for (0,0) and (0,1) are **untested**.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Determine the neighbors** (based on grid boundaries and stencil rules).  
4. **Apply the rule** for the glyph:  
   - **For g1**: Flip the clicked cell. Neighbors remain unchanged.  
   - **For g2**: Flip the clicked cell. Neighbors flip if original value is 0 (0 → 1), or remain if 1 (1 → 1).  
   - **For g3**: Flip the clicked cell. Neighbors remain unchanged.  
5. **Update all cells simultaneously** using the original board state.  

### **Unresolved Cases**
- **g1**: Rules for (0,1) and (1,1) are untested.  
- **g2**: Rule for (1,1) is untested.  
- **g3**: Rules for (0,0) and (0,1) are untested.  

This skill is grounded in the observed transitions but acknowledges uncertainties due to limited data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: Clicking a cell with glyph `g1` flips the clicked cell **regardless of its original state**.  
**Evidence**:  
- Step 2: Clicking `H` (g1, original state 0) → `H` flips to 1.  
- Step 4: Clicking `B` (g1, original state 1) → `B` flips to 0.  
**Applicability**: Always applies when `g1` is clicked.  
**Unresolved**: No evidence for `g1` behavior when clicked on a cell with original state 0 or 1 beyond the observed cases.  

---

#### **g2**  
**Rule**: Clicking a cell with glyph `g2` flips the clicked cell **regardless of its original state**.  
**Evidence**:  
- Step 5: Clicking `G` (g2, original state 1) → `G` flips to 0.  
- Step 6: Clicking `C` (g2, original state 0) → `C` flips to 1.  
**Applicability**: Always applies when `g2` is clicked.  
**Unresolved**: No evidence for `g2` behavior when clicked on a cell with original state 0 or 1 beyond the observed cases.  

---

#### **g3**  
**Rule**: Clicking a cell with glyph `g3` flips the **clicked cell** and the **right neighbor** **only if the clicked cell was 1 before the click**.  
**Evidence**:  
- Step 1: Clicking `E` (g3, original state 1) → `E` flips to 0, `F` flips to 1.  
- Step 7: Clicking `D` (g3, original state 1) → `D` flips to 0, `E` flips to 0.  
**Applicability**: Applies only when the clicked cell is `1` (original state).  
**Unresolved**: No evidence for `g3` behavior when the clicked cell is `0` (e.g., clicking `I` with original state 1 would flip only the clicked cell, as there is no right neighbor).  

---

### Application Procedure  
1. **For g1/g2**:  
   - Click any cell with `g1` or `g2`. The clicked cell flips (0→1 or 1→0) **regardless of its original state**.  
   - No changes to neighbors.  

2. **For g3**:  
   - Click a cell with `g3`.  
     - If the clicked cell was `1` (original state):  
       - Flip the clicked cell.  
       - Flip the **right neighbor** (if it exists).  
     - If the clicked cell was `0`:  
       - No changes to the clicked cell or neighbors.  

3. **Boundary Cases**:  
   - If the right neighbor of a `g3` cell is at the edge (e.g., clicking `I`), only the clicked cell flips.  

---

### Unresolved Cases  
- **g3** behavior when the clicked cell is `0` (e.g., clicking `I` with original state 1).  
- **g1/g2** behavior when clicked on a cell with original state 0 or 1 beyond the observed cases.  

This skill is derived from the recorded trajectory and applies to all boards and goals, as per the environment's rules.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a g1 button toggles its own state (0→1 or 1→0) and leaves all neighbors unchanged.
- **Supporting Evidence**:
  - **Step 1**: Clicking B (g1, state 1) toggles B to 0, with no changes to neighbors A (0→0), C (1→1), or E (0→0).
  - **Step 2**: Clicking H (g1, state 1) toggles H to 0, with no changes to neighbors G (0→0), E (0→0), or I (1→1).
  - **Step 3**: Clicking B (g1, state 0) toggles B to 1, with no changes to neighbors A (0→0), C (1→1), or E (0→0).
- **Neighbor Table**: For g1, all combinations (clicked, neighbor) result in the neighbor remaining unchanged. Thus, the neighbor_table is `[0, 1, 0, 1]` (00:0, 01:1, 10:0, 11:1).

#### **Glyph g3**
- **Rule**: Clicking a g3 button toggles its own state (0→1 or 1→0) and leaves all neighbors unchanged.
- **Supporting Evidence**:
  - **Step 4**: Clicking I (g3, state 1) toggles I to 0, with no changes to neighbors D (1→1) and H (0→0).
- **Neighbor Table**: Similar to g1, the neighbor_table for g3 is `[0, 1, 0, 1]` (00:0, 01:1, 10:0, 11:1).

#### **Glyph g2**
- **Rule**: **Not determined from the given trajectory**. No steps in the recorded attempt involve clicking a g2 button (A, C, or G). The initial state of g2 buttons (A:0, C:1, G:0) and their neighbors are not modified in any step, making it impossible to infer their rules based on the provided data.
- **Unresolved Cases**: The rules for g2 cannot be confirmed. Additional steps involving g2 buttons would be required to deduce their behavior.

---

### **Application Procedure**
1. **For g1 and g3**: 
   - Clicking a cell toggles its state (0→1 or 1→0).
   - Neighbors remain unchanged regardless of their original state.
2. **For g2**: 
   - No evidence is available to determine its rules. If a g2 button is clicked, its behavior cannot be inferred from the given trajectory. Further observations are required to establish its transition rules.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: Clicking a g1 cell flips its value (0 ↔ 1). No changes to neighbors.  
**Evidence**:  
- Clicking **H** (g1, value 0) in step 4 flipped it to 1, with no changes to neighbors (G, I, or E).  
- Clicking **H** (g1, value 0) in step 4 caused no changes to other cells.  

**Application**:  
- When a g1 cell is clicked, its value toggles. Neighbors remain unchanged.  

---

#### **g2**  
**Rule**: Clicking a g2 cell flips its value (0 ↔ 1). No changes to neighbors.  
**Evidence**:  
- Clicking **C** (g2, value 1) in step 2 flipped it to 0, with no changes to neighbors (B, F).  
- Clicking **A** (g2, value 0) in step 3 flipped it to 1, with no changes to neighbors (B, D).  

**Application**:  
- When a g2 cell is clicked, its value toggles. Neighbors remain unchanged.  

---

#### **g3**  
**Rule**: Clicking a g3 cell flips its value (0 ↔ 1). If the **right neighbor** is 1, it flips to 0.  
**Evidence**:  
- Clicking **E** (g3, value 0) in step 1 flipped it to 1 and caused **F** (right neighbor, 1) to flip to 0.  
- Clicking **D** (g3, value 1) in step 5 flipped it to 0 and caused **E** (right neighbor, 1) to flip to 0.  

**Application**:  
- When a g3 cell is clicked:  
  1. Toggle its own value (0 ↔ 1).  
  2. If the **right neighbor** is 1, set it to 0.  
  3. Other neighbors (up, down, left) remain unchanged.  

---

### **Unresolved Cases**  
- **g1/g2**: No evidence for behavior when neighbors are 1 or 0. Rules are inferred from observed flips.  
- **g3**: No data for cases where the right neighbor is 0. Rules apply only to observed scenarios.  

### **Supporting Observations**  
- **g1**: All clicks flipped the clicked cell, with no neighbor changes.  
- **g2**: All clicks flipped the clicked cell, with no neighbor changes.  
- **g3**: Flips the clicked cell and affects the right neighbor only when it is 1.  

This skill is grounded in the observed trajectory and applies to the given instance. Further data would be needed to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: When clicked, the cell's value flips (0 → 1, 1 → 0). Neighbors are unchanged.  
- **g2**: When clicked, the cell's value flips (0 → 1, 1 → 0). Neighbors are unchanged.  
- **g3**: When clicked, the cell's value flips (0 → 1, 1 → 0). Neighbors are unchanged.  

**Supporting Evidence:**  
- **g1**:  
  - Clicking B (g1, 0) → B flips to 1. Neighbors (A, C, D) remain 0.  
  - Clicking F (g1, 0) → F flips to 1. Neighbors (E, G) remain 1.  
  - Clicking H (g1, 1) → H flips to 0. Neighbors (G, I) remain 1.  
- **g2**:  
  - Clicking A (g2, 0) → A flips to 1. Neighbors (B, D) remain 1 and 0.  
- **g3**:  
  - Clicking D (g3, 0) → D flips to 1. Neighbors (C, E, G) remain 0, 1, 1.  

**Application Procedure:**  
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** of the clicked cell (before the click).  
3. **Flip the clicked cell** (0 → 1, 1 → 0).  
4. **Leave all neighbors unchanged** (regardless of their original values).  

**Unresolved Cases:**  
- The trajectory does not provide sufficient data to distinguish between different neighbor effects for the glyphs. The observed behavior suggests all glyphs share the same rule, but this could be an oversimplification. Further trajectories would be needed to confirm if glyphs have distinct rules.  

**Citation:**  
- Trajectory H17: All steps involve flipping the clicked cell and leaving neighbors unchanged, consistent with the inferred rules for all three glyphs.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Output

#### **Glyph g1**
- **Rule**: When clicked on a cell with value **0**, it flips to **1**, and the **left (A)** and **right (C)** neighbors are flipped based on their original values.
  - **Neighbor Table**:
    - (0, 0) → 1 (A flips from 0→1)
    - (0, 1) → 0 (C flips from 1→0)
  - **Example**: Clicking **B** (g1) when it's 0 flips it to 1, and **A** (0→1), **C** (1→0).
- **When clicked on a cell with value **1**, it flips to **0** with no neighbor changes.
  - **Example**: Clicking **F** (g1) when it's 1 flips to 0, and no neighbors change.

**Uncertainty**: No explicit example of g1 being clicked on a 0 cell with different neighbor states (e.g., neighbor is 1 but flips to 0). The rule assumes neighbor behavior based on observed patterns.

---

#### **Glyph g2**
- **Rule**: When clicked on a cell with value **0**, it flips to **1**, and the **right (H)** neighbor flips from 0→1.
  - **Neighbor Table**:
    - (0, 0) → 1 (H flips from 0→1)
  - **Example**: Clicking **G** (g2) when it's 0 flips it to 1, and **H** (0→1).
- **When clicked on a cell with value **1**, it flips to **0**, and the **right (H)** neighbor flips from 1→0.
  - **Neighbor Table**:
    - (1, 1) → 0 (H flips from 1→0)
  - **Example**: Clicking **G** (g2) when it's 1 flips it to 0, and **H** (1→0).

**Uncertainty**: No explicit example of g2 being clicked on a 0 cell with a neighbor value of 1. The rule assumes neighbor behavior based on observed patterns.

---

#### **Glyph g3**
- **Rule**: When clicked on a cell with value **1**, it flips to **0** with no neighbor changes.
  - **Example**: Clicking **E** (g3) when it's 1 flips to 0, and no neighbors change.
- **When clicked on a cell with value **0**, it flips to **1**, but no explicit example is provided in the trajectory. The rule is inferred from the behavior of g3 on 1-valued cells.

**Uncertainty**: No explicit example of g3 being clicked on a 0-valued cell. The rule is based on observed flips for 1-valued cells.

---

### **Application Procedure**
1. **For g1**:
   - If the cell is **0**, flip it to **1**, and flip the **left (A)** and **right (C)** neighbors based on their original values.
   - If the cell is **1**, flip it to **0** with no neighbor changes.
2. **For g2**:
   - If the cell is **0**, flip it to **1**, and flip the **right (H)** neighbor from **0→1**.
   - If the cell is **1**, flip it to **0**, and flip the **right (H)** neighbor from **1→0**.
3. **For g3**:
   - If the cell is **1**, flip it to **0** with no neighbor changes.
   - If the cell is **0**, flip it to **1** (rule inferred from pattern).

### **Unresolved Cases**
- **g1** and **g2** rules for 0-valued cells on neighbors with value **1** are not fully verified due to limited trajectory data.
- **g3** behavior on 0-valued cells is untested and inferred.

### **Supported Rules**
- **g1**: Flips cell and neighbors based on original values.
- **g2**: Flips cell and specific neighbor (H) based on original cell value.
- **g3**: Flips cell on 1-valued cells.
</trajectory_skill>

<trajectory_skill id="H19">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Supported Rules

### **g1**
- **When clicked cell is 0**:  
  - The clicked cell flips to 1.  
  - The **down neighbor** (if exists) flips from 0 to 1.  
- **When clicked cell is 1**:  
  - The clicked cell flips to 0.  
  - No neighbors are affected.  

**Evidence**:  
- Clicking **F (g1, 0)** in state `0 1 0 0 0 0 1 0 0` caused **F to flip to 1** and **I (down neighbor) to flip from 0 to 1**.  
- Clicking **B (g1, 1)** in state `0 1 0 0 0 1 1 0 0` caused **B to flip to 0** with no neighbor changes.

### **g2**
- **When clicked cell is 0 or 1**:  
  - The clicked cell flips to the opposite value (0→1, 1→0).  
  - No neighbors are affected.  

**Evidence**:  
- Clicking **G (g2, 0)** in state `0 1 0 0 0 0 0 0 0` caused **G to flip to 1** with no neighbor changes.  
- Clicking **C (g2, 0)** in state `0 0 0 0 1 1 1 0 0` caused **C to flip to 1** with no neighbor changes.

### **g3**
- **When clicked cell is 1**:  
  - The clicked cell flips to 0.  
  - No neighbors are affected.  
- **When clicked cell is 0**:  
  - The clicked cell flips to 1.  
  - The **right neighbor** (if exists) flips from 0 to 1.  

**Evidence**:  
- Clicking **I (g3, 1)** in state `0 1 0 0 0 1 1 0 1` caused **I to flip to 0** with no neighbor changes.  
- **Unconfirmed**: No observed case where g3 is clicked as 0 and affects a neighbor. Assumed based on symmetry with g1.

---

## Application Procedure

1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - **g1**:  
     - If 0 → flip cell and flip down neighbor.  
     - If 1 → flip cell only.  
   - **g2**:  
     - Flip cell regardless of value.  
   - **g3**:  
     - If 1 → flip cell only.  
     - If 0 → flip cell and flip right neighbor.  
4. **Update all cells simultaneously** using the original state before the click.  
5. **Clip at boundaries** and ignore non-adjacent cells.  

---

## Unresolved Cases
- **g3**: No observed case where g3 is clicked as 0 and affects a neighbor. The rule for g3 when clicked is 0 is inferred based on symmetry with g1 but is not confirmed by the provided trajectory.  
- **Boundary Effects**: Rules for g1 and g3 at edges (e.g., no right neighbor for g3) are not explicitly tested in the trajectory.  
```
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

#### **Glyph g1**
**Rules:**
- When clicked on a **1**, the cell **flips to 0**, and **no neighbors are changed**.
- When clicked on a **0**, the cell **flips to 1**, and **no neighbors are changed** (inferred based on the behavior of g1 in the trajectory).

**Supporting Evidence:**
- **Step 1:** Clicking H (g1, 1) flips H to 0, with no changes to neighbors G (0→0), E (0→0), or I (0→0).
- **No explicit examples for g1 on 0**, but the rule is inferred to be consistent with the observed behavior.

#### **Glyph g2**
**Rules:**
- When clicked on a **0**, the cell **flips to 1**, and **no neighbors are changed**.
- When clicked on a **1**, the cell **flips to 0**, and **no neighbors are changed** (observed in steps 2 and 4).

**Supporting Evidence:**
- **Step 2:** Clicking G (g2, 0) flips G to 1, with neighbors D (0→0) and H (0→0) unchanged.
- **Step 4:** Clicking G (g2, 1) flips G to 0, with neighbors D (0→0) and H (0→0) unchanged.
- **Step 3:** Clicking C (g2, 1) flips C to 0, with neighbors B (0→0) and D (0→0) unchanged.

#### **Glyph g3**
**Rules:**
- **No observed examples** in the trajectory. The rules for g3 cannot be determined from the provided data.
- **Inferred behavior:** Likely follows a similar pattern (cell flip, no neighbor changes) but **uncertain** due to lack of evidence.

---

### Application Procedure
1. **For g1, g2, and g3:**
   - Click the cell. If it is **0**, flip it to **1**; if it is **1**, flip it to **0**.
   - **No neighbors are affected** (unless explicitly stated in the trajectory, which is not the case here).
2. **For g3:**
   - **No rules can be confirmed** from the given trajectory. The behavior may differ, but the skill assumes no neighbor changes based on the pattern observed in g1 and g2.

---

### Unresolved Cases
- **Glyph g3:** No examples in the trajectory to infer rules. The behavior may differ, but the skill assumes no neighbor changes based on the pattern observed in g1 and g2. Further data is required for a definitive rule.
</trajectory_skill>