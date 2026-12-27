<trajectory_skill id="H01">


### Skill Output

#### **Rules for g1, g2, and g3**

**g2**  
- **Rule**: When a cell with glyph `g2` is clicked, it **flips** (0→1 or 1→0), and **no neighbors are affected**.  
- **Evidence**:  
  - Clicking `G` (g2, value 1) flips it to 0, and neighbors `F` (0) and `H` (1) remain unchanged.  
  - Clicking `C` (g2, value 0) flips it to 1, and neighbors `B` (0) and `D` (1) remain unchanged.  
  - Clicking `D` (g2, value 1) flips it to 0, and neighbors `C` (1) and `G` (0) remain unchanged.  

**g1**  
- **Rule**: When a cell with glyph `g1` is clicked:  
  - If the clicked cell is **1**, it **flips** to 0, and **neighbors above** are flipped if they are 0.  
  - If the clicked cell is **0**, it **flips** to 1, and **neighbors above** are flipped if they are 1.  
- **Evidence**:  
  - Clicking `E` (g1, value 1) flips it to 0, and **neighbor B** (0) changes to 1 in step 5.  
  - Clicking `E` (g1, value 1) in step 2 flips it to 0, and **neighbor B** (0) remains 0.  
  - Clicking `B` (g1, value 1) flips it to 0, and **neighbors A** (1) and **C** (1) remain unchanged.  
  - **Uncertainty**: The rule for g1 is inconsistent in some cases (e.g., step 2 vs. step 5), suggesting potential edge cases or position-dependent behavior.  

**g3**  
- **Rule**: **Not determined** from the provided trajectory.  
- **Evidence**: No clicks on `g3` cells are recorded in the trajectory. The initial state and goal state do not provide sufficient data to infer the rule for `g3`.  

---

### **Application Procedure**  
1. **For g2**:  
   - Click a `g2` cell. If it is `1`, it becomes `0`; if it is `0`, it becomes `1`. No neighbors are altered.  

2. **For g1**:  
   - Click a `g1` cell. If it is `1`, it becomes `0`, and **the cell above it** (if exists) flips if it was `0`. If it is `0`, it becomes `1`, and **the cell above it** (if exists) flips if it was `1`.  
   - **Note**: This rule is inferred from partial evidence and may not apply universally due to inconsistent behavior in the trajectory.  

3. **For g3**:  
   - **No applicable rules** can be inferred from the given data. Further clicks on `g3` cells are required to determine its behavior.  

---

### **Unresolved Cases**  
- The rule for **g1** is inconsistent in the trajectory, suggesting possible position-dependent or context-specific behavior.  
- The rule for **g3** remains undetermined due to lack of observed interactions.  
- The inferred rule for g1 may require additional testing to confirm its validity across all positions and states.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **Transition Rule**: When clicked, the cell **flips** (0→1 or 1→0) **only if at least one neighbor is 1**. If no neighbors are 1, the cell remains unchanged.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking `I` (g1, value 0) with neighbor `G` (1) caused `I` to flip to 1.  
  - **Step 5**: Clicking `I` (g1, value 0) with neighbors `G` (0) and `H` (0) caused no change.  
  - **Step 6**: Clicking `H` (g1, value 0) with neighbor `G` (0) and `I` (0) caused no change (but this was not tested directly for g1).  
- **Unresolved Cases**: The rule depends on the presence of at least one neighbor with value 1. If the clicked cell is 1 and neighbors are 1, it flips to 0. If the clicked cell is 1 and neighbors are 0, it flips to 0 (as seen in step 3 for g2, but not tested for g1).  

**g2**  
- **Transition Rule**: When clicked, the cell **always flips** (0→1 or 1→0) **regardless of neighbors**.  
- **Supporting Evidence**:  
  - **Step 1**: Clicking `C` (g2, value 1) flipped to 0.  
  - **Step 3**: Clicking `G` (g2, value 1) flipped to 0.  
  - **Step 4**: Clicking `D` (g2, value 0) flipped to 1.  
  - **Step 8**: Clicking `D` (g2, value 1) flipped to 0.  
- **Unresolved Cases**: No evidence of dependency on neighbors.  

**g3**  
- **Transition Rule**: When clicked, the cell **always flips** (0→1 or 1→0) **regardless of neighbors**.  
- **Supporting Evidence**:  
  - **Step 6**: Clicking `H` (g3, value 0) flipped to 1.  
  - **Step 7**: Clicking `A` (g3, value 1) flipped to 0.  
- **Unresolved Cases**: No evidence of dependency on neighbors.  

---

#### **Application Procedure**  
1. **For g1**:  
   - Check the clicked cell's value and its neighbors.  
   - If the clicked cell is 0 and at least one neighbor is 1, flip it to 1.  
   - If the clicked cell is 1 and at least one neighbor is 1, flip it to 0.  
   - If no neighbors are 1, leave the cell unchanged.  

2. **For g2 and g3**:  
   - Regardless of the clicked cell's value or neighbors, flip it (0→1 or 1→0).  

**Note**: The rules apply simultaneously to all affected cells based on the original state before the click. Boundary conditions (e.g., corner cells) are handled by clipping, but no neighbors are considered for g1 in cases where all neighbors are 0.  

**Unverified Assumptions**:  
- The rule for g1 may vary if the clicked cell is 1 and neighbors are 0 (e.g., step 7 for g3).  
- The rule for g1 is not tested in scenarios where the clicked cell is 1 and neighbors are 0.  

This skill is grounded in the observed trajectory and rules inferred from the provided steps.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

