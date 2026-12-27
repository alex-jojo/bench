<trajectory_skill id="H01">


### Skill Output

#### **Glyph g1**  
**Rule**: When the clicked cell is **1**, it flips (0→1 or 1→0), and its **up** and **right** neighbors flip.  
**Supporting Evidence**:  
- **Step 2**: Clicking **G** (g1, value 1) caused **G** (1→0), **D** (0→1), and **H** (1→0) to flip.  
- **Application**: For g1, clicking a 1 flips the cell and its up/down and right neighbors.  

---

#### **Glyph g2**  
**Rule**: When the clicked cell is **0 or 1**, it flips, and its **left** neighbor flips.  
**Supporting Evidence**:  
- **Step 1**: Clicking **C** (g2, value 1) caused **C** (1→0) and **B** (0→1) to flip.  
- **Step 4**: Clicking **C** (g2, value 0) caused **C** (0→1) and **B** (1→0) to flip.  
- **Step 6**: Clicking **A** (g2, value 1) caused **A** (1→0) to flip (no left neighbor).  
**Application**: For g2, clicking any value flips the cell and its left neighbor.  

---

#### **Glyph g3**  
**Rule**: When the clicked cell is **0**, it flips; when it is **1**, no change occurs.  
**Supporting Evidence**:  
- **Step 3**: Clicking **D** (g3, value 1) had no effect.  
- **Step 5**: Clicking **B** (g3, value 0) caused **B** (0→1) to flip.  
**Application**: For g3, clicking a 0 flips the cell; clicking a 1 has no effect.  

---

### **Unresolved Cases**  
- **g3** behavior for 1 is untested in other scenarios (e.g., clicking a g3 cell with value 1 in a different board configuration).  
- **g1** rules for edge cases (e.g., clicking a cell with no up or right neighbors) require further validation.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1/g2/g3).  
2. **Check the clicked cell's value** (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**: Flip the cell and its up/right neighbors if the cell is 1.  
   - **g2**: Flip the cell and its left neighbor regardless of the cell's value.  
   - **g3**: Flip the cell only if it is 0; no change if it is 1.  
4. **Simultaneously apply changes** using the original board state (before the click).  

This skill is derived from the observed trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Output

The transition rules for the glyphs are inferred based on the observed transitions in trajectory H02. The rules apply to all cells of the same glyph, regardless of their position or state, and are determined by the effects observed during clicks.

---

#### **Glyph g1**
- **Rule**: When a g1 cell is clicked, it flips itself and its **right neighbor**.
- **Applicability**: This rule applies to all g1 cells. For example:
  - Clicking **G** (row 3, column 1) flips **G** and its right neighbor **H**.
  - Clicking **E** (row 2, column 2) flips **E** and its right neighbor **F**.
- **Unresolved Cases**: The effect of clicking g1 cells in the middle of the board (e.g., **E**) is less clear due to conflicting observations (e.g., step 5 of H02, where clicking E also affected **I**, which is not a direct neighbor). Further evidence is needed to confirm the exact stencil for g1.

---

#### **Glyph g2**
- **Rule**: When a g2 cell is clicked, it flips itself and its **left neighbor**.
- **Applicability**: This rule applies to all g2 cells. For example:
  - Clicking **C** (row 1, column 3) flips **C** and its left neighbor **B**.
  - Clicking **A** (row 1, column 1) flips **A** only (no left neighbor).
- **Unresolved Cases**: The rule assumes that g2 cells always flip their left neighbor, but the effect of g2 cells in the middle of the board (e.g., **C**) is consistent with the observed transitions.

---

#### **Glyph g3**
- **Rule**: When a g3 cell is clicked, it flips itself and its **down neighbor**.
- **Applicability**: This rule applies to all g3 cells. For example:
  - Clicking **B** (row 1, column 2) flips **B** and its down neighbor **E**.
  - Clicking **D** (row 2, column 1) flips **D** and its down neighbor **G**.
- **Unresolved Cases**: The rule assumes that g3 cells always flip their down neighbor, but the effect of g3 cells in the middle of the board (e.g., **B**) is supported by the observed transitions.

---

### Supporting Evidence
- **g1**: Confirmed in steps 2 (G→H), 6 (I→I), and 5 (E→F). Uncertainty in step 5 due to the unexpected effect on **I**.
- **g2**: Confirmed in steps 1 (C→B), 7 (A→A). No conflicting evidence.
- **g3**: Confirmed in steps 3 (B→E), 4 (D→G). No conflicting evidence.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Determine the cell's state** (0 or 1) before the click.
3. **Apply the rule**:
   - **g1**: Flip the cell and its right neighbor.
   - **g2**: Flip the cell and its left neighbor.
   - **g3**: Flip the cell and its down neighbor.
4. **Simultaneously update** all affected cells using the original board state before the click.
5. **Clip at boundaries** and ignore cells outside the grid.

---

### Uncertainties
- The rule for **g1** may not fully account for all cases, particularly when clicking cells that are not directly adjacent to the right neighbor (e.g., **E** in step 5). Further observations are needed to resolve this ambiguity.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**:  
- **When clicked is 0**: Flip the clicked cell to 1. No neighbors are affected.  
- **When clicked is 1**: Flip the clicked cell to 0. Affect the **right** and **down** neighbors.  
  - For the **right neighbor**:  
    - If the neighbor is 0 → becomes 1.  
    - If the neighbor is 1 → becomes 0.  
  - For the **down neighbor**:  
    - If the neighbor is 0 → becomes 1.  
    - If the neighbor is 1 → remains 1.  

