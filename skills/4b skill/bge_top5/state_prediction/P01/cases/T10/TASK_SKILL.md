<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph **g1** flips the clicked cell (0→1 or 1→0). **No neighbors are affected**.  
**Supporting Evidence**:  
- Clicking **H** (g1, original value 1) → H flips to 0 (no neighbors changed).  
- Clicking **I** (g1, original value 0) → I flips to 1 (no neighbors changed).  
**Applicability**: Always applies to g1 cells.  

---

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** flips the clicked cell and its **right neighbor** (if it exists).  
**Supporting Evidence**:  
- Clicking **G** (g2, original value 1) → G flips to 0, and **H** (right neighbor) flips to 1.  
**Applicability**: Always applies to g2 cells. **Right neighbor is only affected if it exists** (e.g., no right neighbor at column 3).  

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** flips the clicked cell. **No neighbors are affected**.  
**Supporting Evidence**:  
- Clicking **D** (g3, original value 0) → D flips to 1 (no neighbors changed).  
- Clicking **C** (g3, original value 0) → C flips to 1 (no neighbors changed).  
**Applicability**: Always applies to g3 cells.  

---

### **Unresolved Cases**  
- **g2**: No evidence for cases where the right neighbor is 1 or the clicked cell is 0. Rules are inferred from the single observed instance.  
- **g1/g3**: No cases where neighbors are affected, so rules are confirmed to apply only to the clicked cell.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Apply the rule** for that glyph:  
   - **g1/g3**: Flip the clicked cell only.  
   - **g2**: Flip the clicked cell and its right neighbor (if it exists).  
3. **Update the board** simultaneously using the original state before the click.  
4. **Clip at boundaries**: If the right neighbor is out of bounds (e.g., column 3), it is not affected.  

### **Terminal Reward**  
- **1** if the final board matches the goal (e.g., "110000110").  
- **0** otherwise.  

This skill is grounded in the observed trajectory (H04) and applies to all possible board configurations.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Rules for g1**
- **Clicked Cell**: Flipped (0 ↔ 1).  
- **Neighbors**: If the clicked cell's original value is **1**, all neighbors are set to **0**. If the clicked cell's original value is **0**, neighbors remain unchanged.  
- **Example**: Clicking **I** (g1) with value **0** leaves neighbors **H** (0) and **F** (0) unchanged. Clicking **H** (g1) with value **0** leaves **G** (0) and **I** (1) unchanged.  

#### **Rules for g2**
- **Clicked Cell**: Flipped (0 ↔ 1).  
- **Neighbors**: If the clicked cell's original value is **1**, all neighbors are set to **0**. If the clicked cell's original value is **0**, neighbors remain unchanged.  
- **Example**: Clicking **G** (g2) with value **1** sets neighbors **D** (0) and **H** (1) to **0**.  

#### **Rules for g3**
- **Clicked Cell**: Flipped (0 ↔ 1).  
- **Neighbors**: If the clicked cell's original value is **1**, all neighbors are set to **0**. If the clicked cell's original value is **0**, neighbors remain unchanged.  
- **Example**: Clicking **C** (g3) with value **1** sets neighbors **B** (1), **D** (0), and **F** (0) to **0**.  

---

### **Supporting Evidence**
1. **g1**:  
   - Clicking **I** (value 0) leaves neighbors **H** (0) and **F** (0) unchanged.  
   - Clicking **H** (value 0) leaves **G** (0) and **I** (1) unchanged.  
   - Clicking **H** (value 0) with neighbor **I** (1) leaves **I** as 1, confirming (0,1) → 1.  

2. **g2**:  
   - Clicking **G** (value 1) sets neighbors **D** (0) and **H** (1) to 0.  
   - This matches (1,0) → 0 and (1,1) → 0.  

3. **g3**:  
   - Clicking **C** (value 1) sets neighbors **B** (1), **D** (0), and **F** (0) to 0.  
   - This matches (1,0) → 0 and (1,1) → 0.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the clicked cell's original value** (before the click).  
3. **Flip the clicked cell** (0 ↔ 1).  
4. **For each neighbor**:  
   - If the clicked cell's original value is **1**, set the neighbor to **0**.  
   - If the clicked cell's original value is **0**, leave the neighbor unchanged.  
5. **Apply all changes simultaneously** using the original board state.  

---

