<trajectory_skill id="H04">


### Skill Output

#### **g1 Transition Rules**
- **When clicked on a g1 cell with value 0**:  
  - The cell flips to **1**.  
  - The cell **one row below** in the same column flips to **0** (if it exists).  
  - **Example**: Clicking F (g1, value 0) flips F to 1 and I (row 3, column 3) to 0.  
  - Clicking G (g1, value 0) flips G to 1 (no cell below, so no change to I).  

- **When clicked on a g1 cell with value 1**:  
  - The cell flips to **0**.  
  - No additional changes.  
  - **Example**: Clicking G (g1, value 0) flips to 1; clicking I (g1, value 1) flips to 0.  

#### **g2 Transition Rules**
- **When clicked on a g2 cell with value 1**:  
  - The cell flips to **0**.  
  - The cell **one row below** in the same column flips to **1** (if it exists).  
  - **Example**: Clicking E (g2, value 1) flips E to 0 and I (row 3, column 3) to 0.  
  - Clicking D (g2, value 0) flips D to 1 and G (row 3, column 2) to 0.  

- **When clicked on a g2 cell with value 0**:  
  - The cell flips to **1**.  
  - No additional changes.  

#### **g3 Transition Rules**
- **When clicked on a g3 cell with value 0**:  
  - The cell flips to **1**.  
  - The cell **to the right** flips to **0** (if it exists).  
  - **Example**: Clicking H (g3, value 0) flips H to 1 and I (row 3, column 3) to 0.  
  - Clicking I (g3, value 1) flips I to 0 (no cell to the right, so no change).  

- **When clicked on a g3 cell with value 1**:  
  - The cell flips to **0**.  
  - No additional changes.  

---

### **Application Procedure**
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the value of the cell before the click** (0 or 1).  
3. **Apply the corresponding rule**:  
   - **g1**: Flip the cell and the cell one row below (if valid).  
   - **g2**: Flip the cell and the cell one row below (if valid) when the cell is 1.  
   - **g3**: Flip the cell and the cell to the right (if valid) when the cell is 0.  
4. **Update the board state** simultaneously, ensuring no chained clicks.  

### **Unresolved Cases**
- **g2**: The rule for clicking g2 cells with value 0 is not fully observed in the trajectory.  
- **g3**: The rule for clicking g3 cells with value 1 is not fully observed in the trajectory.  
- **g1**: The rule for clicking g1 cells with value 1 is not fully observed in the trajectory.  

These cases require further observations to confirm the rules.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill Output

#### **Glyph g1 (Initial State: 0)**
- **Rule**: When clicked on a **0**, toggle the cell itself and the cell **directly below** (if within bounds).  
- **Rule**: When clicked on a **1**, toggle the cell itself and the cell **directly to the right** (if within bounds).  
- **Evidence**:  
  - Clicking **F (0)** toggled **F** and **I** (below).  
  - Clicking **G (0)** toggled **G** and **H** (right).  
  - Clicking **F (1)** toggled **F** (no right cell).  
  - Clicking **G (1)** toggled **G** and **H** (right).  
- **Unresolved**: No evidence for g1 when clicked on a 1 in the last column.  

#### **Glyph g2 (Initial State: 1)**
- **Rule**: When clicked on a **1**, toggle the cell itself.  
- **Evidence**:  
  - Clicking **E (1)** toggled **E** (no other changes).  
  - Clicking **E (1)** again toggled **A** (unexplained, possibly a boundary rule).  
- **Unresolved**: No clear pattern for g2 when clicked on a 0.  

#### **Glyph g3 (Initial State: 0)**
- **Rule**: When clicked on a **0**, toggle the cell itself and the cell **directly to the right** (if within bounds).  
- **Evidence**:  
  - Clicking **H (0)** toggled **H** and **I** (right).  
  - Clicking **A (0)** toggled **A** (no right cell).  
- **Unresolved**: No evidence for g3 when clicked on a 1.  

---