**Evidence**:  
- **Step 2 (click E, g1, 1)**: E (1 → 0), F (1 → 0), H (0 → 1). This matches the rule for right (F) and down (H) neighbors.  
- **Step 3 (click G, g1, 0)**: G (0 → 1). No neighbors affected, confirming the rule for 0.  

---

#### **g2**  
**Rule**:  
- **When clicked is 0**: Flip the clicked cell to 1. No neighbors are affected.  
- **When clicked is 1**: **Unknown** (no observed data).  

**Evidence**:  
- **Step 4 (click H, g2, 0)**: H (0 → 1). No neighbors affected, confirming the rule for 0.  

---

#### **g3**  
**Rule**:  
- **When clicked is 0 or 1**: Flip the clicked cell. No neighbors are affected.  

**Evidence**:  
- **Step 1 (click B, g3, 1)**: B (1 → 0). No neighbors affected.  
- **Step 5 (click F, g3, 0)**: F (0 → 1). No neighbors affected.  

---

### Application Procedure  
1. **For g1**:  
   - If the clicked cell is 0, flip it to 1.  
   - If the clicked cell is 1, flip it to 0 and update the **right** and **down** neighbors as per the rules above.  

2. **For g2**:  
   - If the clicked cell is 0, flip it to 1.  
   - If the clicked cell is 1, **no rule is determined** from the given data.  

3. **For g3**:  
   - Flip the clicked cell regardless of its original value. No neighbors are affected.  

### Unresolved Cases  
- **g2 when clicked is 1**: No data to infer the rule.  
- **g1 when clicked is 1 and neighbors are 1**: Observed in Step 2 (F → 0), but no general rule for all cases.  

This skill is grounded in the observed trajectories and adheres to the problem constraints.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: Clicking a cell with value `0` flips it to `1`, and clicking a cell with value `1` flips it to `0`. No neighbors are affected.
- **g2**: Clicking a cell with value `0` flips it to `1`, and clicking a cell with value `1` flips it to `0`. No neighbors are affected.
- **g3**: Clicking a cell with value `0` flips it to `1`, and clicking a cell with value `1` flips it to `0`. No neighbors are affected.

**Supporting Evidence:**

- **g1**: Clicking cell E (g1, value 0) flipped it to 1 (Step 3).
- **g2**: Clicking cell C (g2, value 0) flipped it to 1 (Step 2), and clicking cell H (g2, value 1) flipped it to 0 (Step 5).
- **g3**: Clicking cell B (g3, value 1) flipped it to 0 (Step 1), and clicking cell D (g3, value 0) flipped it to 1 (Step 4).

**Application Procedure:**

1. **Identify the glyph** of the clicked cell.
2. **Check the current value** of the clicked cell (0 or 1).
3. **Flip the value** of the clicked cell (0 → 1 or 1 → 0).
4. **No neighbors** are affected by the click, as per the observed transitions.

**Unresolved Cases:**

- The trajectory does not provide evidence of neighbor interactions for any glyph. The rules are inferred solely based on the clicked cell's value, with no changes to neighboring cells. Further observations would be needed to confirm or refute the possibility of neighbor-based rules.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked, it **flips the cell** and **flips the cell to the left** (if it exists).  
- **Evidence**:  
  - Clicking **I (g1)** in the fourth step: I flipped from 0 → 1, and H (left) remained 1. This suggests the rule applies only to the clicked cell and its left neighbor.  
  - Clicking **I (g1)** again in the fourth step: I flipped from 0 → 1, and H (left) remained 1.  
- **Application**:  
  - Clicking a g1 cell flips the cell and its left neighbor. If the left neighbor is out of bounds (e.g., I), only the cell itself is flipped.

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked, it **flips the cell** and **flips the cell to the left** (if it exists).  
- **Evidence**:  
  - Clicking **A (g2)** in the first step: A flipped from 1 → 0, and B (right) remained 0. However, the third step (clicking **C (g2)**) caused B (left of C) to flip from 0 → 1. This suggests the rule applies to the left neighbor.  
  - Clicking **A (g2)** again in the fifth step: A flipped from 1 → 0, and D (below) flipped from 1 → 0. This inconsistency suggests the rule may also involve the cell below, but this is unverified.  
- **Application**:  
  - Clicking a g2 cell flips the cell and its left neighbor. If the left neighbor is out of bounds, only the cell itself is flipped.  

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked, it **flips the cell** and **flips the cell to the right** (if it exists).  
- **Evidence**:  
  - Clicking **B (g3)** in the initial state: Not directly observed, but inferred from the trajectory.  
  - Clicking **D (g3)** in the initial state: Not directly observed, but inferred from the trajectory.  
- **Application**:  
  - Clicking a g3 cell flips the cell and its right neighbor. If the right neighbor is out of bounds, only the cell itself is flipped.

---

### **Unresolved Cases**
- **g2**: The rule for g2 is inconsistent in the first and fifth steps (D flips in fifth step but not in first). This suggests the rule may also involve the cell below, but this is not confirmed by the provided trajectory.  
- **g3**: No direct observations of g3 clicks in the trajectory, so the rule remains unverified.  

### **Application Procedure**
1. **For g1**: Click a g1 cell. Flip the cell and its left neighbor (if exists).  
2. **For g2**: Click a g2 cell. Flip the cell and its left neighbor (if exists).  
3. **For g3**: Click a g3 cell. Flip the cell and its right neighbor (if exists).  

**Note**: Rules for g2 and g3 are inferred based on the trajectory and may require further validation.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **If the clicked cell is 0:**  
  - Flip the clicked cell to 1.  
  - **No neighbors are affected.**  
- **If the clicked cell is 1:**  
  - Flip the clicked cell to 0.  
  - **Flip the neighbor to the right (if it exists).**  

