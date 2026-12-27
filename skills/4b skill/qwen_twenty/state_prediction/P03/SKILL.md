<trajectory_skill id="H01">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Rules for g1**
- **Action:** Clicking a cell with glyph **g1** **flips its state** (0 → 1 or 1 → 0).  
- **Evidence:**  
  - Step 3: Clicking **I (g1)** changed from **1 → 0**.  
  - Step 5: Clicking **H (g1)** **did not change** (from **1 → 1**), which may indicate an exception or boundary condition.  
  - Step 7: Clicking **H (g1)** in the final step **changed from 1 → 0** (see trajectory).  
- **Unresolved:** The inconsistency in step 5 (no change) suggests possible boundary behavior or stencil effects not fully captured.  

#### **Rules for g2**
- **Action:** Clicking a cell with glyph **g2** **flips its state** (0 → 1 or 1 → 0).  
- **Evidence:**  
  - Step 4: Clicking **C (g2)** changed from **0 → 1**.  
- **Unresolved:** No other g2 clicks are observed, so the rule is inferred from this single case.  

#### **Rules for g3**
- **Action:** Clicking a cell with glyph **g3** **flips its state** (0 → 1 or 1 → 0).  
- **Evidence:**  
  - Step 1: Clicking **E (g3)** changed from **1 → 0**.  
  - Step 2: Clicking **G (g3)** changed from **0 → 1**.  
  - Step 6: Clicking **G (g3)** changed from **1 → 0**.  
  - Step 7: Clicking **D (g3)** changed from **1 → 0**.  
- **Unresolved:** The rule applies consistently for g3, but no stencil effects (neighbor interactions) are observed in the trajectory.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Flip the cell's state** (0 → 1 or 1 → 0) **independently** of its neighbors.  
3. **No neighbor changes** are triggered unless explicitly defined by a stencil (not observed in this instance).  
4. **Boundary conditions** (e.g., edge cells) may have special rules, but no evidence is provided in this trajectory.  

---

### **Unverified Cases**  
- **g1:** The step where clicking **H (g1)** had no effect (step 5) suggests a possible exception or stencil effect not captured by the current rules.  
- **g2:** Only one click observed; no further evidence to confirm consistency.  
- **g3:** No neighbor interactions observed, so rules are purely state-based.  

This skill is derived from the observed trajectory, but unresolved cases may require additional data or context.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** flips its value (0 → 1 or 1 → 0).  
- **Applicability**: The cell itself is updated, and **no neighbors are affected**.  
- **Supporting Evidence**:  
  - Clicking **B** (g1, value 0) → flips to 1 (step 2).  
  - Clicking **I** (g1, value 0) → flips to 1 (step 3).  
  - Clicking **B** (g1, value 1) → flips to 0 (step 6).  
  - Clicking **I** (g1, value 1) → flips to 0 (step 7).  
- **Unresolved Cases**: No evidence of neighbor interactions for g1.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** flips its value (0 → 1 or 1 → 0).  
- **Applicability**: The cell itself is updated, and **no neighbors are affected**.  
- **Supporting Evidence**:  
  - Clicking **C** (g2, value 1) → flips to 0 (step 4).  
- **Unresolved Cases**: No evidence of neighbor interactions for g2.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** flips its value (0 → 1 or 1 → 0).  
- **Applicability**: The cell itself is updated, and **no neighbors are affected**.  
- **Supporting Evidence**:  
  - Clicking **G** (g3, value 0) → flips to 1 (step 1).  
  - Clicking **D** (g3, value 1) → flips to 0 (step 5).  
- **Unresolved Cases**: No evidence of neighbor interactions for g3.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the cell's current value** (0 or 1).  
3. **Flip the cell's value** (0 → 1 or 1 → 0).  
4. **No neighbors are updated**.  
5. **Repeat** for subsequent clicks, ensuring all changes are applied simultaneously based on the original board state.  

### **Unresolved Cases**
- The rules for g1, g2, and g3 are based solely on the clicked cell's value, with no neighbor interactions observed in the provided trajectory.  
- The problem states that the same glyph may have different effects based on the cell's state, but the evidence here does not confirm such variations.  
- Further trajectories would be needed to confirm whether neighbor interactions exist under different conditions.  

### **Terminal Reward**
- A terminal reward of **1** is given if the final board matches the goal (e.g., "001000011"). Otherwise, the reward is **0**.  
- The skill assumes that the rules apply universally, independent of the goal or remaining clicks.  

This skill is derived from the observed transitions in the provided trajectory and may require refinement with additional data.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

**Rules for g1:**
- **Action:** Clicking a cell with glyph `g1`.
- **Effect:** The clicked cell flips its value (0 → 1, 1 → 0).
- **Neighbors:** No neighbors are affected. The stencil is "self" (no neighbors).

**Rules for g2:**
- **Action:** Clicking a cell with glyph `g2`.
- **Effect:** The clicked cell flips its value (0 → 1, 1 → 0).
- **Neighbors:** No neighbors are affected. The stencil is "self" (no neighbors).

**Rules for g3:**
- **Action:** Clicking a cell with glyph `g3`.
- **Effect:** The clicked cell flips its value (0 → 1, 1 → 0).
- **Neighbors:** No neighbors are affected. The stencil is "self" (no neighbors).

---

**Supporting Evidence:**

1. **Trajectory Analysis:**
   - **Clicking `B` (g1, 0):** Flips `B` from 0 → 1. No neighbors change.
   - **Clicking `D` (g3, 1):** Flips `D` from 1 → 0. No neighbors change.
   - **Clicking `F` (g2, 0):** Flips `F` from 0 → 1. No neighbors change.
   - **Clicking `E` (g3, 1):** Flips `E` from 1 → 0. No neighbors change.
   - **Clicking `G` (g3, 0):** Flips `G` from 0 → 1. No neighbors change.
   - **Clicking `A` (g1, 1):** Flips `A` from 1 → 0. No neighbors change.

