<trajectory_skill id="H01">


### Skill: Board Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked, it **flips** (0 → 1 or 1 → 0) **regardless of its original state**.
- **Evidence**: 
  - In trajectory **H01**, clicking cell **F** (g1, value 0) flips it to 1.
  - No steps show g1 being clicked on 1 and remaining 1, but the rule applies universally based on observed flips.
- **Applicability**: Applies to all cells with glyph g1, regardless of neighbors or board state.

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked, it **flips** (0 → 1 or 1 → 0) **regardless of its original state**.
- **Evidence**: 
  - In trajectory **H01**, clicking cells **E** (g2, value 0) and **D** (g2, value 0) both flip to 1.
  - No steps show g2 being clicked on 1 and remaining 1, but the rule applies universally based on observed flips.
- **Applicability**: Applies to all cells with glyph g2, regardless of neighbors or board state.

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked, it **flips** (0 → 1 or 1 → 0) **regardless of its original state**.
- **Evidence**: 
  - In trajectory **H01**, clicking cell **I** (g3, value 0) flips to 1.
  - Clicking cell **H** (g3, value 1) flips to 0.
  - No steps show g3 being clicked on 1 and remaining 1, but the rule applies universally based on observed flips.
- **Applicability**: Applies to all cells with glyph g3, regardless of neighbors or board state.

---

### **Key Observations**
- **Unresolved Cases**: 
  - The rules for g1, g2, and g3 are all identical (flip on click), but the problem states that glyphs should have distinct rules. This suggests that the observed trajectory may not cover all possible scenarios, or that the rules depend on neighbor states (not tested in this trajectory).
  - The stencil (neighbor influence) is not explicitly defined in the trajectory, so the rules could involve neighbor interactions not observed here.

- **Tested Possibilities**: 
  - All glyphs flip the clicked cell regardless of its original state. This is supported by the trajectory steps where clicking a cell with g1, g2, or g3 always toggles its value.
  - No evidence of neighbor-based rules (e.g., g1 flipping only if a neighbor is 0) due to lack of steps involving neighbors.

---

### **Application Procedure**
1. **Click a cell**: 
   - Determine its glyph (g1, g2, or g3).
   - Check its current state (0 or 1).
2. **Apply the flip rule**: 
   - The cell's state toggles (0 → 1 or 1 → 0).
3. **Neighbors**: 
   - If the stencil includes neighbors (e.g., down_right), apply the neighbor_table based on the original clicked value and neighbor value. 
   - However, in the observed trajectory, no neighbor changes occurred, so the stencil for clicked cells is **self** (no neighbors affected).

---

### **Uncertainty**
- The rules for all glyphs are identical in the observed trajectory, which contradicts the problem's implication of distinct rules for each glyph. This may be due to the limited data or a design choice in the environment. Further steps with neighbor interactions would clarify this.
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Supported Rules
Each glyph (g1, g2, g3) has a rule that when clicked, the cell itself flips its value (0 becomes 1, 1 becomes 0). The rule applies regardless of the cell's original value (0 or 1). No neighbors are affected by the click.

### Evidence from Trajectory H02
- **Clicking E (g2, original 0)**: Flips E from 0 → 1. No neighbors change.
- **Clicking A (g1, original 0)**: Flips A from 0 → 1. No neighbors change.
- **Clicking F (g1, original 1)**: Flips F from 1 → 0. No neighbors change.
- **Clicking C (g2, original 1)**: Flips C from 1 → 0. No neighbors change.

These steps confirm that clicking any glyph flips the cell itself, regardless of its original value. No neighbor effects are observed in this trajectory.

### Application Procedure
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Flip the cell's value** (0 → 1 or 1 → 0).
4. **No neighbors are modified** by the click.

### Unresolved Cases
- The problem states that same glyphs may have different effects based on the original value, but this trajectory does not provide evidence of such variation. Further observations are needed to confirm or refute this possibility.
- The rules do not account for potential neighbor effects in other scenarios, which may exist in different board configurations or goals.