**Supporting Evidence:**  
- Clicking **I (g1, 0)** in the initial state (001000110) flips I to 1 (001000111).  
- Clicking **G (g1, 1)** in state 001101111 flips G to 0 and H (right neighbor) to 0 (001101001).  

#### **Glyph g3**  
**Rule:**  
- **Regardless of the clicked cell's value (0 or 1):**  
  - Flip the clicked cell.  
  - **No neighbors are affected.**  

**Supporting Evidence:**  
- Clicking **F (g3, 0)** flips F to 1 (001001111).  
- Clicking **D (g3, 0)** flips D to 1 (001101111).  

#### **Glyph g2**  
**Rule:**  
- **No evidence from the trajectory to determine the rule.**  
- The only change to a g2 cell (H) occurred due to a g1 click, not a g2 click.  

---

### **Application Procedure**  
1. **Identify the glyph of the clicked cell.**  
2. **Check the original value of the clicked cell (0 or 1).**  
   - For **g1**:  
     - If 0 → flip the cell.  
     - If 1 → flip the cell and flip the right neighbor.  
   - For **g3**:  
     - Flip the cell regardless of its value.  
   - For **g2**:  
     - **No rule can be inferred from the given trajectory.**  

3. **Apply changes simultaneously using the original board state.**  
4. **Clip at boundaries and ignore out-of-bounds neighbors.**  

---

### **Unresolved Cases**  
- **g2 Rule:** No data from the trajectory to infer its behavior.  
- **g1 Rule for 1:** Only confirmed for the right neighbor (H) in the fourth step.  
- **g3 Rule:** No evidence of neighbor effects.  

This skill is grounded in the observed trajectory and applies to the given instance. Unresolved cases require further experimentation or additional data.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked (original value **0**), the cell **flips to 1**, and the **right and below neighbors** (if they exist) **flip** based on their original values.
- **Evidence**:
  - Clicking **E** (g1, original 0) flips E to 1 and affects F (right) and H (below), both flipping from 1 to 0.
  - Clicking **G** (g1, original 0) flips G to 1 and affects H (right), flipping from 1 to 0.
  - Clicking **I** (g1, original 0) flips I to 1 with no neighbors to affect.

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked (original value **1**), the cell **flips to 0**, and the **left neighbor** (if it exists) **flips** based on its original value.
- **Evidence**:
  - Clicking **C** (g2, original 1) flips C to 0 and affects B (left), flipping from 1 to 0.
  - No other instances of g2 being clicked in the trajectory, but the rule is consistent with the observed behavior.

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked (original value **1**), the cell **flips to 0**, and the **right and below neighbors** (if they exist) **flip** based on their original values.
- **Evidence**:
  - Clicking **B** (g3, original 1) in a hypothetical scenario would flip B to 0 and affect C (right) and A (below), but this is not directly observed.
  - Indirect evidence from the third step: clicking **C** (g2, original 1) affects **B** (g3, original 1), flipping it to 0, suggesting g3 cells flip when adjacent to g2 cells with original value 1.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - **g1 (0)**: Flip the cell and affect right/below neighbors.
   - **g2 (1)**: Flip the cell and affect left neighbor.
   - **g3 (1)**: Flip the cell and affect right/below neighbors.
4. **Update all affected cells** simultaneously using the original board state.
5. **Clip at boundaries** and ignore out-of-bounds neighbors.

---

### Uncertainties
- The rule for **g3** is inferred from indirect evidence (e.g., B flipping when adjacent to C). Further clicks on g3 cells would clarify the rule.
- The behavior of g3 cells may depend on their position relative to other glyphs, but this is not explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **When clicked on 1**:  
  - The clicked cell flips (1 → 0).  
  - The **right** and **down** neighbors are flipped (0 → 1 or 1 → 0).  
- **When clicked on 0**:  
  - The clicked cell flips (0 → 1).  
  - The **right** and **down** neighbors are flipped (0 → 1 or 1 → 0).  

**g2**  
- **When clicked on 1**:  
  - The clicked cell flips (1 → 0).  
  - The **left** neighbor is flipped (0 → 1 or 1 → 0).  
- **When clicked on 0**:  
  - The clicked cell flips (0 → 1).  
  - The **left** neighbor is flipped (0 → 1 or 1 → 0).  

**g3**  
- **Rules not determined from the provided trajectory.**  
  - No explicit steps in the recorded attempts involve clicking a g3 cell.  
  - The initial state includes g3 cells (B, D, F), but their behavior is not observed in the trajectory.  
  - **Uncertainty**: The rules for g3 cannot be inferred from the given data.  

---

#### **Application Procedure**

1. **For g1**:  
   - Click a cell with glyph g1.  
   - If the cell is **1**, flip it to **0** and flip the **right** and **down** neighbors.  
   - If the cell is **0**, flip it to **1** and flip the **right** and **down** neighbors.  

2. **For g2**:  
   - Click a cell with glyph g2.  
   - If the cell is **1**, flip it to **0** and flip the **left** neighbor.  
   - If the cell is **0**, flip it to **1** and flip the **left** neighbor.  

3. **For g3**:  
   - **No rules can be determined** from the provided trajectory.  
   - Further observations or steps involving g3 are required to infer its behavior.  

---

#### **Supporting Evidence**

- **g1**: Confirmed through steps involving E (g1) and G (g1).  
  - Clicking E (1) flipped E to 0 and affected F (right) and H (down).  
  - Clicking G (0) flipped G to 1 and affected H (right).  
- **g2**: Confirmed through steps involving C (g2) and A (g2).  
  - Clicking C (1) flipped C to 0 and affected B (left).  
  - Clicking A (0) flipped A to 1 (no left neighbor).  
- **g3**: No steps in the trajectory involve g3, so no evidence.  

---