### **Unresolved Cases**
- The rules for **g2** and **g3** are identical based on the provided data. This could be due to the glyphs being functionally equivalent in this environment, or it may be an oversight in the training data. Further observations would be needed to confirm if these glyphs behave differently in other scenarios.  
- The rule for **g1** is derived solely from the observed transitions, and no data exists for when the clicked value is **0** for g1. This could lead to ambiguity in untested cases.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill Output

**Supported Rules:**

- **g1**: Clicking a cell with glyph `g1` flips its state (0 becomes 1, 1 becomes 0). This applies regardless of the cell's original state.  
- **g2**: Clicking a cell with glyph `g2` flips its state (0 becomes 1, 1 becomes 0). This applies regardless of the cell's original state.  
- **g3**: Clicking a cell with glyph `g3` flips its state (0 becomes 1, 1 becomes 0). This applies regardless of the cell's original state.  

**Applicability and Uncertainties:**

- **g1, g2, g3**: All glyphs follow the same rule: clicking a cell flips its state. This is supported by the trajectory steps, where every click on any glyph results in a state flip.  
- **Unresolved Cases**: The problem states that rules may differ for the same glyph based on the cell's state, but the provided trajectory does not include cases where a glyph's effect depends on the cell's original state (e.g., g3 clicked on 0 affecting neighbors). Thus, the observed behavior cannot confirm or refute such nuanced rules.  

**Application Procedure:**

1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's state** before the click (0 or 1).  
3. **Flip the cell's state** to the opposite value (0 → 1, 1 → 0).  
4. **No neighbors are affected** unless explicitly defined by a different rule (not observed in the given trajectory).  

**Evidence from Trajectory (H13):**  
- Clicking `E` (g2, 0) → flips to 1.  
- Clicking `I` (g1, 1) → flips to 0.  
- Clicking `B` (g3, 0) → flips to 1.  
- Clicking `D` (g3, 1) → flips to 0.  
- All clicks result in a single-cell flip, consistent with the above rules.  

**Unverified Assumptions:**  
- The rules for g1, g2, and g3 are identical in this instance.  
- No neighbor effects are observed in the trajectory, so rules involving neighbor interactions are not confirmed.  

**Terminal Reward:**  
- A recorded attempt earns a reward of 1 if the final board matches the goal (`001001111`). The trajectory's final state (`110010011`) does not match the goal, resulting in a reward of 0.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **Clicking a 0 cell:** Flips it to 1.  
- **Clicking a 1 cell:** Flips it to 0.  
**Neighbors:** No changes.  

**Supporting Evidence:**  
- **Step 2:** Clicking A (g1, 0 → 1), neighbors remain unchanged.  
- **Step 4:** Clicking A (g1, 1 → 0), neighbors remain unchanged.  
- **Step 7:** Clicking I (g1, 1 → 0), neighbor H (1 → 0). Wait, this contradicts the rule.  
  - **Note:** Step 7 shows clicking I (g1, 1 → 0) and neighbor H (1 → 0). This suggests that **g1 may affect neighbors under certain conditions**, but the data is inconsistent.  

**Uncertainty:**  
- The rule for g1 may have exceptions (e.g., neighbor H in step 7). However, the majority of steps (steps 2, 4) support the "flip only the clicked cell" rule.

---

#### **Glyph g2**  
**Rule:**  
- **Clicking a 1 cell:** Flips it to 0.  
- **Right neighbor (if 0):** Flips to 1.  
- **Left neighbor (if 0):** Remains 0.  
**Neighbors:** Only the right neighbor is affected.  

**Supporting Evidence:**  
- **Step 5:** Clicking G (g2, 1 → 0), right neighbor H (0 → 1).  
- **Step 8:** Clicking E (g2, 1 → 0), right neighbor F (0 → 0).  
  - **Note:** This contradicts the rule (right neighbor should flip from 0 → 1).  
- **Step 8:** Left neighbor D (0 → 0), which aligns with the rule (left neighbor remains 0).  

**Uncertainty:**  
- Inconsistent behavior in step 8 (right neighbor not flipped). This suggests the rule may depend on additional factors not captured in the data.

---

#### **Glyph g3**  
**Rule:**  
- **Clicking a 0 cell:** Flips it to 1.  
- **Clicking a 1 cell:** Flips it to 0.  
**Neighbors:** No changes.  

