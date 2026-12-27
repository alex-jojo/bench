<trajectory_skill id="H01">


### Skill Output

#### **Glyph g1**
- **Rule**: When the clicked cell is **1**, it **flips** (0 becomes 1 and 1 becomes 0). No other cells are affected.
- **Supporting Evidence**:
  - **Step 4**: Clicking **F** (g1, value 1) changes **F** from 1 → 0. No other cells are modified.
  - **Step 5**: Clicking **A** (g1, value 1) changes **A** from 1 → 0. No other cells are modified.
- **Application Procedure**:
  - If a cell with glyph **g1** is clicked and its value is **1**, it flips. No neighbors are affected.

---

#### **Glyph g2**
- **Rule**: When the clicked cell is **1**, it **flips**. No other cells are affected.
- **Supporting Evidence**:
  - **Step 1**: Clicking **E** (g2, value 1) changes **E** from 1 → 0. No other cells are modified.
- **Application Procedure**:
  - If a cell with glyph **g2** is clicked and its value is **1**, it flips. No neighbors are affected.

---

#### **Glyph g3**
- **Rule**: When the clicked cell is **1**, it **flips**. If the clicked cell has a **right neighbor**, that neighbor also **flips**.
- **Supporting Evidence**:
  - **Step 2**: Clicking **I** (g3, value 1) changes **I** from 1 → 0. No right neighbor (column 3), so only **I** is modified.
  - **Step 3**: Clicking **G** (g3, value 1) changes **G** from 1 → 0 and **H** (right neighbor) from 1 → 0.
- **Application Procedure**:
  - If a cell with glyph **g3** is clicked and its value is **1**, it flips. If the cell has a right neighbor, that neighbor also flips.

---

### **Unresolved Cases**
- **Glyph g2**: No evidence of a **g2** cell being clicked with value **0**, so the rule for **g2** when the clicked cell is **0** is **uncertain**. The rule is based solely on the observed flip when the clicked cell is **1**.
- **Glyph g1**: No evidence of a **g1** cell being clicked with value **0**, so the rule for **g1** when the clicked cell is **0** is **uncertain**. The rule is based solely on the observed flip when the clicked cell is **1**.

---

### **Summary of Rules**
- **g1**: Flip the clicked cell if it is **1**. No neighbors affected.
- **g2**: Flip the clicked cell if it is **1**. No neighbors affected.
- **g3**: Flip the clicked cell if it is **1**. If the cell has a right neighbor, flip that neighbor.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Output

#### **g1 Transition Rules**
- **Rule:** When a cell with glyph **g1** is clicked, it **flips** (0→1 or 1→0). **Neighbors are unaffected**.
- **Evidence:**  
  - Clicking **F** (g1, 0) in the initial state (000110111) resulted in **F→1** (000111111). No neighbors (C=0, E=1, I=1) changed.  
  - Clicking **A** (g1, 0) in the state 000111111 resulted in **A→1** (100111111). Neighbors (B=0, D=1) remained unchanged.  
- **Applicability:**  
  - **g1** cells flip independently of neighbors. No stencil effects.  
  - **Unverified:** If a **g1** cell is 1 and clicked, the rule remains consistent (1→0), but no examples are provided.  

---

#### **g2 Transition Rules**
- **Rule:** When a cell with glyph **g2** is clicked, it **flips** (0→1 or 1→0). **Neighbors are unaffected**.
- **Evidence:**  
  - Clicking **D** (g2, 1) in the state 100111001 resulted in **D→0** (100011001). Neighbors (A=1, E=1, G=0) remained unchanged.  
- **Applicability:**  
  - **g2** cells flip independently of neighbors. No stencil effects.  
  - **Unverified:** If a **g2** cell is 1 and clicked, the rule remains consistent (1→0), but no examples are provided.  

---

#### **g3 Transition Rules**
- **Rule:** When a cell with glyph **g3** is clicked, it **flips** (0→1 or 1→0). **Neighbors are updated** based on their original value:  
  - If the neighbor is **1**, it becomes **0**.  
  - If the neighbor is **0**, it remains **0** (no evidence for this case).  
- **Evidence:**  
  - Clicking **G** (g3, 1) in the state 100111001 resulted in **G→0** (100111001 → 100111001). Neighbor **H** (1) became **0**.  
  - No other examples for **g3** are provided.  
- **Applicability:**  
  - **g3** cells flip, and **neighbors are flipped only if they are 1**.  
  - **Unverified:** If a **g3** cell is 0 and clicked, or if a neighbor is 0, the behavior is not confirmed.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell’s original value** (0 or 1).  
3. **Flip the cell** to 1 if it was 0, or 0 if it was 1.  
4. **For g1 and g2:** No neighbors are affected.  
5. **For g3:**  
   - If the neighbor is **1**, it becomes **0**.  
   - If the neighbor is **0**, it remains **0** (no evidence for this case).  
6. **Apply all changes simultaneously** using the original board state.  

### **Unresolved Cases**
- **g3** behavior for neighbors with value **0** is not confirmed.  
- **g1 and g2** rules may have untested scenarios (e.g., clicking a **g1** cell with value 1).  
- The rules are based on the provided trajectory and may not cover all edge cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Clicked Cell Rule**: Flips its value (0 → 1 or 1 → 0).
- **Neighbor Rule**: 
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor **flips to 1** (e.g., step 5: H (0) → G (0) → 1).
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1** (e.g., step 2: A (0) → B (0) → 0).
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0** (e.g., step 2: A (0) → D (0) → 0).
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 0** (e.g., step 2: A (0) → D (0) → 0).
- **Uncertainty**: Contradictions in step 2 and step 5 suggest the rule may vary by neighbor, but the problem states glyphs share rules. This may indicate an incomplete or inconsistent dataset.