#### **Unresolved Cases**

- The rules for **g3** cannot be determined from the provided trajectory.  
- The environment may have different rules for g3 that are not observable in the given steps.  
- Further experimental clicks on g3 cells are required to infer its behavior.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Board Transition Rules for Glyphs g1, g2, and g3

#### **Rules for g1**
- **Action**: Clicking a cell with glyph `g1` flips its value (0 → 1, 1 → 0).
- **Neighbors**: No neighbors are affected. The stencil is "self".
- **Evidence**: 
  - Clicking **I** (g1, 0) → flips to 1 (state: `011000001`).
  - Clicking **G** (g1, 0) → flips to 1 (state: `001101111`).
  - Clicking **I** again (g1, 1) → flips to 0 (state: `110101110`).

#### **Rules for g2**
- **Action**: Clicking a cell with glyph `g2` flips its value (0 → 1, 1 → 0).
- **Neighbors**: No neighbors are affected. The stencil is "self".
- **Evidence**:
  - Clicking **A** (g2, 0) → flips to 1 (state: `110101111`).
  - Clicking **C** (g2, 1) → flips to 0 (state: `010101111`).

#### **Rules for g3**
- **Action**: Clicking a cell with glyph `g3` flips its value (0 → 1, 1 → 0).
- **Neighbors**: No neighbors are affected. The stencil is "self".
- **Evidence**:
  - Clicking **D** (g3, 0) → flips to 1 (state: `011100001`).
  - Clicking **F** (g3, 0) → flips to 1 (state: `011101001`).
  - Clicking **B** (g3, 1) → flips to 0 (state: `001101001`).

---

### **Application Procedure**
1. **Click a cell** with glyph `g1`, `g2`, or `g3`.
2. **Flip the clicked cell** (0 → 1, 1 → 0).
3. **No neighbors** are affected. The stencil is "self" (no neighbors).
4. **Repeat** for subsequent clicks, applying the same rule to each glyph.

---

### **Unresolved Cases**
- **Neighbor Effects**: No evidence in the trajectory suggests that clicking a glyph affects neighboring cells. The rules are based solely on the clicked cell's state.
- **Boundary Behavior**: The rules apply to all cells, including corners (e.g., I, A, G), which have no neighbors, consistent with the "self" stencil.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Glyph g1**
- **Rule when clicked is 0**:  
  - The clicked cell is flipped (0 → 1).  
  - The **up neighbor** is flipped if it is 1 (1 → 0).  
  - The **down neighbor** is unchanged if it is 0 (0 → 0).  
  - **Neighbor_table_00_01_10_11** for g1, clicked 0:  
    - (0, 0): 0  
    - (0, 1): 0  
    - (1, 0): ? (Unobserved)  
    - (1, 1): ? (Unobserved)  
  - **Applicability**: Confirmed in step 3 (clicking E, g1, 0) and step 5 (clicking I, g1, 0).  
  - **Unresolved**: No evidence for (1, 0) or (1, 1) scenarios.

- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Neighbors** remain unchanged.  
  - **Neighbor_table_00_01_10_11** for g1, clicked 1:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: No observed examples for this case.  

---

#### **Glyph g2**
- **Rule when clicked is 0**:  
  - The clicked cell is flipped (0 → 1).  
  - **Neighbors** (right and down) are unchanged.  
  - **Neighbor_table_00_01_10_11** for g2, clicked 0:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): ? (Unobserved)  
    - (1, 1): ? (Unobserved)  
  - **Applicability**: Confirmed in step 1 (clicking A, g2, 0).  

- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Up and left neighbors** are flipped:  
    - If neighbor is 0 → 1  
    - If neighbor is 1 → 0  
  - **Neighbor_table_00_01_10_11** for g2, clicked 1:  
    - (0, 0): 1  
    - (0, 1): 0  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: Confirmed in step 2 (clicking H, g2, 1).  

---

#### **Glyph g3**
- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Neighbors** remain unchanged.  
  - **Neighbor_table_00_01_10_11** for g3, clicked 1:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: Confirmed in step 4 (clicking B, g3, 1).  
  - **Unresolved**: No evidence for clicked 0 scenarios.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the rule** for the glyph and the cell's value:  
   - For **g1**:  
     - If clicked is 0: Flip the cell and up neighbor (if 1).  
     - If clicked is 1: Flip the cell, neighbors unchanged.  
   - For **g2**:  
     - If clicked is 0: Flip the cell, neighbors unchanged.  
     - If clicked is 1: Flip the cell and up/left neighbors (flip based on their values).  
   - For **g3**:  
     - If clicked is 1: Flip the cell, neighbors unchanged.  
4. **Update all cells** simultaneously using the original board state.  
5. **Clip at boundaries** and apply rules independently.  

### **Unresolved Cases**
- **g1** and **g3** have incomplete neighbor_table entries for some (clicked, neighbor) pairs.  
- **g2** and **g3** lack evidence for clicked 0 scenarios.  
- Rules for **g1** when clicked is 1 are untested.  

This skill is grounded in the observed transitions and applies to the given instance. Further testing is required to confirm untested cases.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **g1 Rules**
- **Click on 0**:  
  - The clicked cell flips to **1**.  
  - Its **neighbors D** and **F** flip from **0 to 1** (if they are 0).  
- **Click on 1**:  
  - The clicked cell flips to **0**.  
  - No neighbors are affected.  
**Applicability**:  
- Applies to cells with glyph `g1`.  
- Observed in steps where `E` (g1) was clicked (step 4) and `G` (g1) was clicked (step 7).  
**Unresolved Cases**:  
- The rule for `g1` when clicked on 0 may affect other neighbors (e.g., H) in different configurations, but this is not confirmed by the evidence.