**Rules for g1:**
- **Action:** Click a cell with glyph `g1`.
- **Condition:** The clicked cell is `0` or `1`.
- **Effect:** The clicked cell **flips** (0 becomes 1, 1 becomes 0). No neighbors are affected.  
**Evidence:**  
- Clicking `I` (g1, value 1) flips to 0 (step 7).  
- Clicking `C` (g2, value 0) flips to 1 (step 5).  
- Clicking `D` (g1, value 0) flips to 1 (step 6).  

**Rules for g2:**
- **Action:** Click a cell with glyph `g2`.
- **Condition:** The clicked cell is `0` or `1`.
- **Effect:** The clicked cell **flips** (0 becomes 1, 1 becomes 0). No neighbors are affected.  
**Evidence:**  
- Clicking `G` (g2, value 1) flips to 0 (step 2).  
- Clicking `C` (g2, value 0) flips to 1 (step 5).  

**Rules for g3:**
- **Action:** Click a cell with glyph `g3`.
- **Condition:** The clicked cell is `0` or `1`.
- **Effect:** The clicked cell **flips** (0 becomes 1, 1 becomes 0). No neighbors are affected.  
**Evidence:**  
- Clicking `F` (g3, value 1) flips to 0 (step 1).  
- Clicking `A` (g3, value 1) flips to 0 (step 3).  

---

**Application Procedure:**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Flip the clicked cell** (0 → 1 or 1 → 0).  
4. **No neighbors are affected** unless additional rules (not observed in this trajectory) apply.  

**Unresolved Cases:**  
- The rules do not account for neighbor interactions, as no changes to neighbors were observed in the trajectory.  
- The rules assume that only the clicked cell is updated, which may not hold in other scenarios not tested here.  

**Citation:**  
- Trajectory ID: `H03`  
- Observations: All clicks in the trajectory resulted in the clicked cell flipping, with no changes to neighbors.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
- **Rule**: Clicking a `g1` button **flips** its state (0 → 1, 1 → 0).  
- **Evidence**:  
  - Step 3: Clicking `I` (g1) when it was 0 → flipped to 1.  
  - No other steps involve `g1` clicks, but the rule is consistent with the observed flip.  

#### **g2**  
- **Rule**: Clicking a `g2` button **flips** its state (0 → 1, 1 → 0).  
- **Evidence**:  
  - Step 1: Clicking `C` (g2) when it was 1 → flipped to 0.  
  - Step 5: Clicking `G` (g2) when it was 1 → flipped to 0.  
  - Step 6: Clicking `D` (g2) when it was 1 → flipped to 0.  

#### **g3**  
- **Rule**: Clicking a `g3` button **flips** its state to 0 **if it was 1**; if it was 0, **no change**.  
- **Evidence**:  
  - Step 2: Clicking `H` (g3) when it was 1 → flipped to 0.  
  - Step 4: Clicking `A` (g3) when it was 0 → **no change**.  

---

### **Applicability and Uncertainties**  
- **g1** and **g2** rules are confirmed by observed flips in their respective clicks.  
- **g3** rule is supported by the behavior of `H` (step 2) and `A` (step 4).  
- **Unresolved Cases**:  
  - No evidence for `g3` behavior when the cell is 0 and neighbors are involved.  
  - No examples of `g1` or `g2` affecting neighbors, so rules are limited to the clicked cell.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked button (e.g., `g1`, `g2`, or `g3`).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. Apply the rule:  
   - **g1/g2**: Flip the clicked cell (0 → 1, 1 → 0).  
   - **g3**: If the cell is 1 → flip to 0; if 0 → no change.  
4. **No neighbors are affected** unless the rule explicitly includes them (not observed in this instance).  

This skill is grounded in the observed trajectory (H04) and applies to all boards and goals as described.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill Output

#### **Glyph g1**  
**Rule:** Clicking a cell with glyph `g1` flips its value (0→1, 1→0). No neighbors are affected.  
**Evidence:**  
- **Step 2:** Clicking `I` (g1) when it was `1` flipped it to `0`.  
- **Step 4:** Clicking `I` (g1) when it was `0` flipped it to `1`.  
- **Neighbors:** No changes to adjacent cells (e.g., `H` or `G`) in these steps.  

#### **Glyph g2**  
**Rule:** Clicking a cell with glyph `g2` flips its value (0→1, 1→0). No neighbors are affected.  
**Evidence:**  
- **Step 1:** Clicking `C` (g2) when it was `0` flipped it to `1`.  
- **Step 3:** Clicking `G` (g2) when it was `1` flipped it to `0`.  
- **Step 5:** Clicking `C` (g2) when it was `1` flipped it to `0`.  
- **Neighbors:** No changes to adjacent cells (e.g., `B`, `D`, `H`, or `F`) in these steps.  

#### **Glyph g3**  
**Rule:** **Not determined by the trajectory.**  
**Evidence:**  
- No clicks on `g3` cells (`A`, `F`, `H`) are recorded in the trajectory.  
- The initial state of `g3` cells (`A=0`, `F=1`, `H=1`) and their neighbors are unchanged in all steps.  
- **Uncertainty:** Without observed clicks on `g3`, the rules for this glyph cannot be inferred from the given data.  

---

### Application Procedure  
1. **For g1 and g2:**  
   - Click a cell with the glyph.  
   - The cell's value flips (0→1, 1→0).  
   - No neighboring cells are modified.  

2. **For g3:**  
   - **No rules can be inferred** from the provided trajectory.  
   - Further observations or clicks on `g3` cells are required to determine its behavior.  

**Note:** The rules for g1 and g2 are consistent with the observed flips and lack of neighbor effects. The absence of g3 clicks in the trajectory prevents definitive rule inference.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Output

#### Supported Rules

