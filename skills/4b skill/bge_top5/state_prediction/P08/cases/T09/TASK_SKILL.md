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