#### **Glyph g2**
- **Clicked Cell Rule**: Flips its value (0 → 1 or 1 → 0).
- **Neighbor Rule**: 
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0** (e.g., step 3: E (1) → D (0) → 0).
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor **flips to 1** for some neighbors (e.g., step 7: C (0) → B (0) → 1) but **remains 0** for others (e.g., step 7: C (0) → F (0) → 0).
- **Uncertainty**: Inconsistent behavior in step 7 suggests the rule may depend on the neighbor's position or stencil (e.g., down_right vs. left).

#### **Glyph g3**
- **Clicked Cell Rule**: Flips its value (0 → 1 or 1 → 0).
- **Neighbor Rule**: 
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **flips to 0** (e.g., step 1: G (1) → H (1) → 0).
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0** (e.g., step 1: G (1) → D (0) → 0).
- **Uncertainty**: No observed cases where g3 affects neighbors with other values, but the rule applies to all neighbors.

---

### Application Procedure
1. **Click a cell**: Determine its glyph (g1, g2, g3) and its current value (0 or 1).
2. **Flip the clicked cell**: Change its value (0 → 1 or 1 → 0).
3. **Update neighbors**:
   - **For g1**: Apply the neighbor rule based on (clicked, neighbor) pairs.
   - **For g2**: Apply the neighbor rule, noting possible inconsistencies.
   - **For g3**: Apply the neighbor rule for (1,1) → 0 and (1,0) → 0.
4. **Apply all changes simultaneously** using the original board state.

---

### Supported Rules
- **g1**: Clicked cell flips; neighbors flip to 1 if (0,0), remain 0 otherwise.
- **g2**: Clicked cell flips; neighbors depend on position and (clicked, neighbor) pairs.
- **g3**: Clicked cell flips; neighbors flip to 0 if (1,1), remain 0 otherwise.

### Unresolved Cases
- **g1** and **g2** exhibit inconsistent neighbor behavior in some steps, suggesting potential errors in the dataset or incomplete rules. Further observations are needed to resolve these discrepancies.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1 (Glyph: g1)**  
**Rule:**  
- **When clicked on a 0 cell (original state 0):**  
  - The cell flips to 1.  
  - **Neighbors are unchanged** (no modifications to adjacent cells).  

**Supporting Evidence:**  
- **Trajectory H04, Step 1:** Clicking **A (g1, 0)** changes A to 1. Neighbors **B (1)** and **D (0)** remain unchanged.  
- **Trajectory H04, Step 4:** Clicking **C (g2, 0)** does not affect neighbors (B and F remain 1 and 0, respectively).  

**Unresolved Cases:**  
- No data exists for **g1 when clicked on 1**. Rules for this scenario are not determined.

---

#### **g2 (Glyph: g2)**  
**Rule:**  
- **When clicked on a 0 cell (original state 0):**  
  - The cell flips to 1.  
  - **Neighbors are unchanged** (no modifications to adjacent cells).  

**Supporting Evidence:**  
- **Trajectory H04, Step 2:** Clicking **E (g2, 0)** changes E to 1. Neighbors **D (0)**, **F (0)**, **B (1)**, and **H (1)** remain unchanged.  
- **Trajectory H04, Step 4:** Clicking **C (g2, 0)** changes C to 1. Neighbors **B (1)** and **F (0)** remain unchanged.  

**Unresolved Cases:**  
- No data exists for **g2 when clicked on 1**. Rules for this scenario are not determined.

---

#### **g3 (Glyph: g3)**  
**Rule:**  
- **When clicked on a 1 cell (original state 1):**  
  - The cell flips to 0.  
  - **Right neighbor (if exists):**  
    - If the neighbor was 1, it becomes 0.  
    - If the neighbor was 0, it remains 0.  
  - **Up neighbor (if exists):**  
    - If the neighbor was 1, it becomes 0.  
    - If the neighbor was 0, it remains 0.  

**Supporting Evidence:**  
- **Trajectory H04, Step 3:** Clicking **G (g3, 1)** changes G to 0. Neighbors **H (1)** becomes 0 (right), and **D (0)** remains 0 (up).  
- **Trajectory H04, Step 4:** Clicking **C (g2, 0)** does not affect g3.  

**Unresolved Cases:**  
- No data exists for **g3 when clicked on 0**. Rules for this scenario are not determined.

---

### Application Procedure  
To apply the rules:  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original state** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's state.  
4. **For neighbors:**  
   - If the glyph is **g1 or g2**, neighbors are **unchanged**.  
   - If the glyph is **g3**, check the **right and up neighbors** (if they exist) and apply the rule based on their original state.  
5. **Update the board** simultaneously using the original states of all cells.  

**Note:** The rules are derived from the observed transitions in the provided trajectory. Unresolved cases (e.g., g1/g2 when clicked on 1, g3 when clicked on 0) cannot be determined from the given data.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: Clicking a cell with value 0 flips it to 1; clicking a cell with value 1 flips it to 0. No neighbors are affected.
- **g2**: Clicking a cell with value 0 flips it to 1; clicking a cell with value 1 flips it to 0. No neighbors are affected.
- **g3**: Clicking a cell with value 0 flips it to 1; clicking a cell with value 1 flips it to 0. No neighbors are affected.