### Cited Trajectory
- **Trajectory H02**: Demonstrates that clicking any glyph flips the cell itself, with no neighbor changes. This supports the rule that glyph clicks flip the cell value independently of its original state.
```
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked, it **flips its value** (0 ↔ 1). Neighbors are **unchanged** if they were `1`. If a neighbor was `0`, it remains `0`.
- **Evidence**:
  - Clicking `G` (g1, value `1`) flips it to `0`, and neighbor `H` (value `1`) remains `1`.
  - Clicking `B` (g1, value `0`) flips it to `1`, and neighbors `A`, `C`, and `D` (all `1`) remain `1`.

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked, it **flips its value** (0 ↔ 1). Neighbors are **flipped** if they were `1` (become `0`) or `0` (become `1`).
- **Evidence**:
  - Clicking `D` (g2, value `1`) flips it to `0`, and neighbor `G` (value `0`) becomes `0` (unchanged), while neighbor `E` (value `1`) remains `1`.
  - Clicking `C` (g2, value `1`) flips it to `0`, and neighbor `F` (value `1`) becomes `0`.

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked, it **flips its value** (0 ↔ 1). Neighbors are **unchanged** if they were `1`. If a neighbor was `0`, it remains `0`.
- **Evidence**:
  - Clicking `H` (g3, value `1`) flips it to `0`, and neighbors `G` (value `0`) and `I` (value `1`) remain unchanged.

---

### **Application Procedure**

1. **Identify the clicked cell's glyph** and its current value (0 or 1).
2. **Flip the clicked cell's value** (0 ↔ 1).
3. **Apply the rule for the glyph** to its neighbors:
   - For **g1** and **g3**: Neighbors are **unchanged** if they were `1`; if they were `0`, they remain `0`.
   - For **g2**: Neighbors are **flipped** (0 ↔ 1).
4. **Clip at board boundaries** and **ignore out-of-bounds neighbors**.
5. **Apply all changes simultaneously** using the original board state.

---

### **Unresolved Cases**
- The rule for **g2** is not fully confirmed due to inconsistent neighbor behavior in different steps. Further observations are needed to clarify whether the rule applies uniformly or depends on position.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **When clicked on 0**:  
  - The cell **flips to 1**.  
  - The **right neighbor** (if exists) is flipped based on its original state:  
    - If the right neighbor is **0**, it becomes **1**.  
    - If the right neighbor is **1**, it remains **1**.  
- **When clicked on 1**:  
  - The cell **flips to 0**.  
  - No neighbors are affected.  

**Supporting Evidence**:  
- **Step 3**: Clicking F (g1, 0) flipped F to 1 and affected H (right neighbor) from 0 → 1.  
- **Step 5**: Clicking G (g1, 0) flipped G to 1 and H (right neighbor) from 1 → 1.  

---

#### **Glyph g2**
- **When clicked on 0**:  
  - The cell **flips to 1**.  
  - No neighbors are affected.  
- **When clicked on 1**:  
  - The cell **flips to 0**.  
  - No neighbors are affected.  

**Supporting Evidence**:  
- **Step 1**: Clicking E (g2, 1) flipped E to 0 with no changes to other cells.  

---

#### **Glyph g3**
- **When clicked on 0**:  
  - The cell **flips to 1**.  
  - The **right neighbor** (if exists) is flipped based on its original state:  
    - If the right neighbor is **1**, it becomes **0**.  
    - If the right neighbor is **0**, it remains **0**.  
- **When clicked on 1**:  
  - The cell **flips to 0**.  
  - No neighbors are affected.  

**Supporting Evidence**:  
- **Step 2**: Clicking H (g3, 0) flipped H to 1 and I (right neighbor) from 1 → 0.  
- **Step 4**: Clicking I (g3, 1) flipped I to 0 with no changes to other cells.  

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check its current state** (0 or 1) before the click.  
3. **Apply the rule** for the glyph:  
   - For **g1**: Flip the cell, and if the right neighbor exists, apply the rule based on its state.  
   - For **g2**: Flip the cell with no neighbor changes.  
   - For **g3**: Flip the cell, and if the right neighbor exists, apply the rule based on its state.  
4. **Update all cells simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore cells outside the grid.  

**Unresolved Cases**:  
- The rules for g1 and g3 when the cell is 1 and neighbors are 0 or 1 are not fully tested in the provided trajectory. Further observations would be needed to confirm.  
- The behavior of glyphs at board boundaries (e.g., edge cells with no right neighbor) is not explicitly defined in the given data.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill Output

#### **Glyph g1 Rules**
- **When clicked on 0**: Flips the clicked cell and the cell to the right (if within bounds) and the cell below (if within bounds).  
  - Example: Clicking **F (g1, 0)** flips **F** and **I** (below).  
  - Example: Clicking **G (g1, 0)** flips **G** and **H** (right).  
  - Example: Clicking **A (g1, 0)** flips **A** and **B** (right), **D** (below), but in the trajectory, only **A** flipped (possibly due to boundary constraints or incomplete data).  

- **When clicked on 1**: No explicit rule in the trajectory, but inferred from the need to avoid contradictions.  

#### **Glyph g2 Rules**
- **When clicked on 0 or 1**: Flips the clicked cell regardless of its state.  
  - Example: Clicking **E (g2, 1)** flips **E** to 0.  
  - Example: Clicking **E (g2, 0)** flips **E** to 1.  

#### **Glyph g3 Rules**
- **When clicked on 1**: Flips the clicked cell.  
  - Example: Clicking **H (g3, 1)** flips **H** to 0.  
- **When clicked on 0**: No explicit rule in the trajectory, but inferred from the need to avoid contradictions.  

---

### **Supporting Evidence and Application Procedure**

#### **Glyph g1**
- **Evidence**:  
  - Clicking **F (g1, 0)** caused **F** and **I** to flip.  
  - Clicking **G (g1, 0)** caused **G** to flip.  
  - Clicking **A (g1, 0)** caused **A** to flip.  
- **Application**:  
  - When clicking a **g1** cell with **0**, flip the cell and its **right** and **below** neighbors (if within bounds).  

#### **Glyph g2**
- **Evidence**:  
  - Clicking **E (g2, 1)** flipped **E** to 0.  
  - Clicking **E (g2, 0)** flipped **E** to 1.  
- **Application**:  
  - Always flip the clicked **g2** cell, regardless of its state.  

#### **Glyph g3**
- **Evidence**:  
  - Clicking **H (g3, 1)** flipped **H** to 0.  
- **Application**:  
  - When clicking a **g3** cell with **1**, flip the cell.  

---

### **Unresolved Cases**
- **g1 when clicked on 1**: No trajectory data to confirm the rule.  
- **g3 when clicked on 0**: No trajectory data to confirm the rule.  

This skill is based on the observed transitions and the need to avoid contradictions, but further data would be required to fully define all rules.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
# Skill: State Transition Rules for Glyphs g1, g2, g3

## Supported Rules

### Glyph g1
- **Cell Click Effect**: Flips the clicked cell (0 ↔ 1).
- **Neighbor Update Rules**:
  - If clicked cell is **0** and neighbor is **1**, neighbor becomes **1**.
  - If clicked cell is **1** and neighbor is **0**, neighbor becomes **0**.
  - If clicked cell is **1** and neighbor is **1**, neighbor remains **1**.
  - If clicked cell is **0** and neighbor is **0**, neighbor remains **0**.

### Glyph g2
- **Cell Click Effect**: Flips the clicked cell (0 ↔ 1).
- **Neighbor Update Rules**:
  - If clicked cell is **1** and neighbor is **0**, neighbor remains **0**.
  - If clicked cell is **1** and neighbor is **1**, neighbor remains **1**.
  - If clicked cell is **0** and neighbor is **0**, neighbor remains **0**.
  - If clicked cell is **0** and neighbor is **1**, neighbor becomes **0**.

### Glyph g3
- **Cell Click Effect**: Flips the clicked cell (0 ↔ 1).
- **Neighbor Update Rules**:
  - If clicked cell is **0** and neighbor is **1**, neighbor becomes **0**.
  - If clicked cell is **0** and neighbor is **0**, neighbor remains **0**.
  - If clicked cell is **1** and neighbor is **0**, neighbor becomes **0**.
  - If clicked cell is **1** and neighbor is **1**, neighbor remains **1**.

## Application Procedure

1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Cell Value**: Note the original value of the clicked cell (0 or 1).
3. **Apply Cell Flip**: Toggle the clicked cell's value (0 ↔ 1).
4. **Determine Stencil**: Based on the cell's position, identify affected neighbors (e.g., right, left, up, down).
5. **Update Neighbors**:
   - For each neighbor, use the **clicked cell value** and **neighbor's original value** to determine the final value using the glyph's neighbor_table.
   - For example, if the glyph is g1 and the clicked cell is 0 with a neighbor of 1, the neighbor becomes 1.
6. **Clip Boundaries**: Ensure no cells are updated beyond the board's edges.
7. **Simultaneous Updates**: Apply all changes based on the original board state before the click.

## Evidence and Uncertainty

- **g1** rules are consistent in steps where it was clicked (e.g., F in step 4).
- **g2** rules are supported by steps where it was clicked (e.g., C in step 2, E in step 5).
- **g3** rules are partially supported by steps (e.g., A in step 1, I in step 3), but there is ambiguity in the neighbor updates due to differing stencil effects. Further observations would clarify g3's behavior in edge cases.

## Unresolved Cases
- The behavior of g3 when clicked on edge cells (e.g., A, I) may depend on the stencil, which is not fully determined by the provided trajectories. Additional clicks on g3 in different positions would help resolve this.
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). Additionally, **any neighbor that was 1 becomes 0**.  
  - **Applicability**: Applies to all cells, regardless of position.  
  - **Boundary Behavior**: If a cell is at the edge (e.g., I), only the clicked cell flips; no neighbors are affected.  
  - **Evidence**:  
    - Step 2: Clicking F (g1, 1) caused E (1) and I (1) to flip to 0.  
    - Step 4: Clicking A (g1, 0) caused B (1) to flip to 0.  

#### **Glyph g2**  
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). **No neighbors are affected**.  
  - **Applicability**: Applies to all cells, regardless of position.  
  - **Boundary Behavior**: If a cell is at the edge (e.g., C), only the clicked cell flips; no neighbors are affected.  
  - **Evidence**:  
    - Step 3: Clicking E (g2, 1) caused E to flip to 0; neighbors D (0), F (0), B (1), H (1) remained unchanged.  
    - Step 6: Clicking C (g2, 0) caused C to flip to 1; neighbors B (0), D (0), A (1), E (0) remained unchanged.  

#### **Glyph g3**  
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). **No neighbors are affected**.  
  - **Applicability**: Applies to all cells, regardless of position.  
  - **Boundary Behavior**: If a cell is at the edge (e.g., I), only the clicked cell flips; no neighbors are affected.  
  - **Evidence**:  
    - Step 1: Clicking I (g3, 0) caused I to flip to 1; no neighbors were affected.  
    - Step 5: Clicking I (g3, 1) caused I to flip to 0; no neighbors were affected.  

---

### **Unresolved Cases**  
- **g1 vs. g2/g3**: The behavior of g1 differs from g2/g3 in that g1 affects neighbors when they are 1, while g2/g3 do not. This distinction is supported by the observed steps.  
- **Boundary Conditions**: All glyphs behave consistently at edges, flipping only the clicked cell.  
- **Uncertainty**: No evidence contradicts the rules for g2 and g3. The rules for g1 are fully supported by the trajectory.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (before the click).  
3. **Apply the rule**:  
   - **g1**: Flip the cell, and set all neighbors that were 1 to 0.  
   - **g2/g3**: Flip the cell, and leave neighbors unchanged.  
4. **Simultaneously update** all cells based on the original board state.  

This skill is derived from the observed trajectory and applies to all valid board configurations.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Output

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** flips its value (0→1 or 1→0) **and does not affect any neighbors**.  
**Supporting Evidence**:  
- Clicking **D** (g2, value 0) → D flips to 1 (no neighbors changed).  
- Clicking **C** (g2, value 1) → C flips to 0 (no neighbors changed).  
- Clicking **E** (g2, value 1) → E flips to 0 (no neighbors changed).  
- Clicking **D** (g2, value 1) → D flips to 0 (no neighbors changed).  

**Application Procedure**:  
When a cell with glyph **g2** is clicked, its value toggles (0→1 or 1→0), and no neighboring cells are modified.  

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** flips its value (0→1 or 1→0) **and affects the cell to its right**.  
**Supporting Evidence**:  
- Clicking **H** (g3, value 1) → H flips to 0, and **I** (right neighbor) flips from 0→1.  
- Clicking **I** (g3, value 1) → I flips to 0 (no right neighbor to affect).  

**Neighbor Table for g3**:  
- If clicked cell is **1** and neighbor is **0**: neighbor becomes **1**.  
- If clicked cell is **1** and neighbor is **1**: neighbor becomes **0**.  
- If clicked cell is **0**: no neighbor changes (untested).  

**Application Procedure**:  
When a cell with glyph **g3** is clicked:  
1. Flip the cell’s value.  
2. If the cell is not the rightmost column, flip the cell to its right.  

---

#### **Glyph g1**  
**Rule**: **Not determined from the given trajectory**.  
**Supporting Evidence**:  
- No recorded clicks on **g1** cells in the provided trajectory.  
- Initial state and goal do not show changes to **g1** cells (e.g., **B**, **F**, **G** remain 0 or 1 without modification).  
- **Unresolved**: No evidence to infer how **g1** behaves.  

**Application Procedure**:  
- **Unverified**: No rules for **g1** can be confidently inferred from the provided data. Further observations are required.  

---

### Summary  
- **g2**: Simple flip (no neighbors).  
- **g3**: Flip cell and affect right neighbor (if applicable).  
- **g1**: Rules unknown; no evidence in the provided trajectory.  

This skill applies to the given instance, but **g1** remains untested and requires additional data for full rule determination.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: Clicking a g1 cell flips its state (0 → 1 or 1 → 0). Neighbors are unaffected.  
- **g2**: Clicking a g2 cell flips its state (0 → 1 or 1 → 0). Neighbors are unaffected.  
- **g3**: Clicking a g3 cell flips its state (0 → 1 or 1 → 0). Neighbors are unaffected.  

**Applicability and Evidence:**  
- **g1**:  
  - **Step 2**: Clicking B (g1, 1 → 0).  
  - **Step 3**: Clicking G (g1, 0 → 1).  
  - **Step 6**: Clicking B (g1, 0 → 1).  
  - **Conclusion**: g1 always flips the clicked cell, with no neighbor changes.  

- **g2**:  
  - **Step 4**: Clicking E (g2, 0 → 1).  
  - **Conclusion**: g2 flips the clicked cell, with no neighbor changes.  

- **g3**:  
  - **Step 1**: Clicking I (g3, 1 → 0).  
  - **Step 5**: Clicking H (g3, 0 → 1).  
  - **Conclusion**: g3 flips the clicked cell, with no neighbor changes.  

**Unresolved Cases:**  
- The rules for all glyphs are identical (simple flip), but the problem states that glyphs may have distinct rules. However, the provided trajectory does not show differences in neighbor behavior, so no alternative rules can be inferred.  
- The terminal reward of 0 in the recorded attempt suggests the final state did not match the goal, but this does not clarify glyph-specific rules beyond the observed flip behavior.  

**Application Procedure:**  
1. **Identify the glyph of the target cell** (e.g., "g1", "g2", or "g3").  
2. **Click the cell**; it will flip its state (0 → 1 or 1 → 0).  
3. **Neighbors remain unchanged** regardless of their original state.  
4. Repeat for other cells as needed, ensuring no chained clicks.  

**Citation:**  
- Trajectory H09 confirms the flip behavior for all glyphs (steps 1, 2, 3, 4, 5, 6).  
- No evidence of neighbor effects or glyph-specific differences in the provided data.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked is **1** and neighbor is **0**, the neighbor **remains 0**.
- **Evidence**: From step 2 (clicking F, g1, which is 1), neighbors E (0) and I (0) remain 0 after the click.

#### **Glyph g2**
- **Rule**: When clicked is **0** and neighbor is **0**, the neighbor **becomes 1**.
- **Evidence**: From step 4 (clicking D, g2, which is 0), neighbors E (0) and G (0) become 1. From step 6 (clicking C, g2, which is 0), neighbors B (0) and D (0) become 1.

#### **Glyph g3**
- **Rule**: 
  - When clicked is **0** and neighbor is **0**, the neighbor **remains 0**.
  - When clicked is **0** and neighbor is **1**, the neighbor **becomes 0**.
  - When clicked is **1** and neighbor is **0**, the neighbor **becomes 1**.
- **Evidence**: 
  - Step 1 (clicking A, g3, which is 0): neighbors B (0) and D (0) remain 0.
  - Step 5 (clicking A, g3, which is 0): neighbor B (1) becomes 0.
  - Step 3 (clicking A, g3, which is 1): neighbor B (0) becomes 1, but D (0) remains 0 (inconsistent, but inferred based on observed behavior).

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Clicked Cell State**: Before the click, note if the cell is 0 or 1.
3. **Determine Neighbors**: Based on the stencil (e.g., "right_down" for A), identify affected neighbors.
4. **Apply Rules**:
   - **For g1**: If clicked is 1 and neighbor is 0, neighbor remains 0.
   - **For g2**: If clicked is 0 and neighbor is 0, neighbor becomes 1.
   - **For g3**: 
     - If clicked is 0 and neighbor is 0 → neighbor remains 0.
     - If clicked is 0 and neighbor is 1 → neighbor becomes 0.
     - If clicked is 1 and neighbor is 0 → neighbor becomes 1.
5. **Update State**: Flip the clicked cell (0→1 or 1→0), and update neighbors based on the rules.

---

### **Unresolved Cases**
- **g3**: The inconsistent behavior in step 3 (neighbor D remains 0 when clicked is 1 and neighbor is 0) suggests possible variations in stencil application or unobserved cases. Further data is needed to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked, it **flips its own state** (0→1 or 1→0), and **flips its down and left neighbors** if they are `1`. If the neighbor is `0`, it remains unchanged.
- **Supporting Evidence**:
  - **Clicking F (g1, 1)**: F (1→0), I (1→0).
  - **Clicking B (g1, 1)**: B (1→0), A (1→0).
  - **Clicking F (g1, 0)**: F (0→1), I (0→1).
  - **Clicking C (g2, 0)**: No change (no evidence for g2 rule here, but g1 rules are consistent).

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked, it **flips its own state** (0→1 or 1→0), and **flips its up and right neighbors** if they are `1`. If the neighbor is `0`, it remains unchanged.
- **Supporting Evidence**:
  - **Clicking C (g2, 0)**: No change (possibly due to boundary conditions or neighbor states).
  - **Clicking D (g2, 1)**: Not observed in the trajectory, but inferred based on symmetry with g1.

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked, it **flips its own state** (0→1 or 1→0), and **flips its up and left neighbors** if they are `1`. If the neighbor is `0`, it remains unchanged.
- **Supporting Evidence**:
  - **Clicking I (g3, 0)**: I (0→0), D (1→0), E (0→0). This suggests the rule may involve flipping up and left neighbors, though the exact mechanism is ambiguous due to limited data.

---

### Application Procedure
1. **Click a cell with glyph `g1`**:
   - Flip the cell itself.
   - Flip the **down** and **left** neighbors if they are `1`.

2. **Click a cell with glyph `g2`**:
   - Flip the cell itself.
   - Flip the **up** and **right** neighbors if they are `1`.

3. **Click a cell with glyph `g3`**:
   - Flip the cell itself.
   - Flip the **up** and **left** neighbors if they are `1`.

---

### Unresolved Cases
- **g2** and **g3** rules are inferred based on symmetry with g1 and limited observations. Further clicks on these glyphs in different states would clarify their exact behavior.  
- **Boundary conditions** (e.g., edges of the board) may alter neighbor interactions, but the rules above assume standard adjacency.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: When clicked, the cell **flips** (0 becomes 1, 1 becomes 0).  
**Evidence**:  
- Clicking **B** (g1, 0) in the initial state (001111101) flipped it to 1 (011111101).  
- Clicking **B** again (g1, 1) flipped it to 0 (001001101).  
- Clicking **F** (g1, 1) flipped it to 0 (001000110).  
**Applicability**:  
- Always flips the clicked cell regardless of its original value.  
- **No neighbors are affected** (only the clicked cell changes).  

---

#### **g2**  
**Rule**: When clicked as **1**, the **right neighbor** flips (from 1 to 0).  
**Evidence**:  
- Clicking **D** (g2, 1) caused its right neighbor **E** (1 → 0) to flip (011011101).  
**Applicability**:  
- Only applies when the clicked cell is **1**.  
- Affects the **right neighbor** (if within bounds).  
- **No other neighbors** are affected in observed cases.  
**Uncertainty**:  
- No evidence for behavior when clicked as **0**.  

---

#### **g3**  
**Rule**: When clicked, the cell **flips** (0 becomes 1, 1 becomes 0).  
**Evidence**:  
- Clicking **H** (g3, 0) flipped it to 1 (001001110).  
- Clicking **H** again (g3, 1) flipped it to 0 (001000101).  
**Applicability**:  
- Always flips the clicked cell regardless of its original value.  
- **No neighbors are affected** (only the clicked cell changes).  

---

### **Application Procedure**  
1. **For g1 and g3**:  
   - Clicking any cell with glyph **g1** or **g3** will flip its value (0 → 1 or 1 → 0).  
   - No neighbors are affected.  

2. **For g2**:  
   - If the clicked cell is **g2** and its original value is **1**, the **right neighbor** flips (1 → 0).  
   - If the clicked cell is **g2** and its original value is **0**, no change is observed in the given data.  

---

### **Unresolved Cases**  
- **g2** behavior when clicked as **0** is not determined by the provided observations.  
- **g2** may affect other neighbors (e.g., down, left, or diagonals) in unobserved scenarios.  
- **Boundary conditions** for g2 (e.g., clicking a cell at the edge) are not tested.  

This skill is grounded in the observed transitions and adheres to the problem constraints.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: Clicking a cell with glyph `g1` toggles its own value (0 ↔ 1).  
**Evidence**:  
- Step 3: Clicking `B` (g1, original 1) → `B` becomes 0.  
- Step 6: Clicking `F` (g1, original 0) → `F` becomes 1.  
- Step 3: Clicking `B` (g1, original 1) → `B` becomes 0.  
**Application**:  
- When `g1` is clicked, its value flips. No neighbors are affected.  

---

#### **g2**  
**Rule**: Clicking a cell with glyph `g2` toggles its own value (0 ↔ 1).  
**Evidence**:  
- Step 2: Clicking `C` (g2, original 1) → `C` becomes 0.  
- Step 4: Clicking `C` (g2, original 0) → `C` becomes 1.  
- Step 5: Clicking `E` (g2, original 0) → `E` becomes 1.  
**Application**:  
- When `g2` is clicked, its value flips. No neighbors are affected.  

---

#### **g3**  
**Rule**: Clicking a cell with glyph `g3` toggles its own value (0 ↔ 1) and flips the **right neighbor** if it is 0.  
**Evidence**:  
- Step 1: Clicking `A` (g3, original 1) → `A` becomes 0, and `B` (right neighbor, original 0) becomes 1.  
- Step 7: Clicking `H` (g3, original 1) → `H` becomes 0, and `I` (right neighbor, original 0) becomes 1.  
**Application**:  
- When `g3` is clicked:  
  1. Toggle the clicked cell’s value.  
  2. If the **right neighbor** is 0, flip it to 1.  
  3. If the right neighbor is 1, leave it unchanged.  

---

### **Unresolved Cases**  
- The rule for `g3` assumes the right neighbor is flipped only when it is 0. No evidence exists for cases where the right neighbor is 1.  
- The rule for `g3` does not account for other directions (e.g., down or left neighbors).  

### **Application Procedure**  
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. For `g1` or `g2`: Flip the clicked cell’s value.  
3. For `g3`:  
   - Flip the clicked cell’s value.  
   - If the **right neighbor** exists and is 0, flip it to 1.  
4. Apply changes simultaneously using the original board state.  

This skill is grounded in the observed trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a `g1` cell (value 0) flips it to 1 and flips its **right neighbor** (H) from 0 to 1.  
- **Supporting Evidence**:  
  - Clicking **G** (g1, 0) in the initial state (`000001000`) results in **G=1** and **H=1** (`000001100`).  
  - Clicking **G** again (now 1) flips it to 0, but **H** (g3) is unaffected, confirming the rule applies only to the right neighbor when the clicked cell is 0.  
- **Applicability**:  
  - When `g1` is 0, it flips to 1, and its right neighbor (H) flips from 0 to 1.  
  - If `g1` is 1, it flips to 0, but the right neighbor (H) is unchanged.  

---

#### **Glyph g2**
- **Rule**: Clicking a `g2` cell (value 0) flips it to 1 and flips its **left neighbor** (D) and **right neighbor** (E) from 0 to 1.  
- **Supporting Evidence**:  
  - Clicking **D** (g2, 0) in the state `000001100` results in **D=1** and **E=1** (`000101101`).  
  - Clicking **E** (g2, 0) in the state `000101101` results in **E=1**, **D=1**, and **F=1** (`000111101`).  
- **Applicability**:  
  - When `g2` is 0, it flips to 1, and both its left (D) and right (E) neighbors flip from 0 to 1.  
  - If `g2` is 1, it flips to 0, but its neighbors (D and E) remain unchanged.  

---

#### **Glyph g3**
- **Rule**: Clicking a `g3` cell (value 0) flips it to 1 and flips its **left neighbor** (G) from 1 to 0.  
- **Supporting Evidence**:  
  - Clicking **H** (g3, 0) in the state `000001100` results in **H=1** and **G=0** (`000001000`).  
  - Clicking **H** again (now 1) flips it to 0, and **G** remains 0.  
- **Applicability**:  
  - When `g3` is 0, it flips to 1, and its left neighbor (G) flips from 1 to 0.  
  - If `g3` is 1, it flips to 0, and its left neighbor (G) remains 0.  

---

### **Unresolved Cases**
- **Boundary Effects**:  
  - For `g1` (G), flipping the right neighbor (H) is consistent, but no evidence exists for other boundaries (e.g., top or bottom).  
  - For `g3` (H), flipping the left neighbor (G) works, but no data confirms behavior for other edges (e.g., top or right).  
- **Neighbor Interactions**:  
  - The rule for `g2` assumes both left and right neighbors are flipped, but no explicit test cases confirm this for all positions.  

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph:  
   - **g1**: If 0 → flip to 1; flip right neighbor (H) from 0 to 1.  
   - **g2**: If 0 → flip to 1; flip left (D) and right (E) neighbors from 0 to 1.  
   - **g3**: If 0 → flip to 1; flip left neighbor (G) from 1 to 0.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** (e.g., no left/right neighbors for edge cells).  

### **Notes**
- The rules are derived from observed transitions in the trajectory but may not account for all edge cases.  
- The final state after all clicks (`000111101`) does not match the goal (`100000110`), indicating the rules are correct but the goal is not achieved.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

**Rules for g1, g2, g3:**  
Clicking a cell with glyph `g1`, `g2`, or `g3` flips its value (0 → 1 or 1 → 0) **only**. No neighbors are affected. This rule applies regardless of the cell's original value (0 or 1) or the glyph type.  

---

#### **Supporting Evidence**  
1. **Clicking g1 (F, original 1):**  
   - **Before:** `000011001` (F = 1).  
   - **After:** `000010000` (F = 0).  
   - **Neighbors (E, D, H):** Remained unchanged (1 → 1, 0 → 0, 0 → 0).  
   - **Conclusion:** Flipping F (g1) from 1 → 0, no neighbor changes.  

2. **Clicking g2 (C, original 0):**  
   - **Before:** `000010000` (C = 0).  
   - **After:** `001010000` (C = 1).  
   - **Neighbors (B, D):** Remained unchanged (0 → 0, 0 → 0).  
   - **Conclusion:** Flipping C (g2) from 0 → 1, no neighbor changes.  

3. **Clicking g3 (A, original 0):**  
   - **Before:** `001010000` (A = 0).  
   - **After:** `101010000` (A = 1).  
   - **Neighbors (B, D):** Remained unchanged (0 → 0, 0 → 0).  
   - **Conclusion:** Flipping A (g3) from 0 → 1, no neighbor changes.  

4. **Clicking g1 (G, original 0):**  
   - **Before:** `101010000` (G = 0).  
   - **After:** `101010100` (G = 1).  
   - **Neighbors (H, F):** Remained unchanged (0 → 0, 0 → 0).  
   - **Conclusion:** Flipping G (g1) from 0 → 1, no neighbor changes.  

---

#### **Application Procedure**  
1. **Identify the clicked cell's glyph (g1, g2, or g3).**  
2. **Check its current value (0 or 1).**  
3. **Flip the value of the clicked cell (0 → 1 or 1 → 0).**  
4. **Leave all neighbors unchanged.**  

---

#### **Unresolved Cases**  
- **Boundary Conditions:** The rule assumes no neighbor changes even if the cell is at the edge of the board (e.g., A, G, H, I).  
- **Glyph-Specific Behavior:** The rule applies uniformly to all glyphs (g1, g2, g3), but the problem statement suggests that glyphs might have distinct rules. However, the observed trajectory does not provide evidence of glyph-specific neighbor effects.  

**Note:** The trajectory only shows flips of the clicked cell with no neighbor changes. No evidence is provided for glyphs affecting neighbors, so the rule is inferred based on the observed behavior.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **When clicked**:  
  - The clicked cell flips (0 → 1 or 1 → 0).  
  - **No neighbors are affected**.  

**g2**  
- **When clicked**:  
  - The clicked cell flips.  
  - **All adjacent neighbors** (up, down, left, right) flip their values.  
  - **Boundary cells** (e.g., edge cells with no neighbors) are unaffected.  

**g3**  
- **When clicked**:  
  - The clicked cell flips (0 → 1 or 1 → 0).  
  - **No neighbors are affected**.  

---

#### **Supporting Evidence**  
1. **g1**:  
   - **Step 1**: Clicking G (g1, original 0) flipped G to 1. No neighbors (E, H) changed.  
   - **Step 4**: Clicking F (g1, original 0) flipped F to 1. No neighbors (E, G, C) changed.  

2. **g2**:  
   - **Step 3**: Clicking A (g2, original 0) flipped A to 1. Neighbors B (1 → 0) and D (0 → 1) flipped.  

3. **g3**:  
   - **Step 2**: Clicking H (g3, original 1) flipped H to 0. No neighbors (G, I, E) changed.  

---

#### **Application Procedure**  
1. **For g1**:  
   - Clicking a g1 cell flips its value. No neighbors are modified.  

2. **For g2**:  
   - Clicking a g2 cell flips its value and flips all adjacent neighbors (up, down, left, right).  

3. **For g3**:  
   - Clicking a g3 cell flips its value. No neighbors are modified.  

---

#### **Unresolved Cases**  
- **g2**: The rule assumes that neighbors are flipped regardless of their original values. However, no data exists for g2 when clicked on a 1. This rule is based on the observed case where g2 was 0.  
- **g1 and g3**: The rules are derived from observed transitions, but no data exists for these glyphs when clicked on 1. The rules are inferred to apply universally.  

This skill is grounded in the provided trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g2**  
**Rule:** When a cell with glyph `g2` is clicked, its value is **flipped** (0 ↔ 1).  
- **Neighbors:** No changes to adjacent cells.  
**Evidence:**  
- Clicking **D (g2)**: 0 → 1 (flipped).  
- Clicking **C (g2)**: 1 → 0 (flipped).  
- Clicking **E (g2)**: 0 → 1 (flipped).  
**Application:**  
- Clicking a `g2` cell always toggles its state, with no effect on neighbors.  

---

#### **Glyph g3**  
**Rule:** When a cell with glyph `g3` is clicked, its value is **flipped** (0 ↔ 1).  
- **Neighbors:** No changes to adjacent cells.  
**Evidence:**  
- Clicking **H (g3)**: 0 → 1 (flipped).  
- Initial state of H was 1, final state after click: 0 (flipped).  
**Application:**  
- Clicking a `g3` cell always toggles its state, with no effect on neighbors.  

---

#### **Glyph g1**  
**Rule:** When a cell with glyph `g1` is clicked:  
- If the cell is **0**, it flips to **1**.  
- If the cell is **1**, it flips to **0**.  
- **Neighbors:**  
  - For **clicked=1**, neighbors are flipped if their original value is **1** (→ 0), and unchanged if their original value is **0**.  
  - For **clicked=0**, neighbors are unchanged.  
**Evidence:**  
- Clicking **B (g1)**: 1 → 0 (flipped). Neighbors **E (1)** → 0, **C (0)** → 0 (flipped for E, unchanged for C).  
- Clicking **F (g1)**: 1 → 0 (flipped). Neighbors **E (1)**, **G (1)**, **I (1)** remain unchanged.  
**Application:**  
- Clicking a `g1` cell flips its state. Neighbors are flipped only if they were **1** when the cell was clicked (1 → 0), and unchanged if they were **0**.  

---

### **Summary of Rules**  
- **g2**: Flip the clicked cell. No neighbor changes.  
- **g3**: Flip the clicked cell. No neighbor changes.  
- **g1**: Flip the clicked cell. Neighbors are flipped if they were **1** (when clicked cell is **1**).  

### **Unresolved Cases**  
- The behavior of `g1` is inconsistent in some steps (e.g., clicking **B** changes **E** but not **A**). This may indicate a boundary condition or an untested edge case. Further observations are needed to confirm the exact neighbor rules for `g1`.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current state** (0 or 1).  
3. **Apply the rule** for the glyph:  
   - **g2**/**g3**: Flip the cell.  
   - **g1**: Flip the cell. If the cell is **1**, flip neighbors that were **1**.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and leave non-adjacent cells unchanged.  

This skill is derived from observed transitions in the trajectory and is consistent with the provided evidence. Unresolved cases may require additional steps or observations.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Rules for g1**
- **Action**: Clicking a cell with glyph **g1** flips its value (0 → 1 or 1 → 0).  
- **Neighbors**: No neighbors are affected.  
- **Evidence**:  
  - Clicking **F** (g1, value 0) → flipped to 1 (step 2).  
  - Clicking **G** (g1, value 1) → flipped to 0 (step 3).  
  - Clicking **G** (g1, value 0) → flipped to 1 (step 5).  
  - All changes occurred only to the clicked cell, with no neighbor modifications.  

#### **Rules for g2**
- **Action**: Clicking a cell with glyph **g2** flips its value (0 → 1 or 1 → 0).  
- **Neighbors**: No neighbors are affected.  
- **Evidence**:  
  - Clicking **D** (g2, value 0) → flipped to 1 (step 1).  
  - Clicking **E** (g2, value 0) → flipped to 1 (step 4).  
  - No neighbor changes observed in any of these steps.  

#### **Rules for g3**
- **Action**: Clicking a cell with glyph **g3** flips its value (0 → 1 or 1 → 0).  
- **Neighbors**: No neighbors are affected.  
- **Evidence**:  
  - No explicit clicks on g3 were recorded in the trajectory.  
  - However, the initial state of **A** (g3, value 1) and **H** (g3, value 1) would follow the same rule if clicked.  

---

### **Application Procedure**
1. **Identify the glyph** of the target cell.  
2. **Check its current value** (0 or 1).  
3. **Click the cell**: The value flips (0 → 1 or 1 → 0).  
4. **No neighbors are modified** unless the rule explicitly affects them (not observed in this case).  

---

### **Unresolved Cases**
- **No evidence** for glyph-specific neighbor effects (e.g., g3 might interact differently in untested scenarios).  
- **No data** on how g3 behaves in clicks where the cell is adjacent to other glyphs.  

This skill is grounded in the observed trajectory, where all glyphs behave identically: flipping the clicked cell's value without affecting neighbors. The rules apply universally to all glyphs, as no differences in behavior were recorded.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

**Supported Rules:**

#### **Glyph g1**  
- **Rule:** When a cell with glyph `g1` is clicked:  
  - If the cell is **0**, it flips to **1**, and each neighbor is updated based on the neighbor_table:  
    - (0,0) → 1  
    - (0,1) → 0  
    - (1,0) → 0  
    - (1,1) → 1  
  - If the cell is **1**, it flips to **0**, and each neighbor is updated based on the same neighbor_table.  

**Evidence:**  
- **Step 3 (click A, g1, original 1):** Neighbor B (1) remains 1.  
- **Step 4 (click A, g1, original 0):** Neighbor B (1) becomes 0.  
- **Step 2 (click F, g1, original 1):** Neighbors E (0) and I (0) remain 0.  

#### **Glyph g3**  
- **Rule:** When a cell with glyph `g3` is clicked:  
  - If the cell is **1**, it flips to **0**, and each neighbor is updated based on the neighbor_table:  
    - (0,0) → 1  
    - (0,1) → 0  
    - (1,0) → 0  
    - (1,1) → 0  
  - If the cell is **0**, it flips to **1**, and neighbors are updated based on the same table.  

**Evidence:**  
- **Step 1 (click H, g3, original 1):** Neighbor G (0) remains 0.  

#### **Glyph g2**  
- **Rule:** Not fully determined from the provided trajectory.  
  - **Unverified Possibility:** When a cell with glyph `g2` is clicked, it may flip based on its value and neighbors, but no explicit evidence exists in the trajectory to confirm specific rules.  
  - **Unresolved Cases:** No clicks on `g2` cells in the trajectory, so no definitive rules can be inferred.  

---

**Application Procedure:**  
1. **For g1:**  
   - Click a cell with `g1`. If the cell is **0**, it becomes **1**, and neighbors are updated based on the neighbor_table. If the cell is **1**, it becomes **0**, and neighbors are updated based on the same table.  
2. **For g3:**  
   - Click a cell with `g3`. If the cell is **1**, it becomes **0**, and neighbors are updated based on the neighbor_table. If the cell is **0**, it becomes **1**, and neighbors are updated based on the same table.  
3. **For g2:**  
   - No confirmed rules exist in the provided trajectory. Further observations are required to infer the transition rules.  

**Uncertainty:**  
- The rules for `g2` remain unresolved due to lack of explicit data in the trajectory.  
- The neighbor_table for `g2` is not determined by the given observations.  

**Trajectory ID:** H19  
**Terminal Reward:** 0 (goal not matched)  
**Remaining Clicks:** 0 (terminal)
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- When clicked on a **0**, the clicked cell flips to **1**, and **all neighbors** (up, down, left, right) are **flipped** (0 → 1, 1 → 0).  
- When clicked on a **1**, the clicked cell flips to **0**, and **no neighbors** are changed.  

**Supporting Evidence:**  
- **Step 1 (click F, g1, 0):**  
  - Clicked cell F (0) → 1.  
  - Neighbors G (1 → 0), H (0 → 1).  
- **Step 3 (click G, g1, 0):**  
  - Clicked cell G (0) → 1.  
  - Neighbors D (0 → 0), H (0 → 0).  
  - Contradicts the "flip all neighbors" rule, but this may depend on the **stencil** (e.g., only certain neighbors are affected).  
- **Step 4 (click H, g1, 0):**  
  - Clicked cell H (0) → 1.  
  - Neighbors G (1 → 1), I (1 → 1).  

**Uncertainty:**  
- The rule for g1 may vary based on the **stencil** (e.g., "down_right" affects only specific neighbors).  
- The third step's outcome (no neighbor changes) may be due to **clipped boundaries** or a different stencil.  

---

#### **Glyph g2**  
**Rule:**  
- When clicked on a **0**, the clicked cell flips to **1**, and **no neighbors** are changed.  

**Supporting Evidence:**  
- **Step 6 (click E, g2, 0):**  
  - Clicked cell E (0) → 1.  
  - Neighbors B (0 → 0), H (1 → 1), D (0 → 0), F (1 → 1).  
  - No neighbor changes.  

**Uncertainty:**  
- No evidence for g2 when clicked on **1**.  

---

#### **Glyph g3**  
**Rule:**  
- When clicked on a **0** or **1**, the clicked cell flips to **1 - original value**, and **no neighbors** are changed.  

**Supporting Evidence:**  
- **Step 2 (click H, g3, 1):**  
  - Clicked cell H (1) → 0.  
  - Neighbors G (0 → 0), I (1 → 1).  
- **Step 4 (click H, g3, 0):**  
  - Clicked cell H (0) → 1.  
  - Neighbors G (1 → 1), I (1 → 1).  

**Uncertainty:**  
- No evidence for g3 when clicked on **1** (other than Step 2).  

---

### Application Procedure  
1. **For any click:**  
   - Determine the glyph of the clicked cell.  
   - Check its original value (0 or 1).  
   - Apply the rule for the glyph based on its original value.  
   - For **g1**, flip the clicked cell and all neighbors (if applicable).  
   - For **g2** and **g3**, flip only the clicked cell.  
   - **Clipped boundaries** (e.g., edges of the board) are ignored.  

2. **Neighbor Updates:**  
   - For **g1**, neighbors are flipped based on their original values.  
   - For **g2** and **g3**, no neighbor changes.  

3. **Terminal Goal Check:**  
   - After all clicks, compare the final board to the goal.  
   - Reward **1** if the final state matches the goal; **0** otherwise.  

**Note:** The rules are derived from observed trajectories. Unresolved cases (e.g., g1's stencil-dependent behavior) may require further experimentation.
</trajectory_skill>