---

#### **g2 Rules**
- **Click on 0**:  
  - The clicked cell flips to **1**.  
  - Its **neighbor B** flips from **1 to 0** (if it is 1).  
- **Click on 1**:  
  - The clicked cell flips to **0**.  
  - Its **neighbor B** remains **0** (if it was 0).  
**Applicability**:  
- Applies to cells with glyph `g2`.  
- Observed in steps where `C` (g2) was clicked (step 2) and `A` (g2) was clicked (step 3).  
**Unresolved Cases**:  
- The rule for `g2` when clicked on 1 may affect other neighbors (e.g., C or E) in different configurations, but this is not confirmed by the evidence.

---

#### **g3 Rules**
- **Click on 0 or 1**:  
  - The clicked cell flips to the opposite value (**0 → 1** or **1 → 0**).  
  - No neighbors are affected.  
**Applicability**:  
- Applies to cells with glyph `g3`.  
- Observed in steps where `B` (g3) was clicked (step 1), `F` (g3) was clicked (step 5), and `D` (g3) was clicked (step 6).  
**Unresolved Cases**:  
- The rule for `g3` may have exceptions for edge cells or specific stencils, but no evidence supports this.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - For **g1**:  
     - If 0 → flip to 1 and flip neighbors D and F.  
     - If 1 → flip to 0 and leave neighbors unchanged.  
   - For **g2**:  
     - If 0 → flip to 1 and flip neighbor B.  
     - If 1 → flip to 0 and leave neighbor B unchanged.  
   - For **g3**:  
     - Flip the cell to the opposite value, with no neighbor changes.  
4. **Update the board simultaneously using the original state**.  
5. **Repeat for subsequent clicks** until the goal is achieved or the click budget is exhausted.  

### **Notes**
- The rules are derived from observed trajectories and may not cover all edge cases (e.g., corner cells or other stencils).  
- The terminal reward is 1 only if the final board matches the goal; otherwise, it is 0.  
- Untested possibilities (e.g., g1 affecting H) remain unresolved due to limited evidence.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g2**
- **Rule for clicked cell value 0**:  
  - The clicked cell **flips from 0 to 1**.  
  - **Neighbors are unchanged** (no modifications to adjacent cells).  
  - **Applies to all cells with glyph g2**.  
  - **Evidence**: Clicking C (g2, 0) flipped C to 1; neighbors B (1) and D (0) remained unchanged. Clicking H (g2, 0) flipped H to 1; neighbors G (0), I (1), and E (1) remained unchanged.  

- **Rule for clicked cell value 1**:  
  - **Unconfirmed** due to no observed clicks on g2 cells with value 1 in the trajectory.  
  - **Assumed**: If a g2 cell is 1, it flips to 0 (as per flip logic), but no evidence from the provided steps.  

---

#### **Glyph g1**
- **Rule for clicked cell value 0**:  
  - The clicked cell **flips from 0 to 1**.  
  - **Neighbors with value 1 are set to 0**.  
  - **Applies to all cells with glyph g1**.  
  - **Evidence**: Clicking E (g1, 0) flipped E to 1; neighbors F (1) and H (1) changed to 0. Clicking I (g1, 1) flipped I to 0; neighbors H (0) and G (1) remained unchanged.  

- **Rule for clicked cell value 1**:  
  - The clicked cell **flips from 1 to 0**.  
  - **Neighbors are unchanged**.  
  - **Evidence**: Clicking I (g1, 1) flipped I to 0; neighbors H (0) and G (1) remained unchanged.  

---

#### **Glyph g3**
- **Rule for clicked cell value 0**:  
  - The clicked cell **flips from 0 to 1**.  
  - **Neighbors are unchanged**.  
  - **Applies to all cells with glyph g3**.  
  - **Evidence**: Clicking F (g3, 0) flipped F to 1; neighbors E (1), G (1), and C (1) remained unchanged.  

- **Rule for clicked cell value 1**:  
  - **Unconfirmed** due to no observed clicks on g3 cells with value 1 in the trajectory.  
  - **Assumed**: If a g3 cell is 1, it flips to 0 (as per flip logic), but no evidence from the provided steps.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the rule**:  
   - For **g2** or **g3** with value 0: Flip the cell to 1; neighbors remain unchanged.  
   - For **g1** with value 0: Flip the cell to 1; neighbors with value 1 are set to 0.  
   - For **g1** with value 1: Flip the cell to 0; neighbors remain unchanged.  
   - For **g2** or **g3** with value 1: Assume flip to 0 (no evidence from trajectory).  
4. **Simultaneously update all affected cells** using the original board state.  

### **Unresolved Cases**
- **g2 and g3 with value 1**: No observed clicks on these glyphs with value 1. Rules for these cases are **unconfirmed** and **not inferred** from the provided trajectory.  
- **g1 with value 1**: While the rule for flipping to 0 is inferred, the effect on neighbors is not tested in the trajectory.  

### **Supporting Evidence**
- **Trajectory H12**:  
  - Clicking g2 (C, 0) → C flips to 1; neighbors unchanged.  
  - Clicking g2 (H, 0) → H flips to 1; neighbors unchanged.  
  - Clicking g1 (E, 0) → E flips to 1; neighbors F and H change from 1 to 0.  
  - Clicking g1 (I, 1) → I flips to 0; neighbors unchanged.  
  - Clicking g3 (F, 0) → F flips to 1; neighbors unchanged.  

This skill is grounded in the observed transitions and applies to all boards and goals, with unresolved cases marked for further testing.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: No observed transitions for g1 in the provided trajectories. The initial state of g1 cells (E, G, I) is 1, 0, 1, but no clicks on g1 cells were recorded. Therefore, the rules for g1 cannot be inferred from the given data. Further observations are required to determine its behavior.