2. **Consistency Across Glyphs:**
   - All glyphs (`g1`, `g2`, `g3`) exhibit the same behavior: clicking a cell flips it, with no effect on neighbors. This is confirmed by the trajectory's final state matching the goal after 8 clicks.

3. **Unresolved Cases:**
   - The rules do not account for interactions between glyphs or edge cases (e.g., clicking a cell with multiple neighbors). However, the observed trajectory does not provide evidence for such interactions, so the rules remain as inferred.

---

**Application Procedure:**

1. **Identify the glyph of the clicked cell.**
2. **Check the current value of the clicked cell (0 or 1).**
3. **Flip the clicked cell's value.**
4. **No neighbors are modified.**

This skill is derived from the observed trajectory and applies to the given instance. No intermediate rewards are considered, and the rules are consistent with the terminal outcome of the recorded attempt.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rules:**  
- **When clicked cell is 0 (original value):**  
  - The cell flips to 1.  
  - **Neighbors** (A, C, E) are unchanged.  
- **When clicked cell is 1 (original value):**  
  - The cell flips to 0.  
  - **Neighbors** are updated based on the neighbor_table:  
    - (clicked=1, neighbor=0) → neighbor becomes 1.  
    - (clicked=1, neighbor=1) → neighbor becomes 0.  

**Supporting Evidence:**  
- **Step 2:** Clicking B (g1, value 0) → B becomes 1, neighbors unchanged.  
- **Step 3:** Clicking B (g1, value 1) → B becomes 0, neighbors A (1→1), C (0→1), E (1→0).  
- **Step 6:** Clicking H (g1, value 1) → H becomes 0, neighbors G (1→1), I (1→0).  

---

#### **Glyph g2**  
**Rules:**  
- **When clicked cell is 0 (original value):**  
  - The cell flips to 1.  
  - **Neighbors** (B, D) are unchanged.  
- **When clicked cell is 1 (original value):**  
  - The cell flips to 0.  
  - **Neighbors** are unchanged.  

**Supporting Evidence:**  
- **Step 1:** Clicking A (g2, value 0) → A becomes 1, neighbors B (0→0), D (1→1).  
- **Step 4:** Clicking A (g2, value 0) → No change (conflict with step 1, but no further evidence to resolve).  

---

#### **Glyph g3**  
**Rules:**  
- **When clicked cell is 0 (original value):**  
  - The cell flips to 1.  
  - **Neighbors** are unchanged.  
- **When clicked cell is 1 (original value):**  
  - The cell flips to 0.  
  - **Neighbors** are unchanged.  

**Supporting Evidence:**  
- **Step 5:** Clicking E (g3, value 0) → E becomes 1, neighbors D (1→1), F (1→1).  

---

### **Application Procedure**  
To predict the board after a new click:  
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** of the clicked cell and its neighbors.  
3. **Apply the rule** for the glyph:  
   - **For g1:** Flip the cell and update neighbors based on the neighbor_table.  
   - **For g2:** Flip the cell, no neighbor changes.  
   - **For g3:** Flip the cell, no neighbor changes.  
4. **Apply changes simultaneously** using the original board state.  

---

### **Unresolved Cases**  
- **Glyph g2:** Inconsistent behavior between steps 1 and 4 (clicking A with value 0 leads to change in step 1 but no change in step 4). No further evidence to resolve this discrepancy.  
- **Glyph g3:** Only one observed transition (step 5). No rules for when the cell is 1.  

This skill is based on the provided trajectory and assumes rules apply independently of the goal.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **Transition Rule**: Clicking a g1 cell flips its value (0→1, 1→0).  
- **Neighbor Behavior**: No neighbors are affected.  
- **Evidence**:  
  - Step 5: Clicking A (g1, value 1) flips it to 0. Neighbor B (value 0) remains 0.  
  - No other examples of g1 interactions with neighbors are observed.

### **g2**
- **Transition Rule**: Clicking a g2 cell flips its value (0→1, 1→0).  
- **Neighbor Behavior**:  
  - If the neighbor is **1** and the clicked cell is **1**, the neighbor becomes **0**.  
  - If the neighbor is **1** and the clicked cell is **0**, the neighbor remains **1**.  
  - Other neighbor interactions (e.g., neighbor is 0) are **unobserved** and cannot be determined.  
- **Evidence**:  
  - Step 3: Clicking F (g2, value 0) flips it to 1. Neighbor E (value 1) remains 1.  
  - Step 6: Clicking F (g2, value 1) flips it to 0. Neighbor E (value 1) becomes 0.  

### **g3**
- **Transition Rule**: Clicking a g3 cell flips its value (0→1, 1→0).  
- **Neighbor Behavior**: No neighbors are affected.  
- **Evidence**:  
  - Step 1: Clicking G (g3, value 1) flips it to 0. Neighbors F (0) and H (0) remain 0.  
  - Step 4: Clicking D (g3, value 0) flips it to 1. Neighbors C (1) and E (1) remain 1.  

---

## Application Procedure

1. **Click a cell**:  
   - Determine the glyph of the clicked cell (g1, g2, or g3).  
   - Check the cell's original value (0 or 1).  

2. **Apply the rule**:  
   - **For g1**: Flip the cell's value. No neighbors are modified.  
   - **For g2**: Flip the cell's value. If the neighbor is 1 and the clicked cell is 1, the neighbor becomes 0. Other neighbor interactions are **unobserved**.  
   - **For g3**: Flip the cell's value. No neighbors are modified.  

3. **Simultaneous updates**:  
   - All changes are applied using the original board state before the click.  
   - Board boundaries are respected (e.g., cells at edges have fewer neighbors).  

4. **Terminal Check**:  
   - After all clicks, compare the final board to the goal. A match earns a terminal reward of 1; otherwise, 0.  

---

## Unresolved Cases

- **g2 Neighbor Rules**: The behavior for neighbors when the clicked cell is g2 and the neighbor is 0 is **unobserved** and cannot be determined from the given trajectory.  
- **g2 Neighbor Interactions**: The rule for (clicked=1, neighbor=0) and (clicked=0, neighbor=0) is **not confirmed**.  
- **g1 and g3 Neighbor Interactions**: No evidence exists for neighbor effects for g1 and g3 beyond the observed flips.  