### **Application Procedure**
1. **For g1**:  
   - If the cell is **0**, toggle itself and the cell below (if exists).  
   - If the cell is **1**, toggle itself and the cell to the right (if exists).  
2. **For g2**:  
   - If the cell is **1**, toggle itself.  
   - If the cell is **0**, no clear rule (untested).  
3. **For g3**:  
   - If the cell is **0**, toggle itself and the cell to the right (if exists).  
   - If the cell is **1**, no clear rule (untested).  

**Note**: Rules for g2 and g3 when clicked on **1** are untested and require further evidence. Boundary cases (e.g., edges of the board) may have exceptions.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph **g1** toggles its own value (0 ↔ 1).  
**Conditions**:  
- If the cell was **0**, it becomes **1**.  
- If the cell was **1**, it becomes **0**.  
**Evidence**:  
- Clicking **F** (g1, initially 1) → 0 (step 2).  
- Clicking **G** (g1, initially 1) → 0 (step 5).  
**Applicability**:  
- Applies to all cells with glyph g1.  
- No evidence of neighbor interactions; only the clicked cell changes.  

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** toggles its own value (0 ↔ 1).  
**Conditions**:  
- If the cell was **0**, it becomes **1**.  
- If the cell was **1**, it becomes **0**.  
**Evidence**:  
- Clicking **E** (g2, initially 1) → 0 (step 3).  
- Clicking **C** (g2, initially 0) → 1 (step 6).  
**Applicability**:  
- Applies to all cells with glyph g2.  
- No evidence of neighbor interactions; only the clicked cell changes.  

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** toggles its own value (0 ↔ 1).  
**Conditions**:  
- If the cell was **0**, it becomes **1**.  
- If the cell was **1**, it becomes **0**.  
**Evidence**:  
- Clicking **I** (g3, initially 0) → 1 (step 1).  
- Clicking **I** (g3, initially 1) → 0 (step 5).  
**Applicability**:  
- Applies to all cells with glyph g3.  
- No evidence of neighbor interactions; only the clicked cell changes.  

---

### **Unresolved Cases**  
- **Neighbor Effects**: No evidence in the trajectory suggests that glyphs affect neighboring cells. All observed transitions involve only the clicked cell.  
- **Boundary Behavior**: The rules do not specify how glyphs interact with board edges (e.g., clicking a corner cell). The trajectory does not include such cases.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Toggle the cell's value** (0 → 1 or 1 → 0).  
4. **Apply changes simultaneously** using the original board state (no chaining).  

### **Supporting Evidence**  
- Trajectory ID: **H07**  
- All transitions in the trajectory confirm that clicking a glyph toggles its own value, regardless of the glyph type.  
- No evidence of neighbor interactions or boundary-specific rules.  

### **Uncertainty**  
- The rules may not fully account for interactions with neighboring cells or board boundaries, as no such cases are observed in the provided trajectory.  
- The problem's note about "different effects for 0 and 1" is not confirmed by the data.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **If the cell is 0 before the click:**  
  - Toggle the cell to 1.  
  - **No neighboring cells are affected.**  
- **If the cell is 1 before the click:**  
  - Toggle the cell to 0.  
  - **Toggle the cell to the right (east) neighbor.**  
  - **Boundary check:** If the cell is on the rightmost column, no right neighbor exists.  

**Supporting Evidence:**  
- **Step 1:** Clicking B (g1, 0) → B becomes 1 (no changes).  
- **Step 3:** Clicking B (g1, 1) → B becomes 0, E (right neighbor) becomes 0.  

---

#### **Glyph g2**  
**Rule:**  
- **If the cell is 1 before the click:**  
  - Toggle the cell to 0.  
  - **No neighboring cells are affected.**  
- **If the cell is 0 before the click:**  
  - **Unverified.** No evidence in the trajectory.  

**Supporting Evidence:**  
- **Step 2:** Clicking D (g2, 1) → D becomes 0 (no changes).  
- **Unverified cases:** No clicks on g2 when it is 0.  