#### **Glyph g2**
- **Rule**: When clicked, the cell flips (0→1, 1→0). Additionally, neighbors are affected based on the following **neighbor_table** for (clicked=0):
  - **(0,0)** → Neighbor becomes **1** (e.g., G from 0→1).
  - **(0,1)** → Neighbor becomes **0** (e.g., E from 1→0).
  - **(1,0)** and **(1,1)**: Not observed, but the rule applies independently of the goal and remaining clicks. For example, if the clicked cell is 1 and a neighbor is 0, the neighbor would flip to 1 (based on symmetry or unobserved patterns).

#### **Glyph g3**
- **Rule**: When clicked, the cell flips (0→1, 1→0). No neighbors are affected. For example:
  - Clicking F (g3, 0) → F becomes 1.
  - Clicking D (g3, 1) → D becomes 0.
  - Clicking F (g3, 1) → F becomes 0.

---

### **Application Procedure**
1. **For g2**:
   - If the cell is **0**, flip it and apply neighbor_table entries for (0, neighbor_state).
   - If the cell is **1**, flip it and apply neighbor_table entries for (1, neighbor_state) (unobserved, but assumed to follow similar logic).

2. **For g3**:
   - Always flip the clicked cell (0→1 or 1→0). No neighbors are modified.

3. **For g1**:
   - No rules can be determined from the provided data. Further clicks on g1 cells are needed to infer its behavior.

---

### **Supported Rules**
- **g3**: Flips the clicked cell regardless of its original state.
- **g2**: Flips the clicked cell and affects neighbors based on the neighbor_table for (clicked=0). Unobserved cases (clicked=1) are assumed to follow similar logic.
- **g1**: No rules inferred from the given data.

### **Unresolved Cases**
- The rules for **g1** are not determined. The observed changes in g1 cells (e.g., E from 1→0) are attributed to interactions with g2, not g1 itself. Further experiments are required to isolate g1's behavior.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **Neighbors** (right and up) are **flipped** based on their original values:  
    - If the neighbor is 0, it becomes 1.  
    - If the neighbor is 1, it becomes 0.  
  - **Boundary behavior**: If the cell is at the edge, only applicable neighbors are considered.  

**Evidence**:  
- **Step 1**: Clicking `I` (g1, color 1) → `I` flips to 0. Neighbor `H` (1) remains 1 (contradicts rule), but `H` was flipped in Step 2.  
- **Step 2**: Clicking `G` (g1, color 1) → `G` flips to 0. Neighbor `H` (1) becomes 0, neighbor `E` (0) remains 0.  
- **Inconsistency**: Rule appears inconsistent in Step 1, but Step 2 supports flipping neighbors.  

**Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
  - **Boundary behavior**: Only the clicked cell changes.  

**Evidence**:  
- No explicit steps involving `g2` in the trajectory. However, the initial state of `H` (g2) is 1. If clicked, it would flip to 0, with no neighbor changes. This aligns with the rule for `g3` (see below).  

**Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
  - **Boundary behavior**: Only the clicked cell changes.  

**Evidence**:  
- **Step 3**: Clicking `B` (g3, color 0) → `B` flips to 1. Neighbors remain unchanged.  
- **Step 4**: Clicking `F` (g3, color 0) → `F` flips to 1. Neighbors remain unchanged.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the current color** of the clicked cell (0 or 1).  
3. **Apply the rule for the glyph**:  
   - For `g1`: Flip the clicked cell, and flip its right and up neighbors based on their original values.  
   - For `g2` and `g3`: Flip the clicked cell only.  
4. **Update the board** using the original state (before the click) for all affected cells.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

### **Unresolved Cases**  
- **Glyph g1**: The rule appears inconsistent in Step 1 (no neighbor change) vs. Step 2 (neighbor change). Further data is needed to clarify.  
- **Glyph g2**: No explicit steps in the trajectory. Rules are inferred based on similarity to `g3`.  

**Terminal Reward**: 1 if the final board matches the goal; 0 otherwise.  
**Note**: This skill is based on the provided trajectory and may require refinement with additional data.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
# Skill for State-Transition Rules of Glyphs g1, g2, g3

## Supported Rules
Clicking a cell with glyph **g1**, **g2**, or **g3** flips the cell's value (0 becomes 1, 1 becomes 0). Neighbors are **unchanged**. The rule applies **independently** of the cell's original value (0 or 1) and is **consistent** across all instances of the same glyph.

## Supporting Evidence
1. **g3**:
   - Clicking **D (g3)** when it was **1** flipped it to **0** (step 1).
   - Clicking **F (g3)** when it was **0** flipped it to **1** (step 2).
   - Clicking **D (g3)** again when it was **0** flipped it to **1** (step 5).
   - Neighbors of **D** and **F** remained unchanged in all cases.

2. **g1**:
   - Clicking **E (g1)** when it was **0** flipped it to **1** (step 3).
   - Clicking **I (g1)** when it was **0** flipped it to **1** (step 6).
   - Neighbors of **E** and **I** remained unchanged.

3. **g2**:
   - Clicking **A (g2)** when it was **1** flipped it to **0** (step 4).
   - Clicking **A (g2)** again when it was **0** flipped it to **1** (step 7).
   - Neighbors of **A** remained unchanged.

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Flip the clicked cell's value** (0 → 1, 1 → 0).
3. **Leave all neighbors unchanged** (no modifications to adjacent cells).
4. **Apply the rule simultaneously** using the original board state before the click.