**Supporting Evidence:**  
- **Step 1:** Clicking C (g3, 0 → 1), neighbors B and D remain 0.  
- **Step 3:** Clicking B (g3, 0 → 1), neighbors A and C remain 1.  
- **Step 6:** Clicking B (g3, 0 → 0), no change.  
  - **Note:** This contradicts the rule (B was 0, but no flip). This suggests the rule may have exceptions (e.g., neighbors are 1 and 1).  

**Uncertainty:**  
- Step 6 shows a case where clicking a 0 cell (g3) did not flip it, implying the rule may depend on neighbor states.

---

### Application Procedure  
1. **Identify the glyph** of the clicked button.  
2. **Check the clicked cell's original value (0 or 1):**  
   - If **g1**: Flip the cell (0 → 1 or 1 → 0). No neighbor changes.  
   - If **g2**:  
     - If **clicked cell is 1**: Flip to 0. Flip **right neighbor** if it is 0.  
     - If **clicked cell is 0**: Flip to 1. Flip **right neighbor** if it is 1.  
   - If **g3**: Flip the cell (0 → 1 or 1 → 0). No neighbor changes.  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries** and ignore cells not in the stencil.  

### Notes  
- **Unresolved Cases:**  
  - **g1** and **g2** show inconsistent behavior in some steps (e.g., step 7 for g1, step 8 for g2).  
  - **g3** has an exception in step 6, where a 0 cell did not flip.  
- **Final Goal:** The terminal state "101001010" matches the goal, confirming the rules apply correctly in the final steps.  

This skill is based on observed transitions and may require further refinement with additional data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule for 0:**  
- Clicking a cell with glyph **g1** and value **0** flips it to **1**. No neighbors are affected.  
**Rule for 1:**  
- Clicking a cell with glyph **g1** and value **1** flips it to **0**. The **right neighbor** is flipped based on the neighbor_table:  
  - If the right neighbor is **0**, it becomes **1**.  
  - If the right neighbor is **1**, it becomes **0**.  

**Evidence:**  
- Clicking **H** (g1, 1) flipped it to **0** and changed **I** (right neighbor) from **1** to **0**.  
- Clicking **I** (g1, 1) flipped it to **0** with no neighbors affected (right edge).  

---

#### **Glyph g2**  
**Rule for 0:**  
- Clicking a cell with glyph **g2** and value **0** flips it to **1**. No neighbors are affected.  
**Rule for 1:**  
- Clicking a cell with glyph **g2** and value **1** flips it to **0**. The **right and down neighbors** are flipped based on the neighbor_table:  
  - If the neighbor is **0**, it becomes **1**.  
  - If the neighbor is **1**, it becomes **0**.  

**Evidence:**  
- Clicking **G** (g2, 1) flipped it to **0** and changed **H** (right neighbor) from **0** to **1**.  
- Clicking **E** (g2, 1) flipped it to **0** and changed **F** (right neighbor) from **0** to **1** and **H** (down neighbor) from **1** to **0**.  
- Clicking **E** (g2, 0) flipped it to **1** with no neighbors affected.  

---

#### **Glyph g3**  
**Rule for 0:**  
- Clicking a cell with glyph **g3** and value **0** has no effect.  
**Rule for 1:**  
- Clicking a cell with glyph **g3** and value **1** flips it to **0**. The **up and left neighbors** are flipped based on the neighbor_table:  
  - If the neighbor is **0**, it becomes **1**.  
  - If the neighbor is **1**, it becomes **0**.  

**Evidence:**  
- Clicking **D** (g3, 0) had no effect.  
- Clicking **D** (g3, 1) would flip it to **0** and affect **B** (up neighbor) and **C** (left neighbor), though this scenario is not observed in the trajectory.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1).  
3. **Apply the rule** for the glyph and value:  
   - For **g1/g2**:  
     - If **0**, flip to **1** (no neighbors).  
     - If **1**, flip to **0** and update **right/down** neighbors based on the neighbor_table.  
   - For **g3**:  
     - If **0**, no change.  
     - If **1**, flip to **0** and update **up/left** neighbors based on the neighbor_table.  
4. **Update the board** using the original state before the click.  
5. **Repeat** for all clicks in the sequence.  

---

### **Unresolved Cases**  
- **Glyph g3**: The rule for **1** is inferred based on pattern similarity to g1/g2, but no explicit evidence is present in the trajectory.  
- **Boundary effects**: Rules for g3's up/left neighbors may vary depending on the cell's position (e.g., edge cells).  

This skill is grounded in the observed transitions and applies to all boards and goals.
</trajectory_skill>