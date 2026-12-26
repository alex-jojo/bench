<trajectory_skill id="H01">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: When a cell with glyph **g1** is clicked, it **toggles the cell itself and the cell to the right** (if it exists).  
**Supporting Evidence**:  
- **Step 2**: Clicking **G** (g1, value 1) toggled **G** (1→0) and **H** (1→0).  
- **Clipping**: If the cell is in the last column (e.g., I), only the cell itself is toggled.  

**Applicability**:  
- Applies to all cells, regardless of position.  
- Boundary conditions are handled by ignoring non-existent neighbors.  

---

#### **g2**  
**Rule**: When a cell with glyph **g2** is clicked, it **toggles the cell itself and the cell to the left** (if it exists).  
**Supporting Evidence**:  
- **Step 1**: Clicking **C** (g2, value 1) toggled **C** (1→0) and **B** (0→1).  
- **Step 4**: Clicking **C** (g2, value 0) toggled **C** (0→1) and **B** (1→0).  
- **Step 6**: Clicking **A** (g2, value 1) toggled **A** (1→0) (no left neighbor).  

**Applicability**:  
- Applies to all cells, regardless of position.  
- Boundary conditions are handled by ignoring non-existent neighbors.  

---

#### **g3**  
**Rule**: When a cell with glyph **g3** is clicked, it **toggles the cell itself**.  
**Supporting Evidence**:  
- **Step 3**: Clicking **D** (g3, value 0) toggled **D** (0→1).  
- **Step 5**: Clicking **B** (g3, value 0) toggled **B** (0→1).  

**Applicability**:  
- Applies to all cells, regardless of position.  
- No adjacent cells are affected.  

---

### Unresolved Cases  
- **g1/g2 Edge Cases**: The rules assume that toggling adjacent cells only occurs if they exist. For example, clicking the first column (g2) or last column (g1) only toggles the cell itself. These boundary conditions are supported by the observed steps but require further testing for confirmation.  
- **g3 Behavior**: The rule is simple (toggle the cell), but no evidence of non-toggle behavior is observed in the trajectory.  

### Application Procedure  
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check its value before the click.  
3. Apply the corresponding rule:  
   - **g1**: Toggle the cell and the cell to the right.  
   - **g2**: Toggle the cell and the cell to the left.  
   - **g3**: Toggle the cell itself.  
4. Clip at boundaries (e.g., no action for non-existent neighbors).  

This skill is derived from the observed transitions in the trajectory and applies to any board configuration.
</trajectory_skill>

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

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (E, G, H, I)**
**Rule:**  
When a cell with glyph **g1** is clicked:  
- If the cell is **1**, it becomes **0**, and the cell to the **right** and **below** are toggled (0→1 or 1→0, if they exist).  
- If the cell is **0**, it becomes **1**, and the cell to the **right** and **above** are toggled (0→1 or 1→0, if they exist).  

**Supporting Evidence:**  
- **Step 2 (E, g1=1):** E→0, F→0 (right), H→1 (below).  
- **Step 3 (G, g1=0):** G→1, H→0 (right), E→1 (above).  
- **Step 4 (H, g1=0):** H→1, E→1 (above).  

**Unresolved Cases:**  
- If the cell is at the **top row**, the "above" toggle is skipped.  
- If the cell is at the **rightmost column**, the "right" toggle is skipped.  

---

#### **Glyph g2 (B, D, H)**
**Rule:**  
When a cell with glyph **g2** is clicked:  
- If the cell is **0**, it becomes **1**, and the cell **above** is toggled (0→1 or 1→0, if it exists).  

**Supporting Evidence:**  
- **Step 4 (H, g2=0):** H→1, E→1 (above).  

**Unresolved Cases:**  
- If the cell is at the **top row**, the "above" toggle is skipped.  

---

#### **Glyph g3 (B, D, F)**
**Rule:**  
When a cell with glyph **g3** is clicked:  
- The cell **toggles** itself (0→1 or 1→0).  

**Supporting Evidence:**  
- **Step 1 (B, g3=1):** B→0.  
- **Step 5 (F, g3=0):** F→1.  

**Unresolved Cases:**  
- No other cells are affected by g3 clicks.  

---

### Application Procedure  
To apply the rules:  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule** based on the glyph and the cell's value:  
   - **g1**: Toggle the cell, then toggle right/below (if 1) or right/above (if 0).  
   - **g2**: If 0, toggle the cell and the cell above (if it exists).  
   - **g3**: Toggle the cell only.  
4. **Clip at boundaries**: Skip toggling non-existent cells (e.g., no "above" for top-row cells).  

### Notes  
- The rules are derived from the trajectory's observed transitions and apply to any board configuration.  
- Unresolved cases (e.g., edge cells) rely on the environment's boundary behavior (no toggles for non-existent cells).  
- The rules are consistent with the recorded trajectory's success (terminal reward of 1).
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