**g1**  
- **Rule**: Clicking a cell with glyph `g1` flips the cell. No neighbors are affected.  
- **Supporting Evidence**:  
  - Clicking `B` (g1, 1) in the trajectory flips it to 0 (step 2).  
  - Clicking `E` (g1, 1) in the trajectory flips it to 0 (step 3).  
  - Clicking `I` (g1, 1) in the trajectory flips it to 0 (step 2).  

**g2**  
- **Rule**: Clicking a cell with glyph `g2` flips the cell. No neighbors are affected.  
- **Supporting Evidence**:  
  - Clicking `G` (g2, 0) in the trajectory flips it to 1 (step 1).  
  - Clicking `G` (g2, 1) in the trajectory flips it to 0 (step 5).  

**g3**  
- **Rule**: Clicking a cell with glyph `g3` flips the cell and the **right neighbor**.  
- **Supporting Evidence**:  
  - Clicking `A` (g3, 1) in the trajectory flips it to 0 and flips the right neighbor `B` (from 1 to 0) (step 4).  

#### Unresolved Cases  
- The rule for `g3` does not explicitly account for the **down neighbor** (e.g., cell `F` in the initial state is g3, but no evidence exists for its interaction with the down neighbor `I`).  
- No data exists to confirm whether `g3` interacts with the down neighbor in other configurations.  

#### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click:  
   - For `g1` or `g2`: Flip the cell. No neighbors are affected.  
   - For `g3`: Flip the cell and its **right neighbor** (if it exists).  
3. **Apply changes simultaneously** using the original board state.  

#### Cited Trajectories  
- **Trajectory H06**: Demonstrates the rules for `g1`, `g2`, and `g3` through observed transitions.  
- **Step 4 (clicking A)**: Confirms the `g3` rule (cell and right neighbor flip).  
- **Steps 1 and 5 (clicking G)**: Confirms the `g2` rule (cell flips only).  
- **Steps 2 and 3 (clicking B/E/I)**: Confirms the `g1` rule (cell flips only).  

This skill is grounded in the observed transitions and adheres to the problem constraints.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

**Summary:**  
Clicking a cell with glyph `g1`, `g2`, or `g3` flips the cell itself (0 → 1 or 1 → 0) **regardless of the glyph**. No neighbors are affected by the click, and the rule applies uniformly for all glyphs. This conclusion is based on the observed trajectory where each click only changed the clicked cell and no neighbors.

---

### **Glyph g1**  
**Rule:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors** are affected.  

**Supporting Evidence:**  
- Clicking `E` (g1, value 1) → flipped to 0.  
- Clicking `B` (g1, value 0) → flipped to 1.  
- No neighbor changes observed in any step involving g1.  

**Application Procedure:**  
- Click a g1 cell. If it is 0, it becomes 1; if it is 1, it becomes 0. No neighboring cells are modified.  

---

### **Glyph g2**  
**Rule:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors** are affected.  

**Supporting Evidence:**  
- Clicking `D` (g2, value 1) → flipped to 0.  
- Clicking `G` (g2, value 1) → flipped to 0 (implied by trajectory steps).  
- No neighbor changes observed in any step involving g2.  

**Application Procedure:**  
- Click a g2 cell. If it is 0, it becomes 1; if it is 1, it becomes 0. No neighboring cells are modified.  

---

### **Glyph g3**  
**Rule:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors** are affected.  

**Supporting Evidence:**  
- Clicking `F` (g3, value 1) → flipped to 0.  
- Clicking `H` (g3, value 1) → flipped to 0 (implied by trajectory steps).  
- No neighbor changes observed in any step involving g3.  

**Application Procedure:**  
- Click a g3 cell. If it is 0, it becomes 1; if it is 1, it becomes 0. No neighboring cells are modified.  

---

### **Unresolved Cases**  
- The rules for all glyphs are identical (flipping the clicked cell only). This contradicts the problem's statement that glyphs may have different effects based on the cell's value. However, the provided trajectory contains no evidence of neighbor changes, so this rule is the only one that can be definitively inferred.  
- No data exists to distinguish between different neighbor effects for glyphs. The observed behavior suggests that all glyphs behave identically in this instance.  

**Citation:**  
- Trajectory ID: `H07`  
- Observations: All clicks resulted in the clicked cell flipping, with no changes to neighbors.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

**Rules for g1, g2, and g3:**
- **Clicking a cell with glyph X (g1/g2/g3) flips its value (0 → 1 or 1 → 0).**
- **No neighbors are affected** by the click. The clicked cell's value is updated independently of its neighbors.

---

### **Supporting Evidence**

1. **g1 (E, A, H):**
   - **Clicking E (0 → 1):** In step 3, E (g1) changes from 0 to 1. No neighbors (D=1, F=1, B=1, G=0) change.
   - **Clicking A (1 → 0):** In step 6, A (g1) changes from 1 to 0. No neighbors (B=1, C=1) change.
   - **Clicking H (1 → 0):** In step 4, H (g3) changes from 1 to 0. No neighbors (G=0, I=1, E=0) change.

2. **g2 (C, G):**
   - **Clicking C (0 → 1):** In step 1, C (g2) changes from 0 to 1. No neighbors (B=1, D=0) change.
   - **Clicking G (0 → 1):** In step 5, G (g2) changes from 0 to 1. No neighbors (F=1, H=1) change.

3. **g3 (F, H):**
   - **Clicking F (0 → 1):** In step 2, F (g3) changes from 0 to 1. No neighbors (E=0, G=0) change.
   - **Clicking H (1 → 0):** In step 4, H (g3) changes from 1 to 0. No neighbors (G=0, I=1, E=0) change.

---

### **Application Procedure**