---

#### **Glyph g3**  
**Rule:**  
- **If the cell is 0 before the click:**  
  - Toggle the cell to 1.  
  - **No neighboring cells are affected.**  
- **If the cell is 1 before the click:**  
  - Toggle the cell to 0.  
  - **Toggle the cell to the right (east) neighbor.**  
  - **Boundary check:** If the cell is on the rightmost column, no right neighbor exists.  

**Supporting Evidence:**  
- **Step 4:** Clicking H (g3, 1) → H becomes 0, I (right neighbor) becomes 1.  

---

### **Application Procedure**  
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the state of the cell before the click** (0 or 1).  
3. **Apply the corresponding rule:**  
   - For **g1** or **g3**:  
     - If the cell is 0 → toggle to 1.  
     - If the cell is 1 → toggle to 0 and affect the right neighbor (if valid).  
   - For **g2**:  
     - If the cell is 1 → toggle to 0.  
     - If the cell is 0 → **unverified** (no rule defined).  
4. **Apply changes simultaneously using the original board state**.  
5. **Clip at boundaries** (e.g., rightmost column has no right neighbor).  

---

### **Unresolved Cases**  
- **g2** behavior when the cell is 0 before the click is **untested** and cannot be inferred from the trajectory.  
- **g1** and **g3** rules for 0-state cells are confirmed, but **g2** lacks evidence.  

This skill is grounded in the observed trajectory and adheres to the problem constraints.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

The state-transition rules for the glyphs **g1**, **g2**, and **g3** are inferred based on the observed trajectory. Rules for **g1** and **g3** are supported by the data, while **g2** lacks sufficient evidence to determine its rules. Here is the skill:

---

#### **g1**  
**Rule**: Clicking a **g1** cell toggles its state (0 → 1 or 1 → 0). No other cells are affected.  
**Evidence**:  
- Clicking **F** (g1) when it was **1** changed it to **0** (step 2).  
- No other cells changed in this step, confirming the rule.  

**Application**:  
- When a **g1** cell is clicked, its state is flipped (0 ↔ 1).  
- No neighboring cells are modified.  

---

#### **g3**  
**Rule**: Clicking a **g3** cell toggles its state and the cell to its **right** (if it exists). If the cell is in the **rightmost column**, only the cell itself is toggled.  
**Evidence**:  
- Clicking **H** (g3) when it was **1** changed it to **0** and toggled **I** (right neighbor) from **0 → 1** (step 1).  
- Clicking **A** (g3) when it was **0** changed it to **1** and toggled **B** (right neighbor) from **1 → 0** (step 3).  
- Clicking **A** again (g3) when it was **1** changed it to **0** and toggled **B** (right neighbor) from **0 → 1** (step 4).  

**Application**:  
- When a **g3** cell is clicked:  
  1. Toggle its own state (0 ↔ 1).  
  2. If the cell is not in the rightmost column, toggle the cell to its **right**.  
  3. If the cell is in the rightmost column, only toggle itself.  

---

#### **g2**  
**Rule**: **Not determined** by the given evidence.  
**Evidence**:  
- No clicks on **g2** cells were recorded in the trajectory.  
- The initial and final states of **g2** cells (C, D, E) remain **0** throughout the trajectory, but no transitions were observed.  

**Application**:  
- No rules can be inferred for **g2** based on the provided data. Further observations are required to determine its behavior.  

---

### Key Uncertainties  
- **g2** rules are unresolved due to lack of observed transitions.  
- The rules for **g1** and **g3** are supported by the trajectory but may require validation on new boards.  

### Example Prediction (for a new board)  
If a **g3** cell is clicked in the **middle column** (e.g., **E**), and it is **1**, the rule would:  
1. Toggle **E** to **0**.  
2. Toggle **F** (right neighbor) from **0 → 1**.  
The resulting state would reflect these changes.  

This skill is grounded in the observed trajectory and adheres to the problem constraints.
</trajectory_skill>