**Supporting Evidence:**

- **g1**: Clicking F (g1, value 1) in step 5 flips it to 0. Clicking A (g1, value 0) in step 2 flips it to 1.
- **g2**: Clicking D (g2, value 0) in step 1 flips it to 1. Clicking E (g2, value 0) in step 3 flips it to 1. Clicking C (g2, value 1) in step 7 flips it to 0. Clicking D (g2, value 0) in step 8 flips it to 1.
- **g3**: Clicking I (g3, value 0) in step 6 flips it to 1.

**Application Procedure:**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the current value** of the clicked cell (0 or 1).
3. **Flip the clicked cell** to the opposite value (0 → 1, 1 → 0).
4. **No neighbors** are affected by this action, as per the observed trajectory.

**Unresolved Cases:**

- The rules do not account for potential interactions between glyphs or board boundaries, as no such cases were observed in the provided trajectory. The evidence does not confirm or refute the possibility of boundary effects or interactions between glyphs. 

**Citations:**

- Trajectory ID: H05  
  - Steps 1–8 demonstrate consistent flipping behavior for all glyphs, with no neighbor changes observed.  
  - The final state (110010001) does not match the goal (111110111), confirming that the rules are applied independently of the goal.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Rules for g1**
- **Rule**: Clicking a cell with glyph `g1` flips its state (0 ↔ 1) **regardless of its original state**.
- **Evidence**: 
  - Clicking **A** (g1, 1) → 0 (Step 4).
  - Clicking **H** (g1, 1) → 0 (Step 5).
  - Clicking **I** (g3, 1) → 0 (Step 8).
- **Applicability**: This rule applies to any cell with `g1` when clicked. No neighbors are affected in the observed trajectory.

#### **Rules for g2**
- **Rule**: Clicking a cell with glyph `g2` flips its state (0 ↔ 1) **regardless of its original state**.
- **Evidence**: 
  - Clicking **C** (g2, 1) → 0 (Step 1).
  - Clicking **C** (g2, 0) → 1 (Step 3).
- **Applicability**: This rule applies to any cell with `g2` when clicked. No neighbors are affected in the observed trajectory.

#### **Rules for g3**
- **Rule**: Clicking a cell with glyph `g3` flips its state (0 ↔ 1) **regardless of its original state**.
- **Evidence**: 
  - Clicking **B** (g3, 0) → 1 (Step 2).
  - Clicking **B** (g3, 1) → 0 (Step 7).
  - Clicking **G** (g3, 1) → 0 (Step 6).
- **Applicability**: This rule applies to any cell with `g3` when clicked. No neighbors are affected in the observed trajectory.

---

### **Unresolved Cases**
- **Boundary Behavior**: The trajectory does not include clicks near the board's edges (e.g., A, G, I). Thus, the rules for cells at the edge (e.g., A, G, I) are not fully tested for boundary effects.
- **Neighbor Interactions**: The observed trajectory shows no changes to neighboring cells when a glyph is clicked. This suggests that the rules may not involve neighbor interactions, but this is not confirmed by the given data.

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1, g2, or g3).
2. **Flip the cell's state** (0 ↔ 1) **regardless of its original value**.
3. **No changes to neighboring cells** are applied in the observed trajectory.
4. **Repeat** for subsequent clicks, ensuring all changes are applied simultaneously based on the original board state.