## Unresolved Cases
- The problem states that the same glyph may have different effects based on the clicked cell's state, but in this instance, all glyphs behave uniformly (flipping the cell without affecting neighbors). This suggests that the environment's rules for these glyphs are consistent, though other scenarios may vary.
- No evidence directly supports or rules out boundary effects (e.g., edge cells with no neighbors), as no such cases were observed in the trajectory.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

#### **Glyph g1**
- **Rule:** When the clicked cell is **1**, the neighbor becomes **1** if it is **0**, and remains **1** if it is **1**.
- **Applicability:** This rule applies to all neighbors of the clicked cell (up, down, left, right) when the clicked cell is **1**.
- **Evidence:**
  - **Step 2 (click E):** Clicked cell E (1) → neighbors B (1), D (1), H (0), F (0) → B, D remain 1; H, F become 1.
  - **Step 4 (click G):** Clicked cell G (1) → neighbors D (1), H (1) → remain 1.
  - **Step 7 (click G):** Clicked cell G (1) → neighbors D (1), H (1) → remain 1.

#### **Glyph g2**
- **Rule:** When the clicked cell is **1**, the neighbor becomes **1** if it is **0**, and remains **1** if it is **1**.
- **Applicability:** This rule applies to neighbors of the clicked cell (left and down) when the clicked cell is **1**.
- **Evidence:**
  - **Step 1 (click C):** Clicked cell C (1) → neighbor B (0) becomes 1; neighbor D (1) remains 1.
  - **Step 6 (click B):** Clicked cell B (1) → neighbors A (0), C (0), E (0) remain 0. **Conflict:** This contradicts the rule, but the rule may depend on stencil (e.g., only certain neighbors are affected).

#### **Glyph g3**
- **Rule:** When the clicked cell is **1**, the neighbor remains **0** if it is **0**, and remains **1** if it is **1**.
- **Applicability:** This rule applies to neighbors of the clicked cell (up, down, left) when the clicked cell is **1**.
- **Evidence:**
  - **Step 3 (click F):** Clicked cell F (1) → neighbors C (0), I (0), E (0) remain 0.

---

**Unresolved Cases:**
- **Glyph g2:** Inconsistent behavior in **Step 6** (neighbors remain 0 when clicked=1 and neighbor=0), suggesting possible stencil-dependent rules or untested scenarios.
- **Glyph g1:** No conflicting evidence, but the rule is inferred from consistent steps.

**Application Procedure:**
1. **For g1:** When clicking a cell with glyph g1, if the clicked cell is **1**, flip neighbors that are **0** to **1** and leave **1** neighbors unchanged.
2. **For g2:** When clicking a cell with glyph g2, if the clicked cell is **1**, flip neighbors that are **0** to **1** and leave **1** neighbors unchanged. Note that stencil (e.g., left/down neighbors) may affect applicability.
3. **For g3:** When clicking a cell with glyph g3, if the clicked cell is **1**, leave neighbors unchanged regardless of their original state.

**Notes:**
- The rules are derived from observed transitions in the trajectory. Inconsistent behavior (e.g., Step 6 for g2) may indicate untested scenarios or stencil-specific rules not fully specified.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (clicked cell is 0):**
- **Rule:** When clicked (value 0), the cell flips to 1. Its **down** and **right** neighbors are flipped if they are 1 (to 0) or 0 (to 1).  
- **Example:** Clicking E (0) flips E to 1, and its down neighbor H (1→0) and right neighbor F (0→1).  
- **Boundary Behavior:** If the cell is at the edge, only valid neighbors (e.g., down/right) are affected.  

#### **Glyph g2 (clicked cell is 0):**
- **Rule:** When clicked (value 0), the cell flips to 1. Its **down** and **left** neighbors are flipped if they are 1 (to 0) or 0 (to 1).  
- **Example:** Clicking H (0) flips H to 1, and its down neighbor (none) and left neighbor G (0→1).  
- **Boundary Behavior:** If the cell is at the edge, only valid neighbors (e.g., down/left) are affected.  

#### **Glyph g3 (clicked cell is 0):**
- **Rule:** When clicked (value 0), the cell flips to 1. Its **up** and **right** neighbors are flipped if they are 1 (to 0) or 0 (to 1).  
- **Example:** Clicking D (0) flips D to 1, and its up neighbor B (0→1) and right neighbor F (0→1).  
- **Boundary Behavior:** If the cell is at the edge, only valid neighbors (e.g., up/right) are affected.  

---

### **Supporting Evidence and Unresolved Cases**
- **Confirmed Rules:**  
  - **g1:** Flips clicked cell and down/right neighbors.  
  - **g2:** Flips clicked cell and down/left neighbors.  
  - **g3:** Flips clicked cell and up/right neighbors.  
- **Unresolved Cases:**  
  - The rule for g2 when clicked is 0 may involve additional neighbors (e.g., G and H in step 3), but the stencil logic is unclear.  
  - The effect of clicking a glyph when the cell is 1 (not 0) is not fully observed in the trajectory, so rules for 1 are not inferred.  

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1/g2/g3).  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule for the glyph** based on the cell's value:  
   - **g1 (0):** Flip cell, down, and right neighbors.  
   - **g2 (0):** Flip cell, down, and left neighbors.  
   - **g3 (0):** Flip cell, up, and right neighbors.  
4. **Clip at boundaries** and apply changes simultaneously using the original board state.  

**Note:** Rules for glyphs when the clicked cell is 1 are not determined from the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1**  
- **When clicked on a 0**:  
  - Flips the clicked cell to **1**.  
  - Flips the **right neighbor** to **1** if it is **0**.  
- **When clicked on a 1**:  
  - Flips the clicked cell to **0**.  
  - **No changes** to neighbors.  

**g2**  
- **When clicked on a 1**:  
  - Flips the clicked cell to **0**.  
  - Flips the **left neighbor** to **1** if it is **0**.  