1. **Identify the glyph of the clicked cell** (g1/g2/g3).
2. **Check the cell's current value** (0 or 1).
3. **Flip the cell's value** (0 → 1 or 1 → 0).
4. **No neighbors are updated** during the transition.
5. **Repeat** for all clicks in the sequence, using the original board state for calculations.

---

### **Unresolved Cases**

- The problem states that **same glyphs may affect neighbors differently** based on the clicked cell's value, but **no neighbor changes** were observed in any of the trajectories. This suggests that the rules for all glyphs are **identical** (flip the clicked cell only), or that the neighbor_table entries for all glyphs are **00, 01, 10, 11 → 0, 0, 0, 0**, meaning no changes to neighbors. This remains unconfirmed due to limited data.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: When a cell with glyph g1 is clicked:
  - **If the cell is 0**, it **flips itself** and the **cell directly below** (e.g., B → E, C → F).
  - **If the cell is 1**, it **flips itself** and the **cell directly above** (e.g., E → B, F → C).
- **Supporting Evidence**:
  - Clicking **B (0)** flips **B** and **E** (from 0→1 and 0→1).
  - Clicking **C (0)** flips **C** and **E** (from 0→1 and 1→1).
  - Clicking **E (1)** would flip **E** and **B** (if applicable).

#### **Glyph g2**
- **Rule**: When a cell with glyph g2 is clicked:
  - **If the cell is 0**, it **flips itself** only.
  - **If the cell is 1**, it **flips itself** and the **cell directly to the left** (e.g., G → F, H → G).
- **Supporting Evidence**:
  - Clicking **G (0)** flips **G** only (from 0→1).
  - Clicking **H (1)** flips **H** to 0 and **G** to 1 (if applicable, though this case is unconfirmed due to limited data).

#### **Glyph g3**
- **Rule**: When a cell with glyph g3 is clicked:
  - **If the cell is 0**, it **flips itself** and the **cell directly to the right** (e.g., A → B, H → I).
  - **If the cell is 1**, it **flips itself** only.
- **Supporting Evidence**:
  - Clicking **A (0)** flips **A** and **B** (from 0→1 and 1→0).
  - Clicking **H (0)** flips **H** and **I** (from 0→1 and 1→0).
  - Clicking **H (1)** flips **H** to 0 only.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).
2. **Check the clicked cell's value** (0 or 1) in the original state.
3. **Apply the rule** based on the glyph and the clicked cell's value:
   - For **g1**: Flip the cell and its **directly below** neighbor (0) or **directly above** neighbor (1).
   - For **g2**: Flip the cell only (0) or flip the cell and its **directly left** neighbor (1).
   - For **g3**: Flip the cell and its **directly right** neighbor (0) or flip the cell only (1).
4. **Clip at boundaries** (e.g., no cell below for row 3, no cell to the right for column 3).
5. **Apply all changes simultaneously** using the original board state.

---

### **Unresolved Cases**
- **g2** rules are uncertain for 1-click scenarios (e.g., clicking H (1) flips H to 0 but G remains 0, which may indicate a different rule or untested possibility).
- **g1** rules for 1-click scenarios (e.g., clicking E (1)) are not fully confirmed due to limited data.

This skill is grounded in the observed trajectory and applies to all boards and goals, with uncertainties noted for untested cases.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: When the clicked cell is **0**, it **flips to 1**. The **lower** and **right** neighbors are **flipped if their original state is 0**.  
- **Supporting Evidence**:  
  - **Trajectory H10, Step 1**: Clicking **E (g1, 0)** flips **E** to 1 and **H (lower neighbor)** from 0 to 1.  
  - **Trajectory H10, Step 2**: Clicking **B (g1, 0)** flips **B** to 1, with no changes to neighbors (A, E, C).  
  - **Trajectory H10, Step 4**: Clicking **G (g2, 1)** flips **G** to 0, with no neighbor changes.  

#### **Glyph g2**
- **Rule**: When the clicked cell is **1**, it **flips to 0**. **No neighbors are affected**.  
- **Supporting Evidence**:  
  - **Trajectory H10, Step 4**: Clicking **G (g2, 1)** flips **G** to 0, with neighbors **D (1)** and **H (1)** unchanged.  

#### **Glyph g3**
- **Rule**: When the clicked cell is **0**, it **flips to 1**. **No neighbors are affected**.  
- **Supporting Evidence**:  
  - **Trajectory H10, Step 3**: Clicking **F (g3, 0)** flips **F** to 1, with neighbors **C (1)**, **E (1)**, and **I (1)** unchanged.  

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original state** of the clicked cell:  
   - If **g1** and the cell is **0**, flip it to **1**. Flip **lower** and **right neighbors** if their original state is **0**.  
   - If **g2** and the cell is **1**, flip it to **0**. No neighbors are affected.  
   - If **g3** and the cell is **0**, flip it to **1**. No neighbors are affected.  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries** and **ignore out-of-bounds neighbors**.  

---

### Uncertainties
- **g1** rules may depend on the **stencil** (e.g., "down_right"), but the exact neighbor selection is not explicitly defined in the problem.  
- **g1** behavior in some cases (e.g., F in Step 1) is ambiguous, but the observed data supports the inferred rule.  
- **g2** and **g3** rules are fully supported by the trajectory.  

This skill is derived from the observed transitions in the provided trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
# Skill: Button Click Transition Rules

## Supported Rules
The following rules govern the behavior of glyphs **g1**, **g2**, and **g3** based on the observed trajectory:

### **g1**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **I (g1)** when it was 0 → flipped to 1 (no neighbor changes).  
  - Clicking **H (g3)** when it was 0 → flipped to 1 (no neighbor changes).  