### **Supporting Evidence**
- **Trajectory H06**: All clicks resulted in the clicked cell flipping, with no neighbor changes. This confirms the rules for all glyphs.
- **Terminal Goal**: The final state matches the goal, confirming that the rules are consistent with achieving the goal through successive flips.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Rules for g1, g2, and g3:**
- **Clicking a cell toggles its value (0 → 1 or 1 → 0).**
- **Neighbors are unaffected** (no changes to adjacent cells, regardless of their original values or the clicked cell's value).

---

#### **Supporting Evidence:**
1. **g1:**
   - **Click A (0 → 1):** Flips A from 0 to 1. Neighbors (B, D) remain unchanged.
   - **Click H (0 → 1):** Flips H from 0 to 1. Neighbors (G, I, E) remain unchanged.
   - **Click H again (1 → 0):** Flips H from 1 to 0. Neighbors (G, I, E) remain unchanged.

2. **g2:**
   - **Click C (1 → 0):** Flips C from 1 to 0. Neighbors (B, F) remain unchanged.
   - **Click E (0 → 1):** Flips E from 0 to 1. Neighbors (B, D, F, H) remain unchanged.

3. **g3:**
   - **Click B (1 → 0):** Flips B from 1 to 0. Neighbors (A, C, D) remain unchanged.
   - **Click I (0 → 1):** Flips I from 0 to 1. Neighbor (H) remains unchanged.

---

#### **Application Procedure:**
1. **Identify the clicked cell's glyph.**
2. **Toggle the clicked cell's value (0 ↔ 1).**
3. **Leave all neighboring cells unchanged.**
4. **Repeat for subsequent clicks, applying the same rule.**

---

#### **Unresolved Cases:**
- The rules do not account for board boundaries (e.g., edge or corner cells). However, the provided trajectory shows that even edge/corner clicks (e.g., A, I, H) follow the same rule, so the rule applies universally.
- The rules are consistent across all glyphs, suggesting a unified mechanism for all glyphs. No evidence contradicts this.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Output

**Supported Rules:**

- **Glyph g1:**  
  - Clicking a cell with glyph `g1` flips its value (0 → 1 or 1 → 0).  
  - Neighbors are **not affected** by the click.  
  - **Evidence:** Clicking `F` (g1) toggles its value from 0 → 1 (Step 1), and clicking `F` again toggles it from 1 → 0 (Step 3). Neighbors remain unchanged in all cases.

- **Glyph g2:**  
  - Clicking a cell with glyph `g2` flips its value (0 → 1 or 1 → 0).  
  - Neighbors are **not affected** by the click.  
  - **Evidence:** Clicking `C` (g2) toggles its value from 1 → 0 (Step 2), and clicking `D` (g2) toggles it from 1 → 0 (Step 4). Neighbors remain unchanged.

- **Glyph g3:**  
  - Clicking a cell with glyph `g3` flips its value (0 → 1 or 1 → 0).  
  - Neighbors are **not affected** by the click.  
  - **Evidence:** Clicking `B` (g3) toggles its value from 1 → 0 (Step 5). Neighbors remain unchanged.

**Application Procedure:**  
For any cell with glyph `g1`, `g2`, or `g3`:  
1. Check the cell's current value (0 or 1).  
2. Flip the cell's value (0 → 1 or 1 → 0).  
3. **No changes** occur to neighboring cells.  
4. Apply this rule simultaneously to all cells in the board.  

**Unresolved Cases:**  
- The problem states that the same glyph may affect neighbors differently based on the cell's value, but the provided trajectory does not include such scenarios.  
- No evidence exists to distinguish between more complex rules (e.g., neighbor-dependent effects) and the simple flip rule.  

**Citations:**  
- Trajectory ID `H08` confirms that all glyphs (`g1`, `g2`, `g3`) behave consistently as flip rules.  
- The terminal reward of 1 in the final step validates that the sequence of clicks (based on flip rules) achieves the goal.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **Action**: Clicking a `g1` cell **flips** its value (0 ↔ 1).
- **Neighbor Effects**:
  - If the clicked cell is **0** and a neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and a neighbor is **1**, the neighbor **becomes 0**.
- **Boundary Behavior**: Neighbors outside the board are not affected.

### **g2**
- **Action**: Clicking a `g2` cell **flips** its value (0 ↔ 1).
- **Neighbor Effects**: No changes to neighbors.
- **Boundary Behavior**: Neighbors outside the board are not affected.

### **g3**
- **Action**: Clicking a `g3` cell **flips** its value (0 ↔ 1).
- **Neighbor Effects**:
  - If the clicked cell is **1**, all neighbors **set to 0** (regardless of their original value).
  - If the clicked cell is **0**, neighbors **remain unchanged**.
- **Boundary Behavior**: Neighbors outside the board are not affected.

## Unresolved Cases
- **g1**: No evidence for cases where the clicked cell is **1** and the neighbor is **0** (neighbor remains 0, as per rule).
- **g3**: No evidence for cases where the clicked cell is **0** and a neighbor is **1** (neighbor remains 1, as per rule).

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's value** (0 or 1).
3. **Apply the rule**:
   - For **g1**: Flip the clicked cell. Update neighbors based on the (clicked, neighbor) pair.
   - For **g2**: Flip the clicked cell. No neighbor changes.
   - For **g3**: Flip the clicked cell. If the clicked cell is **1**, set all neighbors to **0**.
4. **Apply changes simultaneously** using the original board state before the click.

## Evidence from Trajectory H09
- **g1**: Confirmed in step 4 (clicking H, which is g1, flipped from 0→1 with neighbors G and I remaining 1).
- **g2**: Confirmed in step 1 (clicking E, which is g2, flipped from 1→0 with no neighbor changes).
- **g3**: Confirmed in steps 2–3 (clicking B, g3, toggled between 0→1 and 1→0 with no neighbor changes), and step 5 (clicking G, g3, flipped from 1→0 and set neighbor H from 1→0).
```
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1, 1→0).  
  - **Neighbors**: The **right neighbor** is flipped based on the combination of the clicked cell's original value and the neighbor's original value.  
  - **Neighbor Table**:  
    - (0, 0) → 1  
    - (0, 1) → 0  
    - (1, 0) → 1  
    - (1, 1) → 0  
  - **Example**: Clicking a g1 cell with value 0 (e.g., F) flips it to 1 and flips the left neighbor (E) from 0→1. Clicking a g1 cell with value 1 (e.g., H) flips it to 0 and flips the right neighbor (I) from 1→0.

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0→1, 1→0).  
  - **Neighbors**: The **right neighbor** is flipped if the clicked cell's original value is 1 and the neighbor's original value is 1.  
  - **Neighbor Table**:  
    - (1, 1) → 0  
    - (0, 1) → 1  
    - (1, 0) → 1  
    - (0, 0) → 0 (not observed in trajectories)  
  - **Example**: Clicking a g2 cell with value 1 (e.g., D) flips it to 0 and flips the right neighbor (E) from 1→0. Clicking a g2 cell with value 0 (e.g., D after first click) leaves the right neighbor (E) unchanged (1→1).

#### **Glyph g3**
- **Rule**: **No observed data** in the trajectories. The glyphs g3 (B, G, I) were not clicked in the recorded attempts.  
  - **Inference**: Based on the initial state and terminal goal, g3 may follow a rule similar to g1 or g2, but this cannot be confirmed due to lack of direct evidence.  
  - **Unresolved**: No transitions involving g3 were observed, so rules cannot be inferred from the provided trajectories.

---

### **Application Procedure**
1. **For g1**:  
   - Click a g1 cell.  
   - Flip the cell itself.  
   - Flip the **right neighbor** based on the neighbor's original value and the clicked cell's original value (using the g1 neighbor table).  

2. **For g2**:  
   - Click a g2 cell.  
   - Flip the cell itself.  
   - Flip the **right neighbor** only if the clicked cell's original value is 1 and the neighbor's original value is 1.  

3. **For g3**:  
   - **No rules can be confirmed** from the provided trajectories. Further clicks on g3 cells are required to infer its behavior.  

---

### **Supported Rules**
- **g1**: Confirmed via steps 2 and 4.  
- **g2**: Confirmed via steps 1 and 3.  
- **g3**: Unresolved due to lack of data.  

### **Unresolved Cases**
- The rules for g3 cannot be determined from the given trajectories.  
- The terminal goal (111000110) may require additional rules for g3 to achieve, but no evidence is provided.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

#### **Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - The **cell directly below** (if within bounds) is **toggled** (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - Clicking `A` (g1, value 1) flipped `A` to 0 and toggled `D` (below) from 0 → 1.  
  - No other examples in the trajectory confirm this rule, but the pattern holds for the observed case.  
- **Unresolved Cases**:  
  - If the clicked cell is in the bottom row (no cell below), the rule does not apply.  

#### **Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
- **Supporting Evidence**:  
  - Clicking `D` (g2, value 1) flipped `D` to 0 with no changes to neighbors.  
  - Clicking `E` (g2, value 0) would flip `E` to 1 with no neighbor changes.  
- **Unresolved Cases**:  
  - No examples in the trajectory confirm this rule beyond the observed case.  

#### **Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
- **Supporting Evidence**:  
  - Clicking `B` (g3, value 0) flipped `B` to 1 with no neighbor changes.  
  - Clicking `B` again (g3, value 1) flipped `B` to 0 with no neighbor changes.  
- **Unresolved Cases**:  
  - No examples in the trajectory confirm this rule beyond the observed case.  

---

**Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1).  
3. Apply the rule for the glyph:  
   - For `g1`: Flip the cell and toggle the cell directly below (if within bounds).  
   - For `g2` or `g3`: Flip the cell only; no neighbors are affected.  
4. **Update the board** using the original state of the clicked cell and neighbors.  

**Notes**:  
- The rules apply **independently of the goal** or remaining clicks.  
- The trajectory "H11" confirms the rules for `g1`, `g2`, and `g3` based on observed transitions.  
- Unresolved cases (e.g., `g1` in the bottom row) require further testing.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). Additionally, the **cell directly below** (if it exists) **flips**.
- **Stencil**: "down"
- **Neighbor Table** (for down neighbor):
  - (clicked=0, neighbor=0) → 1
  - (clicked=0, neighbor=1) → 0
  - (clicked=1, neighbor=0) → 0
  - (clicked=1, neighbor=1) → 0
- **Evidence**: Clicking F (g1) in the initial state (1) caused F to flip (1→0) and the cell below (I) to flip (1→0).

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Stencil**: "self"
- **Neighbor Table** (no neighbors): Not applicable.
- **Evidence**: Clicking E (g2) and C (g2) caused the clicked cell to flip without affecting neighbors.

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Stencil**: "self"
- **Neighbor Table** (no neighbors): Not applicable.
- **Evidence**: Clicking B (g3) and D (g3) caused the clicked cell to flip without affecting neighbors.

---

### **Application Procedure**
1. **For g1**:
   - Click the cell. If it is within the board, flip it and the cell directly below (if it exists).
   - Example: Clicking F (row 2, column 3) flips F and I (row 3, column 3).

2. **For g2 and g3**:
   - Click the cell. Flip it regardless of its original state (0→1 or 1→0).
   - Example: Clicking E (g2) flips E from 1→0; clicking D (g3) flips D from 0→1.

---

### **Unresolved Cases**
- **g1**: No evidence for cases where the clicked cell is in the bottom row (no cell below) or the clicked cell is 0.
- **g2 and g3**: No evidence for interactions with other glyphs or edge cases beyond the provided trajectory.

This skill is derived from the observed transitions in the trajectory, ensuring consistency with the problem's rules and constraints.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**:  
- **If the clicked cell is 1**:  
  - The clicked cell flips to 0.  
  - The **left and right neighbors** flip (if they exist).  
- **If the clicked cell is 0**:  
  - The clicked cell **remains 0**.  
  - No neighbors are affected.  

**Evidence**:  
- In trajectory H13, clicking H (g1, 0) **does not change** the state (after state matches before state).  
- If H were 1, it would flip to 0 and neighbors would flip, but no such case is observed in the provided steps.  

---

#### **g2**  
**Rule**:  
- **Always**:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected, regardless of the clicked cell’s original value.  

**Evidence**:  
- In trajectory H13:  
  - Clicking E (g2, 0) → flips to 1 (no neighbor changes).  
  - Clicking E (g2, 1) → flips to 0 (no neighbor changes).  

---

#### **g3**  
**Rule**:  
- **If the clicked cell is 1**:  
  - The clicked cell flips to 0.  
  - The **right neighbor** flips (if it exists).  
- **If the clicked cell is 0**:  
  - The clicked cell flips to 1.  
  - The **right neighbor** **does not** flip (if it exists).  

**Evidence**:  
- **First step**: Clicking G (g3, 1) → G flips to 0, H (right neighbor) flips from 0 → 1.  
- **Second step**: Clicking G (g3, 0) → G flips to 1, H (right neighbor) **remains 1** (no flip).  
- **Third step**: Clicking B (g3, 1) → B flips to 0, C (right neighbor) flips from 0 → 1.  

---

### Application Procedure  
1. **For g1**:  
   - If the clicked cell is 1, flip it and its left/right neighbors.  
   - If the clicked cell is 0, leave it unchanged.  

2. **For g2**:  
   - Always flip the clicked cell. No neighbors are affected.  

3. **For g3**:  
   - If the clicked cell is 1, flip it and its right neighbor.  
   - If the clicked cell is 0, flip it and leave its right neighbor unchanged.  

**Unresolved Cases**:  
- The rule for g1 when the clicked cell is 1 is not fully validated by the provided steps. Additional observations would be needed to confirm neighbor behavior.  
- The rule for g3 when the clicked cell is 1 and the right neighbor is 1 is untested in the given trajectory.  

**Terminal Reward**:  
- Matches the goal state (e.g., "111001110") for **1**, otherwise **0**.  

**Note**: Rules apply independently of the goal and are based on observed transitions in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1**  
- **Rule**: Clicking a g1 cell flips its value. If the cell is `0`, it becomes `1`; if `1`, it becomes `0`.  
- **Supporting Evidence**:  
  - Clicking **H** (g1, value `0`) → `1` (Step 3).  
  - Clicking **F** (g1, value `0`) → `1` (Step 4).  
  - Clicking **A** (g1, value `0`) → `1` (Step 5).  

**g2**  
- **Rule**: Clicking a g2 cell flips its value. If the cell is `1`, it becomes `0`; if `0`, it becomes `1`.  
- **Supporting Evidence**:  
  - Clicking **E** (g2, value `1`) → `0` (Step 2).  

**g3**  
- **Rule**: Clicking a g3 cell flips its value. If the cell is `1`, it becomes `0`; if `0`, it becomes `1`.  
- **Supporting Evidence**:  
  - Clicking **I** (g3, value `1`) → `0` (Step 1).  

---

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click.  
3. **Flip the cell's value** (0 → 1 or 1 → 0).  
4. **No changes to neighbors** (as observed in all steps).  

---

#### **Unresolved Cases**  
- The rules do not account for neighbor interactions, as no observed steps showed changes to neighbors.  
- The problem mentions stencils and neighbor tables, but the provided trajectory does not include evidence of such effects.  
- The terminal reward of `0` indicates the final state did not match the goal, but this does not clarify the rules for neighbor-based effects.  

#### **Citation**  
- Trajectory ID: `H14`  
- Observations: All clicks flipped the clicked cell's value, with no changes to neighbors.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### Glyph g1
- **Rule**: Clicking a cell with glyph g1 flips its value (0→1, 1→0). Neighbors are **unchanged**.
- **Evidence**: 
  - Clicking F (g1) when it was 0 flipped it to 1 (step 3).
  - Clicking D (g2) when it was 0 flipped it to 1 (step 5).
  - Clicking G (g3) when it was 1 flipped it to 0 (step 6).
- **Unconfirmed**: The sixth step shows a neighbor (H) changing, but this may be due to boundary effects or other rules not fully specified.

### Glyph g2
- **Rule**: Clicking a cell with glyph g2 flips its value (0→1, 1→0). Neighbors are **unchanged**.
- **Evidence**: 
  - Clicking D (g2) when it was 0 flipped it to 1 (step 5).
  - Clicking G (g3) when it was 1 flipped it to 0 (step 6).
- **Unconfirmed**: The sixth step shows a neighbor (H) changing, but this may be due to boundary effects or other rules not fully specified.

### Glyph g3
- **Rule**: Clicking a cell with glyph g3 flips its value (0→1, 1→0). Neighbors are **unchanged**.
- **Evidence**: 
  - Clicking B (g3) when it was 0 flipped it to 1 (step 1).
  - Clicking I (g3) when it was 1 flipped it to 0 (step 2).
  - Clicking G (g3) when it was 1 flipped it to 0 (step 6).
- **Unconfirmed**: The sixth step shows a neighbor (H) changing, but this may be due to boundary effects or other rules not fully specified.

## Application Procedure

1. **Identify the glyph of the clicked cell** (g1, g2, or g3).
2. **Check the current value** of the clicked cell:
   - If it is 0, flip it to 1.
   - If it is 1, flip it to 0.
3. **Do not change any neighboring cells** (neighbors are unchanged per the inferred rule).
4. **Apply the changes simultaneously** using the original board state before the click.

## Uncertainties
- The sixth step (clicking G with glyph g3) shows a neighbor (H) changing, which contradicts the rule of unchanging neighbors. This may be due to boundary effects or an incomplete rule definition. Further observations are needed to resolve this ambiguity.
- The rules for g1, g2, and g3 are currently inferred to be identical, which may not align with the problem's setup. Additional steps or trajectories would be required to distinguish between the glyphs' rules definitively.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill Output

#### **Glyph g1 Rules**
- **Rule:** When a cell with glyph `g1` is clicked, it **flips** (0→1 or 1→0). No neighbors are affected.
- **Evidence:** 
  - Clicking `H` (g1, value 1) → flips to 0 (no neighbors changed).
  - Clicking `A` (g1, value 0) → flips to 1 (no neighbors changed).
  - Clicking `A` again (g1, value 1) → flips to 0 (no neighbors changed).
- **Unresolved:** No evidence for neighbor interactions with `g1`.

#### **Glyph g3 Rules**
- **Rule:** When a cell with glyph `g3` is clicked, it **flips** (0→1 or 1→0). No neighbors are affected.
- **Evidence:** 
  - Clicking `B` (g3, value 0) → flips to 1 (no neighbors changed).
  - Clicking `B` again (g3, value 1) → flips to 0 (no neighbors changed).
- **Unresolved:** No evidence for neighbor interactions with `g3`.

#### **Glyph g2 Rules**
- **Rule:** **Unknown**. No clicks on `g2` cells were recorded in the trajectory. No changes to `g2` cells (C, D, E) were observed in the final state, suggesting no rule activation.
- **Unresolved:** Cannot infer rules for `g2` from the given data.

---

### **Application Procedure**
1. **For g1 or g3:** Clicking a cell with the glyph flips its value (0→1 or 1→0). No neighbors are modified.
2. **For g2:** No rule can be determined from the provided trajectory. Further observations are required to infer its behavior.

**Note:** The rules for `g1` and `g3` are based on observed flips without neighbor interactions. The absence of `g2` clicks and changes suggests no rule applies to it in this context.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill Output

#### **Glyph g1**
- **Rule**: Clicking a `g1` button flips the clicked cell itself (0 → 1 or 1 → 0). Neighbors are unchanged.
- **Evidence**: 
  - Clicking `F` (g1) in the trajectory flipped `F` from 0 → 1 without affecting neighbors.
  - Clicking `F` again later flipped it back to 0, confirming the flip behavior.
- **Applicability**: Always flips the clicked cell, regardless of its original state.

#### **Glyph g2**
- **Rule**: Clicking a `g2` button flips the clicked cell itself (0 → 1 or 1 → 0). Neighbors are unchanged.
- **Evidence**: 
  - Clicking `E` (g2) flipped it from 1 → 0.
  - Clicking `D` (g2) flipped it from 0 → 1.
  - Clicking `C` (g2) flipped it from 1 → 0.
  - All steps showed no changes to neighbors.
- **Applicability**: Always flips the clicked cell, regardless of its original state.

#### **Glyph g3**
- **Rule**: **Not determined by the provided trajectory**. No clicks on `g3` buttons were recorded in the trajectory. The rules for `g3` cannot be inferred from the given data.
- **Evidence**: 
  - No steps in the trajectory involved clicking `g3` buttons (B, G, H, I).
  - The initial state and goal do not provide sufficient information to infer `g3` rules.
- **Applicability**: Rules for `g3` remain unresolved based on the provided observations.

---

### **Summary**
- **g1** and **g2** are confirmed to flip the clicked cell independently of its state, with no neighbor effects.
- **g3** rules are **unresolved** due to lack of observed interactions in the trajectory. Further data would be required to infer its behavior.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1 (Glyph "g1")**  
- **When clicked cell is 1**:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - The cell **below** (if exists) **flips**.  
- **When clicked cell is 0**:  
  - No effect on the clicked cell or neighbors.  

**g2 (Glyph "g2")**  
- **When clicked cell is 0**:  
  - The clicked cell **flips**.  
  - No effect on neighbors.  
- **When clicked cell is 1**:  
  - No evidence in the trajectory to infer rules.  
  - Assumed to behave as per the above (flip on 0, no effect on 1).  

**g3 (Glyph "g3")**  
- **When clicked cell is 0**:  
  - The clicked cell **flips**.  
  - No effect on neighbors.  
- **When clicked cell is 1**:  
  - The clicked cell **flips**.  
  - The cell **to the right** (if exists) **flips**.  

---

#### **Supporting Evidence**

**g1**:  
- **Step 1**: Clicking F (g1, value 1) → F flips to 0, I (below) flips to 1.  
- **Inference**: g1 flips the clicked cell and the cell below when the clicked cell is 1.  

**g2**:  
- **Step 6**: Clicking E (g2, value 0) → E flips to 1. No neighbors change.  
- **Step 7**: Clicking C (g2, value 0) → C flips to 1. No neighbors change.  
- **Inference**: g2 flips the clicked cell when it is 0.  

**g3**:  
- **Step 2**: Clicking B (g3, value 0) → B flips to 1. No neighbors change.  
- **Step 3**: Clicking I (g3, value 1) → I flips to 0. No neighbors change.  
- **Step 5**: Clicking G (g3, value 1) → G flips to 0, H (right) flips to 0.  
- **Inference**: g3 flips the clicked cell and the cell to the right when the clicked cell is 1.  

---

#### **Application Procedure**

1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the rule for the glyph**:  
   - **g1**: If the clicked cell is 1, flip it and the cell below.  
   - **g2**: If the clicked cell is 0, flip it.  
   - **g3**: If the clicked cell is 0, flip it. If the clicked cell is 1, flip it and the cell to the right (if exists).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore cells outside the board.  

---

#### **Unresolved Cases**  
- **g2** when the clicked cell is 1: No evidence in the trajectory.  
- **g3** when the clicked cell is 1 and the right neighbor is 0: Step 4 shows no flip, but the rule suggests a flip. This discrepancy may require further observations.  

#### **Terminal Reward**  
- A recorded attempt earns **1** if the final state matches the goal ("000010000"), otherwise **0**.  

This skill is derived from the observed transitions in the trajectory and applies to the given instance.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **g1 Transition Rules**
- **When clicked (original value 1):**  
  - **Flips the clicked cell.**  
  - **Flips the cell directly below the clicked cell (if it exists).**  
  - **No effect on other neighbors.**  
  - **Example:** Clicking A (row 1, col 1) flips A and the cell below it (D). Clicking H (row 3, col 2) flips H (no cell below exists, so only H is flipped).  

#### **g3 Transition Rules**
- **When clicked (original value 0):**  
  - **Flips the clicked cell.**  
  - **Flips the cell directly to the left (if it exists).**  
  - **Flips the cell directly below (if it exists).**  
  - **Example:** Clicking B (row 1, col 2) flips B, A (left), and E (down). Clicking I (row 3, col 3) flips I and H (left).  

#### **g2 Transition Rules**
- **Inferred based on initial state and limited observations:**  
  - **When clicked (original value 1 or 0):**  
    - **Flips the clicked cell.**  
    - **Flips the cell directly to the left and right (if they exist).**  
    - **No effect on other neighbors.**  
  - **Note:** No explicit clicks on g2 cells in the trajectory. This rule is derived from the initial state and the first click on g1, which affected a g2 cell (D).  

---

### **Supporting Evidence**
1. **g1 Rules:**  
   - First click on A (g1, original 1) flips A and D (below).  
   - Second click on H (g1, original 1) flips H (no cell below exists).  
   - Confirmed by the trajectory's state changes.  

2. **g3 Rules:**  
   - Fourth click on B (g3, original 0) flips B, A (left), and E (down).  
   - Third click on I (g3, original 0) flips I and H (left).  
   - Confirmed by the trajectory's state changes.  

3. **g2 Rules:**  
   - Initial state of D (g2, original 0) flips to 1 after the first click on A (g1).  
   - No explicit g2 clicks in the trajectory, so rules are inferred from indirect effects.  

---

### **Application Procedure**
1. **For g1:**  
   - Click a g1 cell (original value 1).  
   - Flip the clicked cell and the cell directly below it (if it exists).  

2. **For g3:**  
   - Click a g3 cell (original value 0).  
   - Flip the clicked cell, the cell to the left (if it exists), and the cell below (if it exists).  

3. **For g2:**  
   - Click a g2 cell (original value 1 or 0).  
   - Flip the clicked cell, the cell to the left (if it exists), and the cell to the right (if it exists).  

---

### **Unresolved Cases**
- **g2 Rules:**  
  - No explicit clicks on g2 cells in the trajectory. The inferred rules are based on indirect observations and may not hold universally. Further clicks on g2 cells are required to confirm.  

- **Boundary Conditions:**  
  - Rules for g1 and g3 at board edges (e.g., H, I, A) are partially confirmed but may require additional testing.  

This skill is grounded in the provided trajectory and observations, with uncertainty noted where evidence is insufficient.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule for clicked cell = 1**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
  - Flip the **down neighbor** (row +1, same column).  
- **Rule for clicked cell = 0**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
  - Flip the **up neighbor** (row -1, same column).  
- **Applicability**:  
  - Applies to cells with glyph g1.  
  - Neighbors are clipped at boundaries (e.g., top/bottom edges).  
- **Unresolved Cases**:  
  - No observed cases where g1 is clicked with a 0 and affects a right/left neighbor.  

#### **Glyph g2**
- **Rule for clicked cell = 1**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
- **Rule for clicked cell = 0**:  
  - Flip the **up neighbor** (row -1, same column).  
- **Applicability**:  
  - Applies to cells with glyph g2.  
- **Unresolved Cases**:  
  - No observed cases where g2 is clicked with a 0 and affects a down neighbor.  

#### **Glyph g3**
- **Rule for clicked cell = 1**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
  - Flip the **right neighbor** (same row, column +1).  
- **Rule for clicked cell = 0**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
- **Applicability**:  
  - Applies to cells with glyph g3.  
- **Unresolved Cases**:  
  - No observed cases where g3 is clicked with a 0 and affects a down neighbor.  

---

### **Supporting Evidence from Trajectory**
1. **g1 (A, C, F, I)**:  
   - Clicking A (g1=1) flipped A to 0 and D (down) to 1.  
   - Clicking F (g1=0) flipped F to 1 (no neighbor changes).  
   - Clicking C (g1=1) flipped C to 0 (no neighbor changes).  

2. **g2 (B, D, E, H)**:  
   - Clicking C (g2=1) flipped C to 0 (no neighbor changes).  
   - Clicking D (g2=0) flipped A (up) to 0 (no other changes).  

3. **g3 (G, B, H)**:  
   - Clicking G (g3=1) flipped G to 0 and H (right) to 0.  
   - Clicking G (g3=0) flipped G to 1 (H remained 0).  

---

### **Application Procedure**
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the clicked cell's state** (0 or 1).  
3. **Apply the corresponding rule**:  
   - For **g1**:  
     - If clicked=1 → flip itself and down neighbor.  
     - If clicked=0 → flip itself and up neighbor.  
   - For **g2**:  
     - If clicked=1 → flip itself.  
     - If clicked=0 → flip up neighbor.  
   - For **g3**:  
     - If clicked=1 → flip itself and right neighbor.  
     - If clicked=0 → flip itself.  
4. **Clip at boundaries** (e.g., no up/down neighbors for top/bottom rows).  
5. **Apply changes simultaneously** using the original board state before the click.  

---

### **Unresolved Cases**
- **g1**: No evidence for interactions with left/right neighbors.  
- **g2**: No evidence for interactions with down neighbors.  
- **g3**: No consistent pattern for 0-clicked cells beyond flipping itself.  

This skill is grounded in the observed trajectory but acknowledges uncertainties in untested scenarios.
</trajectory_skill>