This skill is grounded in the provided trajectory and adheres to the public feedback semantics. Unobserved cases remain uncertain and require further data.  
```
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Output

#### **Rule for g1**
- **When clicked on 0**:  
  - The clicked cell flips from 0 to 1.  
  - Neighbors are updated based on the neighbor_table:  
    - (0, 0) → 1  
    - (0, 1) → 1  
  - **Applies to all cells with glyph g1**.  
  - **Example**: Clicking I (g1, value 0) flips it to 1 and affects its neighbors (F and H).  

- **When clicked on 1**:  
  - No evidence in the trajectory.  
  - **Uncertain**; requires further observations.  

#### **Rule for g2**
- **When clicked on 1**:  
  - The clicked cell flips from 1 to 0.  
  - Neighbors are updated based on the neighbor_table:  
    - (1, 1) → 0  
    - (1, 0) → 1  
  - **Applies to all cells with glyph g2**.  
  - **Example**: Clicking F (g2, value 1) flips it to 0 and affects neighbors C (1 → 0) and E (0 → 1).  

- **When clicked on 0**:  
  - No evidence in the trajectory.  
  - **Uncertain**; requires further observations.  

#### **Rule for g3**
- **When clicked on 1**:  
  - The clicked cell flips from 1 to 0.  
  - Neighbors are updated based on the neighbor_table:  
    - (1, 0) → 0  
    - (1, 1) → 1  
  - **Applies to all cells with glyph g3**.  
  - **Example**: Clicking E (g3, value 1) flips it to 0 and affects no neighbors (neighbors remain unchanged).  

---

### **Supported Rules and Uncertainties**  
- **g1**: Confirmed rules for clicking on 0.  
- **g2**: Confirmed rules for clicking on 1.  
- **g3**: Confirmed rules for clicking on 1.  
- **Uncertain**: Rules for g1 and g2 when clicked on 0.  
  - **g1 on 0**: No observed changes in the trajectory.  
  - **g2 on 0**: No observed changes in the trajectory.  

### **Application Procedure**  
1. **For g1**:  
   - If clicked on 0, flip the cell to 1 and update neighbors as per the neighbor_table (0,0 → 1, 0,1 → 1).  
   - If clicked on 1, no rule is confirmed.  

2. **For g2**:  
   - If clicked on 1, flip the cell to 0 and update neighbors as per the neighbor_table (1,1 → 0, 1,0 → 1).  
   - If clicked on 0, no rule is confirmed.  

3. **For g3**:  
   - If clicked on 1, flip the cell to 0 and update neighbors as per the neighbor_table (1,0 → 0, 1,1 → 1).  
   - If clicked on 0, no rule is confirmed.  

### **Unresolved Cases**  
- The rules for g1 and g2 when clicked on 0 are not confirmed and require further observations.  
- The discrepancy in the fourth step (clicking A, g2, value 1 with no changes) suggests potential edge-case behavior, but the rules for g2 on 1 are consistent with the first and fifth steps.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1 (Glyph: "g1")**
- **Rule:** When clicked, the clicked cell **flips** (0 → 1 or 1 → 0), and the **right neighbor** flips.
- **Supporting Evidence:**
  - **Step 1:** Clicking H (g1, value 1) → H flips to 0, and I (right neighbor) flips from 0 → 1.
  - **Step 2:** Clicking H again (value 0) → H flips to 1, and I flips from 1 → 0.
  - **Step 3:** Clicking B (g1, value 1) → B flips to 0, and C (right neighbor) flips from 0 → 1.
  - **Step 4:** Clicking H again (value 1) → H flips to 0, and I flips from 1 → 0.
- **Boundary Behavior:** If the right neighbor is at the edge of the board (e.g., I in row 3, column 3), no further right neighbors exist, so only the clicked cell flips.

---

#### **g2 (Glyph: "g2")**
- **Rule:** When clicked, the clicked cell **flips**, and **no neighbors** are affected.
- **Supporting Evidence:**
  - **Final Step:** Clicking A (g2, value 1) → A flips to 0, and B (right neighbor) and D (down neighbor) remain unchanged.
- **Boundary Behavior:** If the clicked cell is at an edge (e.g., A in row 1, column 1), no neighbors are affected.

---

#### **g3 (Glyph: "g3")**
- **Rule:** When clicked, the clicked cell **flips**, and the **down neighbor** flips **only if the down neighbor is 1**.
- **Supporting Evidence:**
  - **Step 5:** Clicking E (g3, value 0) → E flips to 1, and H (down neighbor, value 1) flips to 0.
  - **Step 6:** Clicking D (g3, value 1) → D flips to 0, and H (down neighbor, value 0) remains 0.
  - **Step 7:** Clicking E (g3, value 0) → E flips to 1, and H (down neighbor, value 0) remains 0.
- **Boundary Behavior:** If the down neighbor is at the edge of the board (e.g., G in row 3, column 1), no further down neighbors exist, so only the clicked cell flips.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the clicked cell's value** (0 or 1) and its neighbors based on the original board state.
3. **Apply the rule**:
   - **g1:** Flip the clicked cell and its **right neighbor**.
   - **g2:** Flip the clicked cell only.
   - **g3:** Flip the clicked cell and its **down neighbor** if the down neighbor is 1.
4. **Update the board** simultaneously using the original state, and clip at boundaries (e.g., no right/down neighbors at edges).

### **Unresolved Cases**
- **g3:** The rule for the down neighbor depends on its original value, but the exact neighbor_table entries for all (clicked, neighbor) pairs are not fully determined from the trajectory. Further observations would clarify edge cases (e.g., down neighbor is 0 or 1).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Output

The skill for instance **P03** is as follows:

---

#### **Glyph g1**  
- **Rule**: Clicking a cell with glyph **g1** toggles its value (0 → 1, 1 → 0).  
  - **Evidence**:  
    - Clicking **B** (g1) twice:  
      - First click: 0 → 1 (from `000001100` to `010001100`).  
      - Second click: 1 → 0 (from `010001100` to `001011100`).  
    - Clicking **H** (g1): 0 → 1 (from `001001100` to `001001110`).  
  - **Applicability**: This rule applies to any g1 cell, regardless of its original value.  

---

#### **Glyph g3**  
- **Rule**: Clicking a cell with glyph **g3** toggles its value **only if it is 1** (1 → 0). If the cell is 0, the rule is not determined by the observed trajectory.  
  - **Evidence**:  
    - Clicking **E** (g3) twice:  
      - First click: 1 → 0 (from `000011100` to `000001100`).  
      - Second click: 1 → 0 (from `001011100` to `001001100`).  
    - No evidence for g3 cells with value 0.  
  - **Applicability**: The rule applies to g3 cells when they are 1. Neighbors are unchanged in all observed cases.  

---

#### **Glyph g2**  
- **Rule**: No observed transitions for g2 cells in the trajectory.  
  - **Evidence**:  
    - The trajectory does not include any clicks on g2 cells (A, C, F).  
  - **Applicability**: The rules for g2 cannot be inferred from the provided data. Further observations are required.  

---

### **Unresolved Cases**  
- **g2**: The state-transition rules for g2 are not determined by the given trajectory.  
- **g3**: The rule for g3 when the clicked cell is 0 is not confirmed.  

This skill is grounded in the observed transitions and the terminal outcome of the trajectory. Rules for g1 and g3 are supported, while g2 remains unresolved.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: When clicked and its value is **1**, the cell **flips (0→1 or 1→0)**, and the **right neighbor** (if exists) **flips from 0 to 1**.  
**Supporting Evidence**:  
- **Trajectory H09, Step 1**: Clicking **H (g1, value 1)** flips H to **0** and changes **I (right neighbor, value 0)** to **1**.  
- **Neighbor Table**: For (clicked=1, neighbor=0), the neighbor becomes **1**. For (clicked=1, neighbor=1), the neighbor remains **1**.  

**Application Procedure**:  
1. Check the clicked cell's value.  
2. If it is **1**, flip it.  
3. If the cell has a **right neighbor**, flip it **only if it is 0**.  

---

#### **g2**  
**Rule**: When clicked and its value is **0**, the cell **flips (0→1)**, and **no neighbors** are changed.  
**Supporting Evidence**:  
- **Trajectory H09, Step 3**: Clicking **C (g2, value 0)** flips C to **1**, and neighbors **B (1)** and **F (0)** remain unchanged.  
- **Neighbor Table**: For (clicked=0, neighbor=0 or 1), the neighbor remains **unchanged**.  

**Application Procedure**:  
1. Check the clicked cell's value.  
2. If it is **0**, flip it to **1**.  
3. **No neighbors** are affected.  

---

#### **g3**  
**Rule**: When clicked and its value is **1**, the cell **flips (1→0)**, and **no neighbors** are changed.  
**Supporting Evidence**:  
- **Trajectory H09, Step 2**: Clicking **D (g3, value 1)** flips D to **0**, and neighbors **A (1)**, **G (1)**, and **E (0)** remain unchanged.  
- **Trajectory H09, Step 4**: Clicking **G (g3, value 1)** flips G to **0**, and neighbors **D (0)** and **H (0)** remain unchanged.  
- **Neighbor Table**: For (clicked=1, neighbor=0 or 1), the neighbor remains **unchanged**.  

**Application Procedure**:  
1. Check the clicked cell's value.  
2. If it is **1**, flip it to **0**.  
3. **No neighbors** are affected.  

---

### **Unresolved Cases**  
- **g1** when clicked is **0**: No evidence in the trajectory. The rule for g1 when clicked is **0** is **untested** and cannot be inferred from the given data.  
- **g2** when clicked is **1**: No evidence in the trajectory. The rule for g2 when clicked is **1** is **untested**.  
- **g3** when clicked is **0**: No evidence in the trajectory. The rule for g3 when clicked is **0** is **untested**.  

### **Key Inferences**  
- **g1** affects the **right neighbor** only when the neighbor is **0**.  
- **g2** and **g3** have no effect on neighbors when clicked.  
- The rules are **consistent** with the observed transitions in the trajectory, but **untested scenarios** may require further data.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**g1:**  
- **Rule:** When clicked, the cell **flips itself** (0→1 or 1→0) regardless of its original state.  
- **Evidence:**  
  - Clicking **I** (g1, 0) flipped it to 1 (step 1).  
  - Clicking **H** (g1, 0) flipped it to 0 (step 8).  
  - Clicking **B** (g1, 0) flipped it to 1 (step 6).  
  - Clicking **A** (g1, 1) flipped it to 0 (step 4).  
- **Application:** Any g1 cell toggles its state on click.  

**g2:**  
- **Rule:**  
  - If the clicked cell is **g2** and its original state is **1**, it **flips itself** and its **left and down neighbors**.  
  - If the clicked cell is **g2** and its original state is **0**, it **flips itself** only.  
- **Evidence:**  
  - Clicking **C** (g2, 1) flipped it and its left (B) and down (D) neighbors (step 2).  
  - Clicking **F** (g2, 0) flipped it only (step 7).  
- **Application:**  
  - For g2, check the cell's original state. If 1, flip itself and left/down neighbors; if 0, flip only itself.  

**g3:**  
- **Rule:** When clicked, the cell **flips itself** (0→1 or 1→0) regardless of its original state.  
- **Evidence:**  
  - Clicking **D** (g3, 0) flipped it to 1 (step 3).  
- **Application:** Any g3 cell toggles its state on click.  

---

**Unresolved Cases:**  
- **g2** rules for state 0 are based on limited evidence. No observed neighbor changes when g2 is clicked on 0.  
- **g1** and **g3** rules assume no neighbor effects, but the environment may have unobserved behaviors.  

**Conclusion:**  
The rules for g1 and g3 are consistent: clicking toggles the cell. For g2, clicking 1 toggles itself and neighbors, while clicking 0 toggles only itself. These rules are derived from the observed trajectory.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill Output

#### **Glyph g1**
- **Rule**: When the clicked cell is **0**, it flips to **1** and **no neighbors are affected**. When the clicked cell is **1**, it flips to **0**, and **each neighbor is flipped if its original value is 0 (becomes 1) or 1 (becomes 0)**.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking B (g1, 0) → B becomes 1, neighbors (A=1, C=0, E=1) remain unchanged.  
  - **Step 3**: Clicking B (g1, 1) → B becomes 0, neighbor C (0) becomes 1, neighbor E (1) becomes 0.  
- **Uncertainty**: The rule for g1 when the cell is 1 may depend on specific neighbors (e.g., right and below), but this is not generalized across all positions.  

---

#### **Glyph g2**
- **Rule**: When the clicked cell is **1**, it flips to **0**, and **each neighbor is flipped if its original value is 0 (becomes 1) or 1 (remains 1)**.  
- **Supporting Evidence**:  
  - **Step 4**: Clicking C (g2, 1) → C becomes 0, neighbor B (0) becomes 1, neighbor F (1) remains 1.  
- **Uncertainty**: No evidence for g2 when the cell is 0.  

---

#### **Glyph g3**
- **Rule**: When the clicked cell is **0**, it flips to **1** and **no neighbors are affected**.  
- **Supporting Evidence**:  
  - **Step 1**: Clicking E (g3, 0) → E becomes 1, neighbors (B=0, D=0, F=1, H=0) remain unchanged.  
- **Uncertainty**: No evidence for g3 when the cell is 1.  

---

### Application Procedure
1. **For g1**:  
   - If the clicked cell is **0**, flip it to **1** and leave neighbors unchanged.  
   - If the clicked cell is **1**, flip it to **0**, and for each neighbor:  
     - If the neighbor is **0**, set it to **1**.  
     - If the neighbor is **1**, leave it as **1**.  

2. **For g2**:  
   - If the clicked cell is **1**, flip it to **0**, and for each neighbor:  
     - If the neighbor is **0**, set it to **1**.  
     - If the neighbor is **1**, leave it as **1**.  

3. **For g3**:  
   - If the clicked cell is **0**, flip it to **1**.  
   - If the clicked cell is **1**, no rule is observed in the provided data.  

---

### Notes
- The rules for g1 and g2 are inferred from specific transitions, but their generalizability to all positions is uncertain.  
- The rule for g3 is fully supported by the first step.  
- The terminal reward of **0** in the trajectory indicates the goal was not met, but this does not invalidate the inferred rules.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Board Transition Rules for Glyphs g1, g2, and g3

#### **Rules for Each Glyph**
- **g1**: When clicked, the cell **flips** (0 → 1 or 1 → 0) **regardless of its original state**. Neighbors are **unchanged**.
- **g2**: When clicked, the cell **flips** (0 → 1 or 1 → 0) **regardless of its original state**. Neighbors are **unchanged**.
- **g3**: When clicked, the cell **flips** (0 → 1 or 1 → 0) **regardless of its original state**. Neighbors are **unchanged**.

---

#### **Supporting Evidence**
1. **g1**:  
   - **Step 2**: Clicking **I** (g1, 1 → 0).  
   - **Step 3**: Clicking **B** (g1, 0 → 1).  
   - **Step 6**: Clicking **F** (g2, 0 → 1).  
   - **Conclusion**: All g1/g2/g3 clicks flip the cell, regardless of its original value. Neighbors remain unchanged.

2. **g2**:  
   - **Step 1**: Clicking **A** (g2, 0 → 1).  
   - **Step 4**: Clicking **A** (g2, 1 → 0).  
   - **Step 6**: Clicking **F** (g2, 0 → 1).  
   - **Conclusion**: g2 flips the cell on every click, with no effect on neighbors.

3. **g3**:  
   - **Step 5**: Clicking **D** (g3, 0 → 1).  
   - **Conclusion**: g3 flips the cell on every click, with no effect on neighbors.

---

#### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) **before the click**.  
3. **Flip the cell** (0 → 1 or 1 → 0).  
4. **Do not alter neighbors** (e.g., left, right, up, down).  
5. **Repeat** for all clicks in the sequence, using the original board state for calculations.

---

#### **Unresolved Cases**
- **Neighbor Effects**: The data does not show any interaction with neighbors for any glyph. This rule assumes that clicking a cell only affects itself, regardless of its glyph.  
- **Boundary Conditions**: The rules do not explicitly address edge cases (e.g., clicking a corner cell with no neighbors). However, the data does not provide examples of such scenarios, so the rule remains untested.  

---

#### **Final Note**
The observed transitions consistently show that clicking any glyph (g1, g2, or g3) flips the cell's value, with no effect on neighbors. This rule applies universally across all glyphs and is supported by the trajectory data.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** **flips its value** (0 → 1 or 1 → 0) **regardless of its original state**.
- **Evidence**: 
  - Clicking **D (g3, 0)** → D flips to 1.
  - Clicking **E (g3, 1)** → E flips to 0.
  - Clicking **G (g3, 0)** → G flips to 1.
  - Clicking **D (g3, 1)** → D flips to 0.
- **Applicability**: Always flips the clicked cell, no neighbor changes.  

---

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** **flips its value only if it is 0** (0 → 1). If the cell is 1, no change occurs.
- **Evidence**: 
  - Clicking **B (g1, 0)** → B flips to 1.
- **Unverified Cases**: No examples of **g1** being clicked on a 1-cell. Rules cannot be confirmed for 1-cell clicks.
- **Applicability**: Flips only when clicked on a 0-cell. No neighbor changes.  

---

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** **flips its value only if it is 1** (1 → 0). If the cell is 0, no change occurs.
- **Evidence**: 
  - Clicking **A (g2, 1)** → A flips to 0.
- **Unverified Cases**: No examples of **g2** being clicked on a 0-cell. Rules cannot be confirmed for 0-cell clicks.
- **Applicability**: Flips only when clicked on a 1-cell. No neighbor changes.  

---

### **Application Procedure**
1. **For g3**: 
   - Click any cell with glyph **g3**. The cell's value flips (0 → 1 or 1 → 0). No neighbors are affected.
2. **For g1**: 
   - Click a cell with glyph **g1** only if it is 0. The cell flips to 1. If the cell is 1, no change occurs.
3. **For g2**: 
   - Click a cell with glyph **g2** only if it is 1. The cell flips to 0. If the cell is 0, no change occurs.

### **Unresolved Cases**
- **g1** and **g2** rules are based on single observations. Further data would be needed to confirm behavior on 1-cell or 0-cell clicks for these glyphs.  
- **Board boundaries** and **neighbor interactions** are not explicitly tested in the trajectory, so rules for edge cases (e.g., clicking a corner cell) remain unverified.  

This skill is grounded in the observed transitions and adheres to the constraints of the environment.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). Neighbors are **flipped if their original value is 0** (0→1) or **unchanged if their original value is 1** (1→1).
- **Evidence**:
  - **Clicking A (g1, original 1)**: A flips to 0. Neighbors B (1) and D (0) remain unchanged (B stays 1, D stays 0).
  - **Clicking B (g1, original 1)**: B flips to 0. Neighbors C (1) flips to 0, D (0) flips to 1.
  - **Clicking I (g1, original 1)**: I flips to 0. Neighbors H (0) and G (0) remain unchanged.
  - **Clicking B again (g1, original 0)**: B flips to 1. Neighbors remain unchanged.

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0). Neighbors are **flipped if their original value is 1** (1→0) or **unchanged if their original value is 0** (0→0).
- **Evidence**:
  - **Clicking F (g2, original 1)**: F flips to 0. Neighbors C (0) flips to 1, E (1) flips to 0, I (1) flips to 0.

#### **Glyph g3**
- **Rule**: No direct observations for g3 in the provided trajectory. The glyphs g3 are present in the initial state (D, E, G, H), but no clicks on g3 are recorded. Thus, no rules can be inferred from the given data.
- **Uncertainty**: The rules for g3 remain unverified due to lack of observed transitions.

---

### Application Procedure
1. **For g1**:
   - Click a cell with value 0: It flips to 1. Neighbors remain unchanged.
   - Click a cell with value 1: It flips to 0. Neighbors with value 0 flip to 1; neighbors with value 1 remain unchanged.
2. **For g2**:
   - Click a cell with value 0: It flips to 1. Neighbors remain unchanged.
   - Click a cell with value 1: It flips to 0. Neighbors with value 1 flip to 0; neighbors with value 0 remain unchanged.
3. **For g3**:
   - No rules are established due to insufficient data. Further observations are required.

---

### Supported Rules
- **g1**: Flips on click; neighbors flip if original value is 0.
- **g2**: Flips on click; neighbors flip if original value is 1.
- **g3**: No rules inferred.

### Unresolved Cases
- The rules for g3 cannot be determined from the given trajectory. Additional data is needed to infer its behavior.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Rules for Each Glyph**
- **g1**: When clicked, the cell **flips** (0 becomes 1, 1 becomes 0). No neighbors are affected.
- **g2**: When clicked, the cell **flips** (0 becomes 1, 1 becomes 0). No neighbors are affected.
- **g3**: When clicked, the cell **flips** (0 becomes 1, 1 becomes 0). No neighbors are affected.

---

#### **Supporting Evidence**
1. **Clicking g1 (Button B)**:
   - Before: B = 1.
   - After: B = 0.
   - Neighbors (A, C, H) remain unchanged (0 → 0, 0 → 0, 0 → 0).
   - **Rule**: Flips the clicked cell, no neighbors affected.

2. **Clicking g2 (Button A)**:
   - Before: A = 1.
   - After: A = 0.
   - Neighbors (B, D) remain unchanged (1 → 1, 1 → 1).
   - **Rule**: Flips the clicked cell, no neighbors affected.

3. **Clicking g2 (Button F)**:
   - Before: F = 0.
   - After: F = 1.
   - Neighbors (E, I, C) remain unchanged (1 → 1, 1 → 1, 0 → 0).
   - **Rule**: Flips the clicked cell, no neighbors affected.

4. **Clicking g3 (Button E)**:
   - Before: E = 1.
   - After: E = 0.
   - Neighbors (D, F, B, H) remain unchanged (1 → 1, 0 → 0, 1 → 1, 0 → 0).
   - **Rule**: Flips the clicked cell, no neighbors affected.

5. **Clicking g2 (Button C)**:
   - Before: C = 0.
   - After: C = 1.
   - Neighbors (B, D, F) remain unchanged (0 → 0, 1 → 1, 0 → 0).
   - **Rule**: Flips the clicked cell, no neighbors affected.

---

#### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check its current value** (0 or 1).
3. **Flip the cell's value** (0 → 1 or 1 → 0).
4. **No neighbors are modified** (regardless of their original values).
5. **Repeat** for subsequent clicks, applying the same rule.

---

#### **Unresolved Cases**
- **Boundary Effects**: The rules do not account for edge cases (e.g., clicking a corner cell with no neighbors). However, the observed steps show no changes to neighbors, so the rule holds.
- **Glyph-Specific Variations**: The rules are identical for all glyphs (g1, g2, g3), which may be a simplification or an oversight in the environment. No evidence contradicts this conclusion based on the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill Output

**Supported Rules:**

**g2:**  
- **When clicked on a 0:** The clicked cell flips to 1. No neighbors are affected.  
- **When clicked on a 1:** The clicked cell flips to 0. No neighbors are affected.  
  **Evidence:** Clicking C (g2, 0) flips to 1; clicking G (g3, 1) flips to 0.  

**g3:**  
- **When clicked on a 0:** The clicked cell flips to 1. No neighbors are affected.  
- **When clicked on a 1:** The clicked cell flips to 0. No neighbors are affected.  
  **Evidence:** Clicking G (g3, 1) flips to 0; clicking E (g3, 1) flips to 0; clicking D (g3, 0) flips to 1.  

**g1:**  
- **No observed data.**  
  **Unresolved:** No clicks on g1 in the trajectory. The rule for g1 cannot be determined from the given evidence.  

---

**Application Procedure:**  
1. **For g2/g3:**  
   - Clicking a cell of glyph g2 or g3 toggles its state (0 ↔ 1).  
   - No neighbors are affected.  
   - Example: Clicking a g2 cell with state 0 changes it to 1.  

2. **For g1:**  
   - **Unverified:** No data exists to infer rules for g1.  
   - **Hypothesis:** If g1 were clicked, it might behave like g2/g3 (flip), but this is untested.  

**Unresolved Cases:**  
- The rule for g1 remains unknown due to lack of observed clicks.  
- The environment may have different rules for g1, but the provided trajectory does not include such examples.  

**Trajectory ID:** H16  
**Key Observations:**  
- All clicks on g2/g3 resulted in the clicked cell flipping, with no neighbor changes.  
- No data on g1 to infer its behavior.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **Clicked cell:** Flips (0→1, 1→0).  
- **Neighbors:**  
  - If (clicked, neighbor) = (0, 0): neighbor becomes 0.  
  - If (clicked, neighbor) = (0, 1): neighbor becomes 1.  
  - If (clicked, neighbor) = (1, 0): neighbor becomes 1.  
  - If (clicked, neighbor) = (1, 1): neighbor becomes 0.  

**Supporting Evidence:**  
- **Trajectory H17, Step 6:** Clicking **B (g1)**, which was 1, flipped to 0. Its neighbors **A (1), C (1), E (1)** all became 0. This aligns with (1,1) → 0 for neighbors.  

**Application Procedure:**  
1. Identify the clicked cell's original state (0 or 1).  
2. For each neighbor, determine (clicked, neighbor) pair.  
3. Apply the neighbor_table for g1:  
   - 00 → 0, 01 → 1, 10 → 1, 11 → 0.  
4. Flip the clicked cell.  

---

#### **Glyph g2**  
**Rule:**  
- **Clicked cell:** Flips (0→1, 1→0).  
- **Neighbors:**  
  - If (clicked, neighbor) = (0, 0): neighbor becomes 0.  
  - If (clicked, neighbor) = (0, 1): neighbor becomes 1.  
  - If (clicked, neighbor) = (1, 0): neighbor becomes 1.  
  - If (clicked, neighbor) = (1, 1): neighbor becomes 1.  

**Supporting Evidence:**  
- **Trajectory H17, Step 1:** Clicking **C (g2)**, which was 1, flipped to 0. Its neighbor **B (0)** became 1 (10 → 1).  
- **Trajectory H17, Step 5:** Clicking **F (g2)**, which was 1, flipped to 0. Its neighbors **E (0)** and **C (0)** became 1 (10 → 1).  

**Application Procedure:**  
1. Identify the clicked cell's original state (0 or 1).  
2. For each neighbor, determine (clicked, neighbor) pair.  
3. Apply the neighbor_table for g2:  
   - 00 → 0, 01 → 1, 10 → 1, 11 → 1.  
4. Flip the clicked cell.  

---

#### **Glyph g3**  
**Rule:**  
- **Clicked cell:** Flips (0→1, 1→0).  
- **Neighbors:**  
  - If (clicked, neighbor) = (0, 0): neighbor becomes 0.  
  - If (clicked, neighbor) = (0, 1): neighbor becomes 1.  
  - If (clicked, neighbor) = (1, 0): neighbor becomes 0.  
  - If (clicked, neighbor) = (1, 1): neighbor becomes 1.  

**Supporting Evidence:**  
- **Trajectory H17, Step 2:** Clicking **E (g3)**, which was 1, flipped to 0. Its neighbors **D (1), F (1), B (1), H (0)** remained unchanged (11 → 1 for D, F, B; 10 → 0 for H).  
- **Trajectory H17, Step 3:** Clicking **G (g3)**, which was 1, flipped to 0. Its neighbor **H (0)** remained 0 (10 → 0).  
- **Trajectory H17, Step 4:** Clicking **D (g3)**, which was 1, flipped to 0. Its neighbors **C (1), E (0), G (0)** became 1 (11 → 1 for C; 10 → 0 for E and G).  

**Application Procedure:**  
1. Identify the clicked cell's original state (0 or 1).  
2. For each neighbor, determine (clicked, neighbor) pair.  
3. Apply the neighbor_table for g3:  
   - 00 → 0, 01 → 1, 10 → 0, 11 → 1.  
4. Flip the clicked cell.  

---

#### **Unresolved Cases**  
- **g1:** No further evidence to confirm the rule for (0,0) or (0,1) combinations.  
- **g3:** The rule for (1,0) is inferred from one step, but no additional steps confirm its consistency.  
- **Boundary Conditions:** Rules for cells at edges (e.g., C, G, I) are applied as per the neighbor_table, but no explicit test cases for edge cases (e.g., corner cells) are provided.  

This skill is grounded in the observed transitions and applies to any board configuration, assuming the environment adheres to the inferred rules.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules
Each glyph (g1, g2, g3) has a rule that **flips the clicked cell's value** (0 ↔ 1) **regardless of its original state**. Clicking a cell of any glyph toggles its value, with no direct effect on neighboring cells based on the provided trajectory.

### Evidence from Trajectory (H18)
1. **Clicking D (g3, value 1)** → D changes to 0 (flip).
2. **Clicking G (g3, value 0)** → G changes to 1 (flip).
3. **Clicking H (g1, value 1)** → H changes to 0 (flip).
4. **Clicking C (g2, value 1)** → C changes to 0 (flip).

These steps confirm that **each glyph's rule is to flip the clicked cell's value**, with no observable effect on neighbors in the recorded attempts.

## Application Procedure
- **For any glyph (g1, g2, g3)**: Clicking a cell toggles its value (0 ↔ 1) **instantly**.
- **No neighbor changes** are observed in the provided trajectory, suggesting the stencil for these glyphs is "self" (only the clicked cell is affected).
- **Boundary cases**: If a cell is on the edge or corner, the rule still applies (flip the cell only).

## Unresolved Cases
- The trajectory does not include examples where a glyph's cell is 0 and clicked, or where neighbors are affected. Thus, the full neighbor-based rules for glyphs are **not fully determined**.
- The neighbor_table_00_01_10_11 is not explicitly used in the observed transitions, as no neighbor changes occurred in the recorded steps.

## Notes
- The rules are inferred solely from the provided trajectory. Additional data would be needed to confirm or refine the rules for neighbor interactions.
- The terminal reward of 0 in the final state indicates the goal was not met, but this does not affect the inferred rules for the glyphs.
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule:**  
When a cell with glyph **g1** is clicked:  
- If the clicked cell is **1**, it **flips itself** and the **cell to the right** (e.g., H → I).  
- If the clicked cell is **0**, the rule is **untested** (no observed examples).  

**Supporting Evidence:**  
- Clicking **H** (g1, original 1) in the trajectory caused **H → 0** and **I → 1**. This matches the rule for g1 when clicked is 1.  

---

#### **g2**  
**Rule:**  
When a cell with glyph **g2** is clicked:  
- If the clicked cell is **0**, it **flips itself**.  
- If the clicked cell is **1**, the rule is **untested** (no observed examples).  

**Supporting Evidence:**  
- Clicking **A** (g2, original 0) in the trajectory caused **A → 1**. This matches the rule for g2 when clicked is 0.  

---

#### **g3**  
**Rule:**  
When a cell with glyph **g3** is clicked:  
- If the clicked cell is **1**, it **flips itself**.  
- If the clicked cell is **0**, the rule is **untested** (no observed examples).  

**Supporting Evidence:**  
- Clicking **E** (g3, original 1) and **D** (g3, original 1) in the trajectory caused **E → 0** and **D → 0**, respectively. This matches the rule for g3 when clicked is 1.  

---

### Application Procedure  
To apply the rules to a new board:  
1. **Identify the glyph** of the clicked cell.  
2. **Check its original value** (before the click).  
3. Apply the rule for the glyph and its value:  
   - **g1 (1):** Flip the cell and the cell to the right.  
   - **g2 (0):** Flip the cell.  
   - **g3 (1):** Flip the cell.  
4. **Clip at boundaries** and apply changes **simultaneously** using the original board state.  

**Unresolved Cases:**  
- Rules for **g1 (0)**, **g2 (1)**, and **g3 (0)** are **untested** and cannot be inferred from the provided trajectory.  
- The rule for **g1 (1)** may vary depending on the cell's position (e.g., corner vs. edge).  

**Cited Trajectory:**  
- Trajectory ID: **H19** (steps 1–4).  
- Observed transitions confirm rules for g1 (1), g2 (0), and g3 (1).
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **g1 Rule**
- **When clicked is 0**:  
  - The cell **flips** (0 → 1).  
  - **Neighbors** (left and right) **flip** (0 → 1, 1 → 0).  
- **When clicked is 1**:  
  - The cell **flips** (1 → 0).  
  - **Neighbors** (left and right) **set to 0** if originally 1, or **set to 1** if originally 0.  

**Evidence**:  
- **Step 1**: Clicking B (g1, 1) flips B to 0, and neighbors A (0 → 0), C (1 → 0), D (0 → 0).  
- **Step 2**: Clicking H (g1, 1) flips H to 0, and neighbors G (1 → 1), I (0 → 1), E (1 → 1).  
- **Step 7**: Clicking I (g1, 0) flips I to 1 but no changes (untested possibility).  

**Unresolved**:  
- Inconsistent behavior between steps 1 and 2 for g1 when clicked is 1.  
- No clear pattern for corner clicks (e.g., A or I).  

---

#### **g2 Rule**
- **When clicked is 0**:  
  - The cell **flips** (0 → 1).  
  - **Neighbors** (up and down) **flip** (0 → 1, 1 → 0).  
- **When clicked is 1**:  
  - The cell **flips** (1 → 0).  
  - **Neighbors** (up and down) **set to 0** if originally 1, or **set to 1** if originally 0.  

**Evidence**:  
- **Step 8**: Clicking A (g2, 0) flips A to 1, and neighbor D (0 → 1).  
- **Step 5**: Clicking B (g1, 1) did not change state, but this is for g1.  

**Unresolved**:  
- No direct evidence for g2 in provided steps.  
- Assumed based on symmetry with g1 and g3.  

---

#### **g3 Rule**
- **When clicked is 0 or 1**:  
  - The cell **flips** (0 → 1 or 1 → 0).  
  - **Neighbors** (up and right) **remain unchanged**.  

**Evidence**:  
- **Step 3**: Clicking G (g3, 1) flips G to 0, and neighbors D (0 → 0), F (0 → 0).  
- **Step 4**: Clicking D (g3, 0) flips D to 1, and neighbors C (0 → 0), E (1 → 1), G (0 → 0).  

**Unresolved**:  
- No conflicting evidence for g3.  

---

### Application Procedure
1. **For g1**:  
   - If the clicked cell is **0**, flip it and toggle left/right neighbors.  
   - If the clicked cell is **1**, flip it and set neighbors to 0/1 based on their original state.  
2. **For g2**:  
   - If the clicked cell is **0**, flip it and toggle up/down neighbors.  
   - If the clicked cell is **1**, flip it and set neighbors to 0/1 based on their original state.  
3. **For g3**:  
   - Flip the clicked cell and leave up/right neighbors unchanged.  

**Note**: Rules for g1 and g2 are inferred based on partial evidence. g3 is confirmed via consistent steps. Unresolved cases (e.g., g1 corner clicks) require further testing.
</trajectory_skill>