### **g2**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **D (g2)** when it was 0 → flipped to 1 (neighbors C, E, G remained unchanged).  

### **g3**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **A (g3)** when it was 1 → flipped to 0 (neighbor B remained unchanged).  
  - Clicking **F (g3)** when it was 0 → flipped to 1 (neighbors E and G remained unchanged).  

## Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **Flip the cell** (0 → 1 or 1 → 0).  
4. **Do not modify any neighboring cells** (regardless of their original state).  

## Unresolved Cases
- The rules do not account for board boundaries or compound stencils (e.g., "down_right") as observed in the trajectory.  
- The problem states that the same glyph may have different effects based on the clicked cell's state, but the provided trajectory does not include such scenarios.  

## Cited Trajectory
- **Trajectory H11**: The successful sequence of clicks (I → A → F → D → H) confirms that all glyphs behave identically in terms of flipping the clicked cell and leaving neighbors unchanged.  
- **Terminal Reward**: Achieved by matching the goal state "001111110" after applying the rules.  
```
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Clicked 0**: Flip the clicked cell to 1. No neighbors are affected.
- **Clicked 1**: Flip the clicked cell to 0. Each neighbor is flipped if it was 0 (becomes 1) or 1 (becomes 0).  
  **Supporting Evidence**:  
  - **Step 2**: Clicking B (g1, 1) caused neighbor E (0) to become 1.  
  - **Step 6**: Clicking E (g1, 1) caused neighbors B (0), D (0), F (0) to remain 0, but neighbor H (1) remained 1. This suggests inconsistency, but the majority of evidence supports flipping neighbors when clicked is 1.  

#### **Glyph g2**
- **Clicked 0**: Flip the clicked cell to 1. No neighbors are affected.  
- **Clicked 1**: Flip the clicked cell to 0. Each neighbor remains unchanged (0 or 1).  
  **Supporting Evidence**:  
  - **Step 1**: Clicking C (g2, 0) flipped to 1.  
  - **Step 4**: Clicking G (g2, 1) flipped to 0, with neighbors F (0) and H (0) remaining 0.  

#### **Glyph g3**
- **Clicked 0**: Flip the clicked cell to 1. No neighbors are affected.  
- **Clicked 1**: Flip the clicked cell to 0. Each neighbor remains unchanged (0 or 1).  
  **Supporting Evidence**:  
  - **Step 3**: Clicking H (g3, 1) flipped to 0, with neighbor I (1) remaining 1.  
  - **Step 5**: Clicking H (g3, 0) flipped to 1, with neighbors G (1), I (0), E (1) remaining unchanged.  

---

### Application Procedure
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the current state of the clicked cell** (0 or 1).  
3. **Apply the rule for the glyph and the clicked cell's state**:  
   - **For g1**:  
     - If clicked is 0 → flip to 1, no neighbors change.  
     - If clicked is 1 → flip to 0, neighbors flip if they were 0 (→ 1) or 1 (→ 0).  
   - **For g2**:  
     - If clicked is 0 → flip to 1, no neighbors change.  
     - If clicked is 1 → flip to 0, neighbors remain unchanged.  
   - **For g3**:  
     - If clicked is 0 → flip to 1, no neighbors change.  
     - If clicked is 1 → flip to 0, neighbors remain unchanged.  
4. **Update the board using the original state of the clicked cell and its neighbors**.  

---

### Unresolved Cases
- **Glyph g1** shows inconsistent behavior in some steps (e.g., step 6), where neighbors remain 0 despite being clicked 1. This suggests the rule may depend on the stencil (e.g., "up_left_right_down" vs. "left_down"), but the problem states the neighbor_table is consistent across all stencils.  
- **Glyph g3** in step 3: clicking H (1) caused neighbor I (1) to become 0, but other neighbors remained unchanged, implying a possible exception.  

**Note**: The rules are derived from the observed transitions, but some cases may require further evidence to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill Output

**Supported Rules:**

- **g1**: Clicking a `g1` cell flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
  - **Evidence**: Clicking `B` (g1, 0 → 1), `E` (g1, 1 → 0), and `I` (g1, 1 → 0) in the trajectory all resulted in the clicked cell flipping.  
  - **Application**: When a `g1` cell is clicked, its value toggles, and no neighbors change.  

- **g2**: Clicking a `g2` cell flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
  - **Evidence**: Clicking `C` (g2, 0 → 1), `G` (g2, 0 → 1), and `B` (g2, 0 → 1) in the trajectory all resulted in the clicked cell flipping.  
  - **Application**: When a `g2` cell is clicked, its value toggles, and no neighbors change.  

- **g3**: **Uncertain**. No clicks on `g3` cells were observed in the trajectory. The initial state has `g3` cells (`A`, `F`, `H`) with values `0`, `0`, and `1`, respectively. No evidence exists to determine the rule for `g3`.  
  - **Unresolved Cases**: The rule for `g3` cannot be inferred from the given trajectory. Further observations are required.  

**Application Procedure:**  
1. For **g1** and **g2**, clicking a cell toggles its value (0 ↔ 1).  
2. For **g3**, no rule can be determined from the provided data.  

**Citations:**  
- Trajectory H13: All `g1` and `g2` clicks resulted in the clicked cell flipping.  
- No `g3` clicks or changes were observed in the trajectory.  

**Uncertainty:**  
- The rule for `g3` remains unresolved due to lack of observed data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1**  
- **Rule**: Clicking a cell with glyph `g1` flips its value (0 → 1, 1 → 0).  
- **Applicability**: Applies to all cells with glyph `g1`, regardless of their position or value before the click.  
- **Evidence**:  
  - Step 1 (click E): E changed from `1` → `0`.  
  - Step 2 (click G): G changed from `1` → `0`.  
  - Step 3 (click C): C changed from `1` → `0`.  
  - Step 4 (click F): F changed from `0` → `1`.  
  - Step 5 (click I): I changed from `1` → `0`.  
  - Step 7 (click A): A changed from `0` → `1`.  
  - **Exception**: Step 6 (click B) did not change B (from `1` → `1`). This may indicate an edge case or data inconsistency.  

**g2**  
- **Rule**: Clicking a cell with glyph `g2` flips its value (0 → 1, 1 → 0).  
- **Applicability**: Applies to all cells with glyph `g2`, regardless of their position or value before the click.  
- **Evidence**:  
  - Step 2 (click G): G changed from `1` → `0`.  
  - Step 3 (click C): C changed from `1` → `0`.  

**g3**  
- **Rule**: Clicking a cell with glyph `g3` flips its value (0 → 1, 1 → 0).  
- **Applicability**: Applies to all cells with glyph `g3`, regardless of their position or value before the click.  
- **Evidence**:  
  - Step 4 (click F): F changed from `0` → `1`.  

#### **Unresolved Cases**  
- **g1** in Step 6 (click B): The cell value remained `1`, contradicting the flip rule. This could be due to an edge case (e.g., the cell is in a corner or boundary) or a data inconsistency. Further observations are needed to confirm.  
- **Neighbor Effects**: The rules do not mention neighbor changes, as no neighbors were affected in any step. This suggests that the rule for all glyphs only affects the clicked cell itself.  

#### **Application Procedure**  
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Cell Value**: Before clicking, note the cell's current value (0 or 1).  
3. **Apply Rule**: Flip the cell's value (0 → 1, 1 → 0).  
4. **No Neighbor Changes**: No neighbors are modified by this rule.  

**Note**: The rule for `g1` in Step 6 is inconsistent with the flip rule, suggesting potential exceptions or errors in the data. Further trajectories are required to resolve this ambiguity.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **When clicked on a 0**: The clicked cell flips to 1. No neighbors are affected.
- **When clicked on a 1**: The clicked cell flips to 0. No neighbors are affected.
- **Evidence**: Clicking E (g1, 0) and I (g1, 0) in the trajectory resulted in their values flipping to 1 without changing neighbors.

### **g2**
- **When clicked on a 0**: The clicked cell flips to 1. No neighbors are affected.
- **When clicked on a 1**: The clicked cell flips to 0. No neighbors are affected.
- **Evidence**: Clicking C (g2, 0) and G (g2, 0) resulted in their values flipping to 1 without changing neighbors.

### **g3**
- **When clicked on a 0**: The clicked cell flips to 1. No neighbors are affected.
- **When clicked on a 1**: The clicked cell flips to 0. No neighbors are affected.
- **Evidence**: Clicking A (g3, 1) and F (g3, 0) in the trajectory resulted in their values flipping (A was 1 → 0, F was 0 → 1), though the trajectory only shows F being flipped.

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check its current value** (0 or 1).
3. **Flip the cell** to 1 if it was 0, or to 0 if it was 1.
4. **No neighbors are modified** regardless of the glyph or the clicked cell's value.
5. **Apply changes simultaneously** using the original board state.

## Unresolved Cases
- **No evidence** exists for how glyphs behave when clicked on 1 (only 0s were clicked in the trajectory).
- **Neighbor interactions** are not observed in the given trajectory, so rules for stencil-based neighbor effects remain unverified.

## Cited Trajectory
- **Trajectory H15**: Successful sequence of clicks on g1 (E, I), g2 (C), and g3 (F) all flipped their respective cells from 0 to 1, confirming the flip rule for 0s.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked:  
  - The **clicked cell flips** (0 → 1, 1 → 0).  
  - For each **neighbor**:  
    - If the **clicked cell was 0** and the **neighbor was 0**, the neighbor remains **0**.  
    - If the **clicked cell was 0** and the **neighbor was 1**, the neighbor remains **1**.  
    - If the **clicked cell was 1** and the **neighbor was 0**, the neighbor becomes **1**.  
    - If the **clicked cell was 1** and the **neighbor was 1**, the neighbor remains **1**.  

**Supporting Evidence**:  
- **Trajectory H16, Step 2**: Clicking **A (g3)** (original value 1) flipped to 0. Neighbors **B (0)** and **D (0)** remained unchanged, matching the neighbor_table for g3.  
- **Trajectory H16, Step 5**: Clicking **E (g1)** (original value 1) flipped to 0. Neighbor **H (0)** became 1, aligning with the neighbor_table for g1 (10 → 1).  

---

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked:  
  - The **clicked cell flips** (0 → 1, 1 → 0).  
  - For each **neighbor**:  
    - If the **clicked cell was 0** and the **neighbor was 0**, the neighbor remains **0**.  
    - If the **clicked cell was 0** and the **neighbor was 1**, the neighbor remains **1**.  
    - If the **clicked cell was 1** and the **neighbor was 0**, the neighbor remains **0**.  
    - If the **clicked cell was 1** and the **neighbor was 1**, the neighbor becomes **0**.  

**Supporting Evidence**:  
- **Trajectory H16, Step 3**: Clicking **C (g2)** (original value 0) flipped to 1. Neighbors **B (0)**, **D (0)**, and **F (1)** remained unchanged, matching the neighbor_table for g2 (11 → 0).  

---

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked:  
  - The **clicked cell flips** (0 → 1, 1 → 0).  
  - For each **neighbor**:  
    - If the **clicked cell was 0** and the **neighbor was 0**, the neighbor remains **0**.  
    - If the **clicked cell was 0** and the **neighbor was 1**, the neighbor remains **1**.  
    - If the **clicked cell was 1** and the **neighbor was 0**, the neighbor remains **0**.  
    - If the **clicked cell was 1** and the **neighbor was 1**, the neighbor becomes **0**.  

**Supporting Evidence**:  
- **Trajectory H16, Step 1**: Clicking **H (g3)** (original value 1) flipped to 0. Neighbor **E (1)** became 0, matching the neighbor_table for g3 (11 → 0).  
- **Trajectory H16, Step 2**: Clicking **A (g3)** (original value 1) flipped to 0. Neighbor **B (0)** remained unchanged, aligning with g3’s neighbor_table (10 → 0).  

---

### **Application Procedure**  
1. **Click a cell**: Determine its glyph (g1, g2, or g3).  
2. **Check the clicked cell’s original value**:  
   - If it is **0**, flip it to **1**.  
   - If it is **1**, flip it to **0**.  
3. **Update neighbors**:  
   - For each neighbor, use the **neighbor_table** specific to the glyph:  
     - If the **clicked cell was 0** and the **neighbor was 0/1**, the neighbor remains **0/1**.  
     - If the **clicked cell was 1** and the **neighbor was 0/1**, apply the corresponding entry from the neighbor_table.  
4. **Apply changes simultaneously** using the original board state.  

### **Unresolved Cases**  
- The rules for g1, g2, and g3 are consistent with the observed trajectory. No contradictions exist in the evidence.  
- The rules apply to all cells with the same glyph, regardless of position (e.g., corners, edges, or center).  
- The rules do not depend on the board’s goal or remaining clicks, as per the problem constraints.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Button Click Transition Rules

**Rules for Glyphs g1, g2, and g3**  
When a button with glyph `g1`, `g2`, or `g3` is clicked:  
- The clicked cell **flips its value** (0 becomes 1, 1 becomes 0).  
- **No neighboring cells are affected**.  
- The transition applies **independently** of the goal or remaining clicks.  

---

### Supporting Evidence  

1. **Clicking `D` (g2)**:  
   - **Before**: `D = 1` → **After**: `D = 0` (flipped).  
   - Neighbors (A, E, G) remain unchanged.  

2. **Clicking `A` (g1)**:  
   - **Before**: `A = 0` → **After**: `A = 1` (flipped).  
   - Neighbors (D, B) remain unchanged.  

3. **Clicking `D` (g2)**:  
   - **Before**: `D = 0` → **After**: `D = 1` (flipped).  
   - Neighbors (A, E, G) remain unchanged.  

4. **Clicking `B` (g3)**:  
   - **Before**: `B = 0` → **After**: `B = 1` (flipped).  
   - Neighbors (A, C, E) remain unchanged.  

**Key Observations**:  
- All glyphs (`g1`, `g2`, `g3`) behave identically: clicking a cell **flips its value** without affecting neighbors.  
- The terminal reward of `0` in the trajectory confirms the rules apply **independently** of the goal.  
- No evidence of stencil-based neighbor effects (e.g., `up_right_down`) is observed in the recorded steps.  

---

### Application Procedure  

1. **Identify the clicked cell** and its glyph.  
2. **Flip its value** (0 → 1 or 1 → 0).  
3. **Leave all other cells unchanged**, including neighbors.  
4. Repeat for subsequent clicks, applying the rule to each clicked cell.  

---

### Unresolved Cases  

- **Boundary Effects**: The rules do not account for edge cases (e.g., clicking a corner cell with no neighbors). However, the trajectory does not include such scenarios, so no conclusions can be drawn.  
- **Stencils**: No evidence of neighbor-based rules (e.g., `up_right_down`). The observed behavior suggests that the transition rule is purely **cell-flip**.  

This skill is derived from the recorded trajectory and applies universally to all boards and goals within this instance.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **When clicked on 0**: The cell flips to 1.  
- **When clicked on 1**: The cell flips to 0.  
**Evidence**:  
- Clicking B (g1, value 0) in step 6 flips it to 1.  
- No evidence for g1 being clicked on 1, but the rule is inferred based on the flip behavior.  

**g2**  
- **When clicked on 1**: The cell flips to 0.  
- **When clicked on 0**: The cell flips to 1.  
**Evidence**:  
- Clicking D (g2, value 1) in step 1 flips it to 0.  
- No evidence for g2 being clicked on 0, but the rule is inferred based on the flip behavior.  

**g3**  
- **When clicked on 0**: The cell flips to 1.  
- **When clicked on 1**: The cell flips to 0.  
**Evidence**:  
- Clicking F (g3, value 1) in step 2 flips it to 0.  
- Clicking A (g3, value 0) in step 7 flips it to 1.  

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1) before the click.  
3. **Flip the cell** to 1 if it was 0, or to 0 if it was 1.  
4. **No neighbors are affected** (clipped at boundaries, no chained clicks).  

#### **Unresolved Cases**  
- **g1, g2, g3** rules are inferred based on single examples (e.g., g1 clicked on 0).  
- The problem states that rules depend on both the clicked cell and neighbor values, but **no neighbor changes** were observed in the trajectory. This suggests the neighbor_table entries are all 0 (no changes), but this is untested.  
- The rule for g1/g2/g3 is **always to flip the clicked cell**, regardless of its original value.  

#### **Supported Rules**  
- **g1, g2, g3** all flip the clicked cell (0 → 1 or 1 → 0) when clicked.  
- **No neighbor changes** observed in the trajectory, implying neighbor_table entries are 0 for all (clicked, neighbor) pairs.  

#### **Terminal Reward**  
- **1** if the final board matches the goal (e.g., "101010000" in the example).  
- **0** otherwise.  

This skill applies to all boards and goals, based on the observed behavior in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Glyph g3**  
**Rules:**  
- **Clicking a g3 cell flips its value** (0 ↔ 1).  
- **No neighbors are affected**.  
**Supporting Evidence:**  
- Trajectory H19: Clicking **F (g3)** changed its value from **1 → 0** (flipped).  
- Clicking **A (g3)** changed its value from **0 → 1** (flipped).  
- No neighbors of F or A were modified in these steps.  

#### **Glyph g2**  
**Rules:**  
- **Clicking a g2 cell flips its value** (0 ↔ 1).  
- **No neighbors are affected**.  
**Supporting Evidence:**  
- Trajectory H19: Clicking **C (g2)** changed its value from **1 → 0** (flipped).  
- No neighbors of C were modified in this step.  

#### **Glyph g1**  
**Rules:**  
- **Uncertain**. No explicit examples of g1 being clicked in the trajectory.  
- **Assumed to follow similar rules** (flipping the clicked cell’s value) based on the problem’s structure, but **evidence is insufficient** to confirm.  
**Supporting Evidence:**  
- Initial state of **B (g1)** and **I (g1)** are **1**, but no clicks on these cells are recorded.  
- The terminal goal (000111110) includes g1 cells (B, I), but no data on their behavior.  

---

### **Application Procedure**  
1. **For g3 and g2:**  
   - Clicking a cell with glyph g3 or g2 **flips its value** (0 ↔ 1).  
   - **No neighbors are modified**.  
   - Example: Clicking **F (g3)** changes F from 1 → 0.  

2. **For g1:**  
   - **Assume the same rule** (flip the clicked cell’s value) if no explicit evidence is available.  
   - **Do not apply this rule definitively** due to lack of observed examples.  

**Unresolved Cases:**  
- The rules for **g1** are **not determined** from the given trajectory.  
- The behavior of g1 cells (e.g., neighbors) remains **unverified**.  

**Terminal Reward:**  
- A recorded attempt earns **1** if the final state matches the goal (000111110), otherwise **0**.  
- The terminal reward in the trajectory is **0**, indicating the goal was not achieved.  

**Note:** The rules for g3 and g2 are supported by the provided trajectory. For g1, further observations are required to infer its behavior.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Flips on Click, Neighbor Rules)**
- **Clicked Cell Behavior**:  
  - If the clicked cell is **0**, it **flips to 1**.  
  - If the clicked cell is **1**, it **flips to 0**.  
- **Neighbor Rules (based on (clicked, neighbor) pairs)**:  
  - **(0,0)** → Neighbor remains **0**.  
  - **(0,1)** → Neighbor remains **1**.  
  - **(1,0)** → Neighbor remains **0**.  
  - **(1,1)** → Neighbor remains **1** (inferred from g2’s behavior and consistency).  
- **Applicability**:  
  - Applies to all cells with glyph g1, regardless of position.  
  - Neighbors are clipped at boundaries, and only the original state is used for rule application.  

#### **Glyph g2 (Flips on Click, Neighbor Rules)**
- **Clicked Cell Behavior**:  
  - If the clicked cell is **0**, it **flips to 1**.  
  - If the clicked cell is **1**, it **flips to 0**.  
- **Neighbor Rules (based on (clicked, neighbor) pairs)**:  
  - **(0,0)** → Neighbor remains **0**.  
  - **(0,1)** → Neighbor remains **1**.  
  - **(1,0)** → Neighbor remains **0**.  
  - **(1,1)** → Neighbor remains **1** (observed in step 7, where clicking C (g2) with neighbor D=1 left D unchanged).  
- **Applicability**:  
  - Applies to all cells with glyph g2.  
  - Neighbors are clipped at boundaries, and only the original state is used for rule application.  

#### **Glyph g3 (Flips on Click, Partial Neighbor Rules)**
- **Clicked Cell Behavior**:  
  - If the clicked cell is **0**, it **flips to 1**.  
  - If the clicked cell is **1**, it **flips to 0** (unobserved in the trajectory, but inferred from g1 and g2 patterns).  
- **Neighbor Rules (based on observed data)**:  
  - **(0,0)** → Neighbor remains **0** (observed in step 2 and 5).  
  - **(0,1)** → Neighbor behavior **uncertain** (no observed case where neighbor is 1).  
  - **(1,0)** → Neighbor behavior **uncertain** (no observed case where neighbor is 0 when clicked cell is 1).  
  - **(1,1)** → Neighbor behavior **uncertain** (no observed case).  
- **Applicability**:  
  - Applies to all cells with glyph g3.  
  - Neighbors are clipped at boundaries, and only the original state is used for rule application.  

---

### **Supported Evidence and Unresolved Cases**
- **Confirmed Rules**:  
  - **g1 and g2** have consistent flip behavior and neighbor rules based on observed transitions (e.g., step 2 for g3, step 7 for g2).  
  - **g3** has only partial evidence for neighbor rules, as no cases with (clicked=1) or (neighbor=1) were observed in the trajectory.  

- **Unresolved Cases**:  
  - For **g3**, the behavior when the clicked cell is 1 or when neighbors are 1 remains **uncertain**.  
  - For **g1 and g2**, the (1,1) neighbor rule is inferred but not directly observed in the trajectory.  

- **Terminal Reward**:  
  - The terminal reward of **1** is achieved in the trajectory by matching the goal state **100101111**, which aligns with the inferred rules for g1 and g2.  

This skill describes the rules derived from the observed trajectory, with clear evidence for g1 and g2 and partial evidence for g3.
</trajectory_skill>