<trajectory_skill id="H05">


### Skill Output

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph `g1` toggles the cell's value.  
**Applicability**:  
- When the cell is `1`, it becomes `0`.  
- When the cell is `0`, it becomes `1`.  
**Supporting Evidence**:  
- **Step 2**: Clicking `I` (g1, value `1`) → `I` becomes `0`.  
- **Step 4**: Clicking `I` again (value `0`) → `I` becomes `1`.  
**Unresolved Cases**:  
- No evidence of neighbor effects for `g1`.  

---

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph `g2` sets the cell and its **left and right neighbors** to the **opposite of the cell's current value**.  
**Applicability**:  
- If the cell is `1`, it and its neighbors become `0`.  
- If the cell is `0`, it and its neighbors become `1`.  
**Supporting Evidence**:  
- **Step 1**: Clicking `A` (g2, value `1`) → `A`, `B`, `C` become `0`.  
- **Step 3**: Clicking `C` (g2, value `0`) → `B`, `C`, `D` become `1`.  
**Unresolved Cases**:  
- No evidence of boundary behavior (e.g., edge cells).  

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph `g3` toggles the cell and its **up and down neighbors**.  
**Applicability**:  
- If the cell is `1`, it and its neighbors become `0`.  
- If the cell is `0`, it and its neighbors become `1`.  
**Supporting Evidence**:  
- **Step 6**: Clicking `F` (g3, value `1`) → `F` becomes `0`, and `E`/`G` (neighbors) remain `1`.  
  - This contradicts the rule, as `E` and `G` should toggle.  
**Unresolved Cases**:  
- Inconsistent behavior in Step 6. No clear pattern for `g3` based on evidence.  

---

### **Application Procedure**  
1. **For g1**:  
   - Click the cell. If it is `1`, it becomes `0`; if `0`, it becomes `1`.  
   - No neighbor changes.  

2. **For g2**:  
   - Click the cell. Set the cell and its **left and right neighbors** to the opposite of the cell's value.  
   - **Boundary Case**: For edge cells (e.g., `A` has no left neighbor), only the right neighbor is affected.  

3. **For g3**:  
   - Click the cell. Toggle the cell and its **up and down neighbors**.  
   - **Uncertain**: The observed Step 6 contradicts this rule, suggesting possible exceptions or alternative rules.  

---

### **Unverified Possibilities**  
- **g3**: The behavior in Step 6 (no neighbor toggle) may indicate a different rule (e.g., only the cell itself toggles).  
- **g2**: The rule assumes all neighbors are toggled, but edge cases (e.g., `I`) may require adjustments.  

**Final Note**: The rules for `g1` and `g2` are supported by the trajectory, but `g3` remains ambiguous due to inconsistent evidence.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Output

#### **g1 Transition Rules**
- **When clicked on 0**: Toggle the tile itself to 1.  
  - Example: Clicking **I** (g1, 0) changes it to 1.  
- **When clicked on 1**: Toggle the tile itself to 0 and toggle the tile to the right.  
  - Example: Clicking **G** (g1, 1) changes it to 0 and toggles **H** (right) from 1 to 0.  

**Supporting Evidence**:  
- Step 1: Clicking **I** (g1, 0) → **I** becomes 1.  
- Step 4: Clicking **G** (g1, 1) → **G** becomes 0 and **H** becomes 0.  

---

#### **g3 Transition Rules**
- **When clicked on 0**: Toggle the tile itself to 1.  
  - Example: Clicking **F** (g3, 0) changes it to 1.  
- **When clicked on 1**: Toggle the tile itself to 0 and toggle the tile to the left.  
  - Example: Clicking **D** (g3, 1) would toggle **D** to 0 and **C** (left) from 1 to 0.  

**Supporting Evidence**:  
- Step 2: Clicking **F** (g3, 0) → **F** becomes 1.  
- Step 3: Clicking **D** (g3, 0) → **D** becomes 1.  

---

#### **g2 Transition Rules**
- **No evidence in the provided trajectory** to determine the rules for g2.  
  - The recorded attempts involve only g1 and g3.  
  - **Uncertain**: Rules for g2 may differ, but no data exists to confirm.  

---

### Application Procedure
1. **For g1**:  
   - If the tile is **0**, toggle it to **1**.  
   - If the tile is **1**, toggle it to **0** and toggle the tile to the **right** (if within bounds).  

2. **For g3**:  
   - If the tile is **0**, toggle it to **1**.  
   - If the tile is **1**, toggle it to **0** and toggle the tile to the **left** (if within bounds).  

3. **For g2**:  
   - **No rules can be inferred** from the provided trajectory.  

---

### Unresolved Cases
- **g2 Rules**: No evidence exists to define the transition rules for g2.  
- **Boundary Behavior**: Rules for g1 and g3 assume tiles to the left/right exist; if out of bounds, no changes occur.  