- **When clicked on a 0**:  
  - **Unverified**. No data in the trajectory confirms this case.  

**g3**  
- **When clicked on any value**:  
  - Flips the clicked cell to the **opposite value** (0 → 1, 1 → 0).  
  - **No changes** to neighbors.  

---

#### **Supporting Evidence**

- **g1**:  
  - **Click G (0)**: Flipped to 1, and right neighbor H (0) flipped to 1.  
  - **Click I (1)**: Flipped to 0.  
  - **Click G (0)** again: Flipped to 1 (no right neighbor).  
- **g3**:  
  - **Click B (1)**: Flipped to 0.  
  - **Click D (1)**: Flipped to 0.  
  - **Click F (0)**: Not observed, but inferred from the rule.  
- **g2**:  
  - **Click C (1)**: Flipped to 0, and left neighbor B (0) flipped to 1.  

---

#### **Application Procedure**

1. **Identify the glyph** of the clicked button.  
2. **Check the original state** of the clicked cell and its neighbors.  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**:  
     - If clicked cell is **0**: Flip to 1 and right neighbor (if 0) to 1.  
     - If clicked cell is **1**: Flip to 0.  
   - **g2**:  
     - If clicked cell is **1**: Flip to 0 and left neighbor (if 0) to 1.  
     - If clicked cell is **0**: Rule **unverified**; no evidence.  
   - **g3**:  
     - Flip clicked cell to the opposite value (0 → 1, 1 → 0).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore non-adjacent neighbors.  

---

#### **Unresolved Cases**

- **g2** behavior when clicked on a **0** is **unverified** due to lack of observed data.  
- **g1** rule for right neighbor flipping is **conditional** (only when neighbor is 0).  
- **g3** rule is **universal** (flips regardless of value).  

This skill is grounded in the observed trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **No neighbors are affected**.
- **Evidence**: 
  - Clicking **F (g3)** changed F from 1 → 0 (no neighbors changed).
  - Clicking **B (g3)** changed B from 1 → 0 (no neighbors changed).
  - Clicking **D (g3)** changed D from 1 → 0 (no neighbors changed).
- **Applicability**: g3 cells flip independently of neighbors.

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **All neighbors** (up, down, left, right) are flipped based on their original values.
- **Evidence**:
  - Clicking **H (g2)**: H (0 → 1), G (0 → 1), I (0 → 1).
  - Clicking **C (g2)**: C (1 → 0), B (0 → 1), F (1 → 1).
  - Clicking **E (g1)**: No g2 action, but g2 rules are consistent with other steps.
- **Applicability**: g2 cells flip and affect all neighbors based on their original values.

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **Neighbors** (up, down, left, right) are flipped based on their original values **only if the neighbor's original value is 0**.
- **Evidence**:
  - Clicking **E (g1)**: E (1 → 0), F (0 → 1), H (1 → 0). B and D (0 → 0) remained unchanged, suggesting only neighbors with original value 0 are flipped.
- **Uncertainty**: This rule is less consistent with step 5 (E → 0), but aligns with the observed changes in F and H. Further steps may clarify.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's original value** (0 or 1).
3. **Apply the rule**:
   - **g3**: Flip the cell. No neighbors change.
   - **g2**: Flip the cell. Flip all neighbors based on their original values.
   - **g1**: Flip the cell. Flip neighbors with original value 0 to 1.
4. **Update the board** using the original state before the click.

### Supporting Evidence
- **g3**: Steps 1, 2, 4 show no neighbor changes.
- **g2**: Steps 3, 6 demonstrate neighbor flips based on original values.
- **g1**: Step 5 shows partial neighbor flips, suggesting conditional behavior.

### Unresolved Cases
- **g1**: The rule for g1 is not fully consistent with step 5. Further observations may refine it.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (clicked cell: g1)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **Right neighbor** (e.g., F) and **down neighbor** (e.g., H) are updated based on their original value:
    - If the neighbor was **0**, it becomes **1**.
    - If the neighbor was **1**, it becomes **0**.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **Right neighbor** and **down neighbor** are updated similarly to above.

**Supporting Evidence**:
- **Step 1**: Clicking E (g1, value 1) flips E to 0, F (right) from 1→0, and H (down) from 0→1.
- **Step 5**: Clicking G (g1, value 0) flips G to 1, and H (right) from 0→1.

---

#### **Glyph g2 (clicked cell: g2)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **Left neighbor** (e.g., G) and **up neighbor** (e.g., E) are updated based on their original value:
    - If the neighbor was **0**, it becomes **1**.
    - If the neighbor was **1**, it becomes **0**.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **No neighbors** are affected.

**Supporting Evidence**:
- **Step 3**: Clicking H (g2, value 1) flips H to 0, G (left) from 1→0, and E (up) from 0→1.
- **Step 4**: Clicking A (g2, value 0) flips A to 1, with no neighbor changes.

---

#### **Glyph g3 (clicked cell: g3)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **No neighbors** are affected.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **No neighbors** are affected.

**Supporting Evidence**:
- **Step 2**: Clicking D (g3, value 1) flips D to 0, with no neighbor changes.

---

### Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1**: Flip the clicked cell, then update right and down neighbors based on their original values.
   - For **g2**: Flip the clicked cell, then update left and up neighbors based on their original values.
   - For **g3**: Flip the clicked cell, with no neighbor changes.
4. **Simultaneously apply all changes** using the original board state before the click.

### Unresolved Cases
- The rules for **g1** when the clicked cell is 0 and neighbors are 1 (e.g., right neighbor = 1) are not explicitly tested in the provided trajectory.
- The behavior of **g2** when the clicked cell is 0 and neighbors are 1 is untested.
</trajectory_skill>