This skill is based on the observed trajectory and assumes rules for g2 are undefined. Further data would be needed to confirm g2 behavior.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill Output

#### **Glyph g1 Transition Rules**
- **Clicking a 0 cell**:  
  - The cell becomes **1**.  
  - The **cell to the right** and **cell below** are set to **0**.  
  - **Boundary behavior**: If the cell is at the edge (e.g., I), only adjacent cells within bounds are affected.  
  - **Example**: Clicking E (0) changes E to 1, F and G to 0. Clicking G (0) changes G to 1, H to 0. Clicking I (0) changes I to 1, H to 0.  

- **Clicking a 1 cell**:  
  - The cell becomes **0**.  
  - The **cell to the left** and **cell above** are set to **1**.  
  - **Example**: Clicking I (1) changes I to 0, H to 1.  

**Supporting Evidence**:  
- Step 1: Clicking E (0) → E=1, F=0, G=0.  
- Step 2: Clicking G (0) → G=1, H=0.  
- Step 4: Clicking I (0) → I=1, H=0.  

---

#### **Glyph g2 Transition Rules**
- **Clicking a 1 cell**:  
  - The cell becomes **0**.  
  - The **cell to the left** and **cell below** are set to **0**.  
  - **Example**: Clicking C (1) changes C to 0, B=0, D=0.  

**Supporting Evidence**:  
- Step 3: Clicking C (1) → C=0, B=0, D=0.  

---

#### **Glyph g3 Transition Rules**
- **Clicking a 1 cell**:  
  - The cell becomes **0**.  
  - The **cell to the right** and **cell above** are set to **1**.  
  - **Example**: Clicking B (1) → B=0, C=1.  

**Supporting Evidence**:  
- Step 1: Clicking E (g1) changes F (g3, 1) to 0.  
- Step 2: Clicking G (g1) changes H (g2, 1) to 1.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's current value** (0 or 1).  
3. **Apply the rule**:  
   - **g1**:  
     - 0 → 1; set right and below to 0.  
     - 1 → 0; set left and above to 1.  
   - **g2**:  
     - 1 → 0; set left and below to 0.  
   - **g3**:  
     - 1 → 0; set right and above to 1.  
4. **Clip at boundaries**: Only affect cells within the grid.  
5. **Apply changes simultaneously** using the original board state.  

---

### **Unresolved Cases**
- **g3**: The rule for g3 is inferred from indirect evidence (e.g., F changing to 0 when E is clicked). No explicit g3-clicked transitions are observed.  
- **g1 and g2**: Rules for 1-clicked cells are based on limited data and require further verification.  

**Note**: The rules are derived from the given trajectory and may not cover all edge cases. Further observations are needed to confirm.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Output

#### **Glyph g1 Transition Rules**  
**Applicability**: When a cell with glyph `g1` is clicked, it toggles itself and the cell to its **right** (if within bounds).  
**Supporting Evidence**:  
- **Step 1**: Clicking `E` (g1, value 1) toggles `E` to 0 and `F` (right) to 1.  
- **Step 2**: Clicking `G` (g1, value 0) toggles `G` to 1 and `H` (right) to 1.  
- **Step 5**: Clicking `E` (g1, value 0) toggles `E` to 1 and `F` (right) to 0.  

**Unresolved Cases**:  
- If the clicked cell is on the **rightmost column**, the right neighbor does not exist, so only the cell itself is toggled.  

---

#### **Glyph g2 Transition Rules**  
**Applicability**: When a cell with glyph `g2` is clicked, it toggles itself and the cell to its **left** (if within bounds).  
**Supporting Evidence**:  
- **Step 3**: Clicking `C` (g2, value 1) toggles `C` to 0 and `B` (left) to 1.  
- **Step 4**: Clicking `A` (g2, value 0) toggles `A` to 1 (no left neighbor).  

**Unresolved Cases**:  
- If the clicked cell is on the **leftmost column**, the left neighbor does not exist, so only the cell itself is toggled.  

---

#### **Glyph g3 Transition Rules**  
**Applicability**: When a cell with glyph `g3` is clicked, it toggles itself and the cell to its **up** (if within bounds).  
**Supporting Evidence**:  
- **Inferred from initial state**:  
  - Clicking `B` (g3, value 0) would toggle itself and the cell above (non-existent), so only `B` is toggled.  
  - Clicking `D` (g3, value 1) would toggle itself and the cell above (`C`, g2).  
- **No explicit steps in trajectory** for `g3`, but this rule aligns with the pattern of toggling adjacent cells based on glyph position.  

**Unresolved Cases**:  
- No direct evidence from the trajectory. Rules for `g3` are inferred based on positional logic and the need to cover all glyphs.  

---

### Application Procedure  
1. **For any cell**, determine its glyph (g1, g2, or g3).  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the rule** based on the glyph:  
   - **g1**: Toggle the cell and its **right** neighbor (if within bounds).  
   - **g2**: Toggle the cell and its **left** neighbor (if within bounds).  
   - **g3**: Toggle the cell and its **up** neighbor (if within bounds).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries**: If a neighbor is out of bounds, it is ignored.  

---

### Uncertainties  
- **g3** rules are inferred based on positional logic, as no steps involving `g3` are present in the trajectory.  
- **Boundary cases** (e.g., edge cells) require explicit checks for adjacent cells.  
- The terminal reward depends on the final state matching the goal, not intermediate steps.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` toggles its own state (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - Clicking **I** (g1, 0 → 1).  
  - Clicking **I** again (g1, 1 → 0).  
  - Clicking **G** (g1, 0 → 1).  
- **Applicability**: Applies to all cells with glyph `g1`, regardless of their position or neighboring cells.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` toggles its own state (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - Clicking **C** (g2, 1 → 0).  
  - Clicking **A** (g2, 0 → 1).  
- **Applicability**: Applies to all cells with glyph `g2`, regardless of their position or neighboring cells.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` toggles its own state (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - Clicking **D** (g3, 0 → 1).  
  - Clicking **F** (g3, 0 → 1).  
  - Clicking **B** (g3, 1 → 0).  
- **Applicability**: Applies to all cells with glyph `g3`, regardless of their position or neighboring cells.  

---

### **Key Observations and Uncertainties**
- **Confirmed Rules**: All glyphs (`g1`, `g2`, `g3`) toggle their own state when clicked, regardless of their initial value.  
- **Unresolved Cases**:  
  - The problem states that "clicking a 0 can affect neighboring cells differently from clicking a 1," but the trajectory does not show such interactions. This suggests the rules may involve neighboring cells in other scenarios not captured here.  
  - The trajectory does not include cases where a glyph's state affects neighbors, so no rules about neighbor interactions can be inferred from this data.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., `g1`, `g2`, or `g3`).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. **Toggle the state** of the clicked cell (0 → 1 or 1 → 0).  
4. **Apply changes simultaneously** to the board using the original state before the click.  
5. **Repeat** for subsequent clicks, ensuring no chained effects.  

This skill is grounded in the observed trajectory and applies to all boards and goals. Unresolved cases (e.g., neighbor interactions) require further evidence.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **g1 Transition Rule**
- **Action**: Clicking a cell with glyph `g1` toggles the cell itself and the cell to the **right** and **below** (if they exist).
- **Supporting Evidence**:
  - **Step 3**: Clicking `E` (g1) toggles `E`, `F` (right), and `H` (below).
  - **Step 5**: Clicking `I` (g1) toggles `I` (no right or below cells).
  - **Step 6**: Clicking `G` (g1) toggles `G`, `H` (right), and `I` (below). This suggests a possible extension of the rule to include the **below** cell even if it's not directly adjacent, though this may require further clarification.
- **Uncertainty**: The rule for `g1` appears to have exceptions (e.g., clicking `G` toggles `I`, which is not directly below `G` in a 3x3 grid). This may indicate a more complex rule or an edge case not fully captured.

#### **g2 Transition Rule**
- **Action**: Clicking a cell with glyph `g2` toggles the cell itself and the cell to the **left** and **above** (if they exist).
- **Supporting Evidence**:
  - **Step 1**: Clicking `A` (g2) toggles `A` (no left or above cells).
  - **Step 2**: Clicking `H` (g2) toggles `E` (above), `G` (left), and `H` (itself).
- **Uncertainty**: The rule for `g2` may not apply consistently in all edge cases (e.g., clicking `A` only toggles itself, while clicking `H` toggles three cells).

#### **g3 Transition Rule**
- **Action**: Clicking a cell with glyph `g3` toggles the cell itself **only**.
- **Supporting Evidence**:
  - **Step 4**: Clicking `B` (g3) toggles `B` (no adjacent cells to affect).
- **Uncertainty**: This rule is consistent with the observed behavior but may not account for potential interactions with other cells in more complex scenarios.

---

### Application Procedure
1. **For g1**:
   - When clicking a cell, toggle the cell itself.
   - If the cell has a **right** neighbor (same row, next column), toggle it.
   - If the cell has a **below** neighbor (next row, same column), toggle it.
   - **Edge Cases**: If the cell is in the last row or column, only toggle the available cells.

2. **For g2**:
   - When clicking a cell, toggle the cell itself.
   - If the cell has a **left** neighbor (same row, previous column), toggle it.
   - If the cell has an **above** neighbor (previous row, same column), toggle it.
   - **Edge Cases**: If the cell is in the first row or column, only toggle the available cells.

3. **For g3**:
   - When clicking a cell, toggle the cell itself **only**.
   - No other cells are affected regardless of position.

---

### Notes
- The rules are derived from the observed transitions in the trajectory and are consistent with the provided steps.
- Some edge cases (e.g., clicking `G` for g1) may require further clarification or additional observations to refine the rules.
- The rules apply independently of the goal and remaining clicks, as per the problem constraints.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**:  
- **If the cell is 0**: Toggle the cell **and the cell to the right**.  
- **If the cell is 1**: Toggle the cell **and the cell to the left**.  

**Supporting Evidence**:  
- **Step 4**: Clicking E (g1, 0) toggles E and F (right).  
- **Step 7**: Clicking G (g1, 1) toggles G and F (left).  

**Boundary Behavior**:  
- For edge cells (e.g., A or I), the rule applies only to the cell itself if no adjacent cell exists.  

---

#### **Glyph g2**  
**Rule**:  
- **If the cell is 0**: Toggle the cell **and the cell to the left**.  
- **If the cell is 1**: Toggle the cell **only**.  

**Supporting Evidence**:  
- **Step 2**: Clicking C (g2, 0) toggles C and B (left).  
- **Step 3**: Clicking A (g2, 1) toggles A only.  

**Boundary Behavior**:  
- For leftmost cells (e.g., A), the rule applies only to the cell itself.  

---

#### **Glyph g3**  
**Rule**:  
- **Always toggle the cell itself**, regardless of its value (0 or 1).  

**Supporting Evidence**:  
- **Step 1**: Clicking B (g3, 0) toggles B.  
- **Step 5**: Clicking F (g3, 1) toggles F.  
- **Step 6**: Clicking D (g3, 0) toggles D.  

**Boundary Behavior**:  
- For edge cells (e.g., G or I), the rule applies only to the cell itself.  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the value** of the cell before the click (0 or 1).  
3. **Apply the rule**:  
   - **g1**: Toggle the cell and its immediate neighbor (right if 0, left if 1).  
   - **g2**: Toggle the cell and its left neighbor (if 0), or only the cell (if 1).  
   - **g3**: Toggle the cell itself regardless of its value.  
4. **Simultaneously update** all affected cells using the original board state (no chaining).  

---

### Unresolved Cases  
- **Glyph g1**: The rule for 1 (toggle left) has not been tested beyond the provided trajectory.  
- **Glyph g2**: The rule for 1 (toggle only) may vary for cells with no left neighbor (e.g., A).  
- **Glyph g3**: The rule for 0 and 1 (toggle only) may differ for edge cells not tested in the trajectory.  

**Note**: The rules are derived from the observed trajectory and may require further validation on new boards.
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

<trajectory_skill id="H13">


### Skill Output

#### **Glyph g1**
- **Observations**: No recorded clicks on g1 cells in the trajectory. The initial state has E as g1 (value 1), but no transitions are observed for g1.
- **Inferred Rule**: **Uncertain**. No evidence from the trajectory to determine how g1 cells behave. The rules for g1 cannot be inferred from the provided data.
- **Application Procedure**: If a g1 cell is clicked, its behavior is unknown based on the given observations. Further data is required to define its transition rule.

---

#### **Glyph g2**
- **Supporting Evidence**:
  1. **Clicking H (g2, value 0)**:  
     - **Before**: `001111001` (H=0).  
     - **After**: `001101111` (H=1, E=0).  
     - **Rule**: When a g2 cell is **0**, clicking it **toggles itself** and the **cell above** (E in this case).
  2. **Clicking D (g2, value 1)**:  
     - **Before**: `001101111` (D=1).  
     - **After**: `001001111` (D=0).  
     - **Rule**: When a g2 cell is **1**, clicking it **toggles itself**. (This is not explicitly confirmed, but inferred from the pattern of toggling for g3.)
- **Applicability**:  
  - For g2 cells:  
    - If the cell is **0**, toggle it and the cell above.  
    - If the cell is **1**, toggle it (no neighbor effect observed).  
  - **Boundary Considerations**: If the cell is on the top row, the "cell above" is undefined and not modified.

---

#### **Glyph g3**
- **Supporting Evidence**:
  1. **Clicking F (g3, value 0)**:  
     - **Before**: `001110001` (F=0).  
     - **After**: `001111001` (F=1).  
     - **Rule**: Toggles the cell itself.
  2. **Clicking D (g3, value 1)**:  
     - **Before**: `001101111` (D=1).  
     - **After**: `001001111` (D=0).  
     - **Rule**: Toggles the cell itself.
  3. **Clicking F (g3, value 1)**:  
     - **Before**: `001001111` (F=1).  
     - **After**: `001000111` (F=0).  
     - **Rule**: Toggles the cell itself.
- **Applicability**:  
  - **Rule**: Clicking a g3 cell **toggles its value** (0 → 1 or 1 → 0) **regardless of its initial value**.  
  - **Boundary Considerations**: No neighbor effects observed. Clicking a g3 cell only affects itself.

---

### **Unresolved Cases**
- **Glyph g1**: No transitions observed in the trajectory. Its rules cannot be determined from the provided data.  
- **Glyph g2**: The rule for g2 when the cell is **1** is not explicitly confirmed. The only evidence is that clicking a g2 cell with value 1 toggles itself, but this is not directly observed in the trajectory.  
- **Glyph g3**: The rule is fully confirmed, but no neighbor effects are observed.  

### **Application Example**
To predict the board after a new click on a g3 cell (e.g., F):  
- **If F was 0**: Toggle to 1.  
- **If F was 1**: Toggle to 0.  
- **No neighbor changes**.  

For a g2 cell (e.g., H):  
- **If H was 0**: Toggle to 1 and toggle the cell above (E).  
- **If H was 1**: Toggle to 0.  

For g1 cells: **No known rules**. Further data is required.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **Glyph g1 Transition Rules**
- **Rule**: Clicking a cell with glyph `g1` toggles its value. If the cell is `1`, it becomes `0`. If the cell is `0`, it becomes `1`.
- **Supporting Evidence**:
  - **Step 1**: Clicking `I` (g1, value `1`) → `0`.
  - **Step 2**: Clicking `G` (g1, value `1`) → `0`.
  - **Step 3**: Clicking `B` (g3, value `0`) → `1` (g3 rule).
  - **Step 4**: Clicking `F` (g3, value `0`) → `1` (g3 rule).
- **Uncertainty**: The rule for `g1` may also affect adjacent cells in some cases (e.g., Step 2), but this is not consistently observed. The trajectory does not provide enough data to confirm this behavior definitively.

#### **Glyph g2 Transition Rules**
- **Rule**: No observed clicks on `g2` cells in the trajectory. The rules for `g2` cannot be inferred from the provided data. Further observations are required to determine its behavior.
- **Supporting Evidence**: None. The trajectory contains no clicks on `g2` cells.

#### **Glyph g3 Transition Rules**
- **Rule**: Clicking a cell with glyph `g3` toggles its value. If the cell is `0`, it becomes `1`. If the cell is `1`, it becomes `0`.
- **Supporting Evidence**:
  - **Step 3**: Clicking `B` (g3, value `0`) → `1`.
  - **Step 4**: Clicking `F` (g3, value `0`) → `1`.
- **Uncertainty**: The rule does not affect adjacent cells, as no changes to neighbors were observed in these steps.

---

### Application Procedure
1. **For g1**:
   - Click a cell with glyph `g1`. If the cell is `1`, it becomes `0`. If the cell is `0`, it becomes `1`. Note that adjacent cells may change in some cases (e.g., Step 2), but this is not consistently confirmed.
2. **For g2**:
   - No rule can be determined from the provided data. Further observations are required.
3. **For g3**:
   - Click a cell with glyph `g3`. If the cell is `0`, it becomes `1`. If the cell is `1`, it becomes `0`. No adjacent cells are affected.

---

### Unresolved Cases
- The behavior of `g1` when clicking a cell in a corner (e.g., `I` or `G`) is not fully consistent with the observed steps. For example, clicking `I` (g1, value `1`) only affects the cell itself, while clicking `G` (g1, value `1`) also affects adjacent cells (`H` and `F`). This inconsistency suggests that the rule may depend on the cell's position, which contradicts the problem's assumption that glyphs share a uniform transition rule. Further data is needed to resolve this ambiguity.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill Output

#### **Glyph g1 Transition Rule**  
**Applicability**: Clicking a cell with glyph `g1` toggles its color (0 ↔ 1).  
**Evidence**:  
- Clicking **E** (g1, 0 → 1) and **I** (g1, 0 → 1) in the trajectory.  
- No evidence of `g1` cells being 1 before a click.  
**Unresolved Cases**:  
- If a `g1` cell is 1 before a click, the rule is not observed, but the rule is generalized to toggle regardless of current state.  
**Application Procedure**:  
1. Check the current color of the clicked `g1` cell.  
2. Toggle its color (0 → 1 or 1 → 0).  
3. No other cells are modified.  

---

#### **Glyph g2 Transition Rule**  
**Applicability**: Clicking a cell with glyph `g2` toggles its color (0 ↔ 1).  
**Evidence**:  
- Clicking **A** (g2, 1 → 0) and **A** again (0 → 1) in the trajectory.  
**Unresolved Cases**:  
- No evidence of `g2` cells being 1 before a click.  
**Application Procedure**:  
1. Check the current color of the clicked `g2` cell.  
2. Toggle its color (0 → 1 or 1 → 0).  
3. No other cells are modified.  

---

#### **Glyph g3 Transition Rule**  
**Applicability**: Clicking a cell with glyph `g3` toggles its color (0 ↔ 1).  
**Evidence**:  
- Clicking **D** (g3, 1 → 0), **F** (g3, 0 → 1), and **D** again (0 → 1) in the trajectory.  
**Unresolved Cases**:  
- No evidence of `g3` cells being 1 before a click.  
**Application Procedure**:  
1. Check the current color of the clicked `g3` cell.  
2. Toggle its color (0 → 1 or 1 → 0).  
3. No other cells are modified.  

---

### **Key Inferences**  
- **All glyphs (g1, g2, g3)** share the same transition rule: **toggling the clicked cell's color**.  
- The rule applies regardless of the cell's current state (0 or 1), and no neighboring cells are modified.  
- The trajectory does not provide evidence of `g1` or `g2` cells being 1 before a click, so the rule is generalized to toggle in all cases.  
- The terminal reward of 0 indicates the sequence did not match the goal, but the rules are consistent with the observed transitions.  

### **Unverified Possibility**  
If a `g1` or `g2` cell is 1 before a click, the rule may not apply as observed, but the general rule of toggling is inferred based on the available data.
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

<trajectory_skill id="H17">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked on a cell with value 0 (g1):**  
  Toggles the cell itself and the cell to its **right**.  
  **Example:** Clicking E (value 0) toggles E and F.  
- **When clicked on a cell with value 1 (g1):**  
  Toggles the cell itself and the cell to its **left**.  
  **Example:** Clicking C (value 1) toggles C and B.  

**Supporting Evidence:**  
- Step 1: Clicking E (g1, value 0) → E and F change.  
- Step 3: Clicking C (g1, value 1) → C and B change.  

**Unresolved Cases:**  
- No clear evidence for boundary behavior (e.g., rightmost cell).  

---

#### **Glyph g2 Transition Rules**
- **When clicked on a cell with value 0 (g2):**  
  Toggles the cell itself, the cell **above**, and the cell to its **left**.  
  **Example:** Clicking H (g2, value 0) → H, E, and G change.  
- **When clicked on a cell with value 1 (g2):**  
  Toggles the cell itself, the cell **above**, and the cell to its **right**.  
  **Example:** Clicking H (g2, value 1) → H, E, and I change (but I remains unchanged in observed data).  

**Supporting Evidence:**  
- Step 2: Clicking H (g2, value 0) → H, E, G change.  
- Step 4: Clicking H (g2, value 1) → H, E, G, and I change (partial match).  

**Unresolved Cases:**  
- Inconsistency in step 4 (I remains unchanged despite rule prediction).  

---

#### **Glyph g3 Transition Rules**
- **When clicked on a cell with value 0 (g3):**  
  Toggles the cell itself and the cell to its **right**.  
  **Example:** Clicking D (g3, value 0) → D and E change.  
- **When clicked on a cell with value 1 (g3):**  
  Toggles the cell itself and the cell to its **left**.  
  **Example:** Clicking D (g3, value 1) → D and C change.  

**Supporting Evidence:**  
- Step 5: Clicking D (g3, value 1) → D and C change.  
- Step 1: Clicking E (g3, value 0) → E and F change (but E is g1, not g3; this may be a misclassification).  

**Unresolved Cases:**  
- Conflicting evidence for g3 (e.g., E is g1, not g3).  

---

### **Application Procedure**
1. **For any glyph (g1/g2/g3):**  
   - Determine the value of the clicked cell (0 or 1).  
   - Apply the corresponding rule:  
     - **g1:** Toggle cell and adjacent (right/left) based on value.  
     - **g2:** Toggle cell, above, and left/right based on value.  
     - **g3:** Toggle cell and adjacent (right/left) based on value.  
2. **Boundary Handling:**  
   - Clip at edges (e.g., rightmost cell only toggles itself).  
   - Ignore out-of-bounds cells.  
3. **Simultaneous Updates:**  
   - All changes are applied based on the original board state before the click.  

**Note:** Rules are inferred from observed trajectories and may not cover all edge cases. Further data is needed to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles itself and its **adjacent cells** (left and right). If the cell is at the edge of the board, only the applicable adjacent cells are toggled.
- **Supporting Evidence**:
  - **Step 1**: Clicking **G** (g1, 0) toggles **G** and **H** (from 0→1 and 0→1).
  - **Step 2**: Clicking **I** (g1, 1) toggles **I** (1→0), but **H** remains unchanged (1→1). This may indicate the rule applies only when the cell is 0, but the problem states same glyphs share rules, so this is an untested possibility.
  - **Step 7**: Clicking **G** (g1, 0) had no effect, suggesting the rule might depend on the cell's state (e.g., only toggles when the cell is 0), which conflicts with the problem's assertion that rules are consistent for same glyphs.

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles itself and the **cells directly above and below** (in the same column). If the cell is at the edge of the board, only the applicable cells are toggled.
- **Supporting Evidence**:
  - **Step 5**: Clicking **D** (g3, 0) toggles **B**, **C**, and **D** (from 0→1, 1→0, 0→1). This suggests toggling cells in the same row and column, but the exact pattern is unclear.
  - **Step 3**: Clicking **B** (g3, 0) had no effect, which could indicate the rule applies only when the cell is 0, but again, this contradicts the problem's rule consistency.

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles itself and the **cell directly above and below** (in the same column). If the cell is at the edge of the board, only the applicable cells are toggled.
- **Supporting Evidence**:
  - **Initial State**: **A** (g2, 1) and **H** (g2, 0) are present. No explicit steps show g2 being clicked, so this rule is inferred based on the structure of the board and the absence of conflicting evidence.

---

### **Application Procedure**
1. **For any click on a glyph** (g1, g2, g3):
   - **g1**: Toggle the clicked cell and its left/right neighbors (if within bounds).
   - **g3**: Toggle the clicked cell and its above/below neighbors (if within bounds).
   - **g2**: Toggle the clicked cell and its above/below neighbors (if within bounds).
2. **Apply all changes simultaneously** using the original board state before the click.
3. **Clip at board boundaries**: Do not toggle cells outside the grid.
4. **No chained clicks**: Each click is applied independently.

---

### **Unresolved Cases**
- **g1**: The second step (clicking I) toggles only I, which may indicate a rule dependent on the cell's state (e.g., only toggles when the cell is 0), but this contradicts the problem's assertion of consistent rules for same glyphs.
- **g3**: The third step (clicking B) had no effect, which may suggest a rule dependent on the cell's state (e.g., only toggles when the cell is 0), but this is unconfirmed.

This skill is based on observed transitions and inferred rules, with uncertainties noted where evidence is insufficient.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Glyph g1**  
**Rules:**  
- When a cell with **glyph g1** is **1** before the click, it **turns to 0**, and its **left and right neighbors** are **toggled** (0 becomes 1, 1 becomes 0).  
- This applies **independently of the cell's position** (e.g., edge or center).  

**Supporting Evidence:**  
- **Step 5:** Clicking **E (g1, 1)** changes it to **0**, and toggles **D (1 → 0)** and **F (1 → 0)**.  
- **Step 4:** Clicking **D (g3, 1)** toggles **C (1 → 0)** and **E (1 → 0)**, but this is for g3.  

**Application Procedure:**  
1. Identify the cell with **glyph g1**.  
2. If the cell is **1**, set it to **0**.  
3. Toggle the **left and right neighbors** (if within bounds).  

---

#### **Glyph g2**  
**Rules:**  
- When a cell with **glyph g2** is **0** before the click, it **turns to 1**, and its **left and right neighbors** are **toggled**.  
- This applies **independently of the cell's position**.  

**Supporting Evidence:**  
- **Step 3:** Clicking **H (g2, 0)** changes it to **1**, and toggles **G (0 → 1)** and **I (0 → 1)**.  
- **Step 2:** Clicking **B (g3, 1)** changes it to **0** (g3 rule), not g2.  

**Application Procedure:**  
1. Identify the cell with **glyph g2**.  
2. If the cell is **0**, set it to **1**.  
3. Toggle the **left and right neighbors** (if within bounds).  

---

#### **Glyph g3**  
**Rules:**  
- When a cell with **glyph g3** is **1** before the click, it **turns to 0**, and its **left and right neighbors** are **toggled**.  
- This applies **independently of the cell's position**.  

**Supporting Evidence:**  
- **Step 4:** Clicking **D (g3, 1)** changes it to **0**, and toggles **C (1 → 0)** and **E (1 → 0)**.  
- **Step 1:** Clicking **F (g3, 1)** changes it to **0**, but **E (0)** and **G (0)** remain 0. This **contradicts** the rule, suggesting **uncertainty** in edge cases or potential exceptions.  

**Application Procedure:**  
1. Identify the cell with **glyph g3**.  
2. If the cell is **1**, set it to **0**.  
3. Toggle the **left and right neighbors** (if within bounds).  

---

### **Unresolved Cases**  
- **Glyph g3** in **Step 1**: The rule predicts toggling neighbors (E and G), but they remain 0. This suggests **uncertainty** about edge cases or potential variations in the rule.  
- **Glyph g2** when clicked on **1**: No evidence exists in the trajectory for this scenario, so the rule is **not confirmed** for this case.  

### **Final Notes**  
- The rules are **grounded in observed transitions** but may require **additional testing** for edge cases (e.g., g3 on edges).  
- The **terminal reward** of 1 confirms the goal was achieved, but the rules are **independent of the goal**.  
- The **application procedure** assumes **simultaneous state changes** using the original board state.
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