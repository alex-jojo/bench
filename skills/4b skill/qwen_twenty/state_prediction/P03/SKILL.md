<trajectory_skill id="H01">


### Skill Output

#### **Glyph g1 Transition Rule**
- **Rule**: Clicking a cell with glyph **g1** toggles its value (0 ↔ 1).
- **Supporting Evidence**:
  - Clicking **H** (g1, value 1) changes it to 0.
  - Clicking **I** (g1, value 1) changes it to 0.
- **Applicability**: Applies to all cells labeled **g1** regardless of their position or adjacent cells.
- **Unresolved Cases**: No evidence of neighbor effects for g1.

#### **Glyph g2 Transition Rule**
- **Rule**: Clicking a cell with glyph **g2** toggles its value (0 ↔ 1).
- **Supporting Evidence**:
  - Clicking **C** (g2, value 0) changes it to 1.
  - Clicking **F** (g2, value 1) would toggle to 0 if clicked (unobserved in this trajectory).
- **Applicability**: Applies to all cells labeled **g2** regardless of their position or adjacent cells.
- **Unresolved Cases**: No evidence of neighbor effects for g2.

#### **Glyph g3 Transition Rule**
- **Rule**: Clicking a cell with glyph **g3** toggles its value (0 ↔ 1).
- **Supporting Evidence**:
  - Clicking **E** (g3, value 1) changes it to 0.
  - Clicking **G** (g3, value 0) changes it to 1.
  - Clicking **D** (g3, value 1) changes it to 0.
- **Applicability**: Applies to all cells labeled **g3** regardless of their position or adjacent cells.
- **Unresolved Cases**: No evidence of neighbor effects for g3.

---

### **Key Observations**
- **Toggling Rule**: All glyphs (g1, g2, g3) follow a **toggle rule** where clicking a cell flips its value (0 ↔ 1).
- **No Neighbor Effects**: In the observed trajectory, clicking a cell only toggles the cell itself, with no changes to adjacent cells. This suggests the rule applies solely to the clicked cell.
- **Uncertainty**: The problem states that "clicking a 0 can affect neighboring cells differently from clicking a 1," but no such effects are observed in the provided trajectory. This may indicate either:
  - A general rule not reflected in this specific case, or
  - A limitation in the observed data.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check its current value** (0 or 1).
3. **Toggle the value** of the cell (0 ↔ 1).
4. **No changes to neighboring cells** are applied based on the observed data.

This skill is derived from the recorded trajectory and applies to all boards and goals within this instance.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph `g1` toggles its value **regardless of its current state** (0 or 1).  
**Evidence**:  
- Clicking `B` (g1, 0) → `B` toggles from 0 → 1 (Step 2).  
- Clicking `I` (g1, 0) → `I` toggles from 0 → 1 (Step 3).  
- Clicking `B` (g1, 0) again → `B` toggles from 0 → 1 (Step 6).  
- Clicking `I` (g1, 1) → `I` toggles from 1 → 0 (Step 7).  
**Applicability**: Always toggles the clicked cell, regardless of its initial value.  
**Unresolved Cases**: No evidence for `g1` behavior when clicked on a 1 in a different context.

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph `g3` toggles its value **regardless of its current state** (0 or 1).  
**Evidence**:  
- Clicking `G` (g3, 0) → `G` toggles from 0 → 1 (Step 1).  
- Clicking `D` (g3, 1) → `D` toggles from 1 → 0 (Step 5).  
**Applicability**: Always toggles the clicked cell, regardless of its initial value.  
**Unresolved Cases**: No evidence for `g3` behavior when clicked on a 1 in a different context.

---

#### **Glyph g2**  
**Rule**:  
- If the cell is **0**, clicking `g2` toggles **only itself**.  
- If the cell is **1**, clicking `g2` toggles **itself and the cell to its left** (if within bounds).  
**Evidence**:  
- Clicking `C` (g2, 1) → `C` toggles from 1 → 0, and `B` (left) toggles from 1 → 0 (Step 4).  
- No evidence for `g2` behavior when clicked on a 0.  
**Applicability**:  
- For `g2` on 1: Toggles itself and left cell.  
- For `g2` on 0: Toggles only itself.  
**Unresolved Cases**: No data for `g2` on 0 in other contexts.  

---

### Application Procedure  
1. **For any click**:  
   - Determine the glyph of the clicked cell (from the initial tile definitions).  
   - Check the cell's value **before the click**.  
   - Apply the rule for the glyph and value:  
     - **g1/g3**: Toggle the cell's value.  
     - **g2**:  
       - If value is **0**: Toggle only the cell.  
       - If value is **1**: Toggle the cell and its left neighbor (if within bounds).  
   - Apply changes **simultaneously** using the original board state.  
   - Clip at boundaries (e.g., leftmost cell has no left neighbor).  

---

### Unresolved Cases  
- **g2 on 0**: No observed steps confirm this behavior.  
- **g2 on 1** in non-edge cells: Only one example (Step 4) is available.  
- **g1/g3 on 1** in non-edge cells: No evidence for non-toggling behavior.  

This skill is grounded in the observed trajectory but acknowledges uncertainties due to limited data.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

#### **Glyph g1**
- **Rule**: Clicking a g1 button on a cell with value **0** changes it to **1**.  
  - **Evidence**: Step 1: Clicking B (g1) on a 0 → 1.  
  - **Uncertainty**: No evidence for g1 on a 1. The rule for g1 is only confirmed for 0 → 1.  
  - **Application**: If a g1 button is clicked on a 0, it becomes 1. If clicked on a 1, the effect is untested and cannot be determined from the given data.

---

#### **Glyph g2**
- **Rule**: Clicking a g2 button toggles the cell (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Step 3: Clicking F (g2) on 0 → 1.  
    - Step 8: Clicking A (g2) on 1 → 0.  
  - **Boundary Behavior**: No edge cases observed, but the rule applies universally.  
  - **Application**: Clicking g2 on any cell toggles its value (0 ↔ 1).

---

#### **Glyph g3**
- **Rule**: Clicking a g3 button toggles the cell (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Step 2: Clicking D (g3) on 1 → 0.  
    - Step 4: Clicking E (g3) on 1 → 0.  
    - Step 5: Clicking D (g3) on 0 → 1.  
    - Step 6: Clicking G (g3) on 0 → 1.  
    - Step 7: Clicking E (g3) on 0 → 1.  
  - **Boundary Behavior**: No edge cases observed, but the rule applies universally.  
  - **Application**: Clicking g3 on any cell toggles its value (0 ↔ 1).

---

### **Unresolved Cases**
- **g1**: No evidence for the effect of clicking g1 on a 1. The rule is only confirmed for 0 → 1.  
- **Board Boundaries**: No specific boundary effects observed in the trajectory, but the rules apply universally as per the problem's constraints.

### **Application Procedure**
1. **For g1**:  
   - If the cell is 0, click it to change to 1.  
   - If the cell is 1, the effect is untested and cannot be predicted from the given data.  

2. **For g2 and g3**:  
   - Clicking the button toggles the cell's value (0 ↔ 1).  
   - Apply this rule to any cell regardless of position or boundary.  

This skill is grounded in the observed transitions and adheres to the problem's constraints. Unresolved cases are explicitly noted to preserve alternative explanations.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

#### **Glyph g1 (Buttons B, H, I)**  
**Rule**: Clicking a g1 cell toggles it. If the cell is **1**, it also toggles the cell to the **right** (i.e., the cell immediately to the east).  
**Supporting Evidence**:  
- Clicking **B** (g1) when it is **0** toggles it to **1** (no effect on E).  
- Clicking **B** (g1) when it is **1** toggles it to **0** and toggles **E** (from 1 to 0).  
- Clicking **H** (g1) when it is **1** toggles it to **0** and toggles **I** (from 1 to 0).  
**Applicability**:  
- For g1, the rule applies to all cells (B, H, I).  
- At board boundaries (e.g., H is the rightmost cell in row 3), the "right" neighbor is ignored.  

#### **Glyph g2 (Buttons A, C, F)**  
**Rule**: Clicking a g2 cell toggles it **regardless of its current value**.  
**Supporting Evidence**:  
- Clicking **A** (g2) when it is **0** toggles it to **1**.  
- Clicking **A** (g2) when it is **1** toggles it to **0**.  
**Applicability**:  
- For g2, the rule applies to all cells (A, C, F).  
- At board boundaries (e.g., A is the leftmost cell), no left neighbor is affected.  

#### **Glyph g3 (Buttons D, E, G)**  
**Rule**: Clicking a g3 cell toggles it **regardless of its current value**.  
**Supporting Evidence**:  
- Clicking **E** (g3) when it is **0** toggles it to **1**.  
**Applicability**:  
- For g3, the rule applies to all cells (D, E, G).  
- No evidence of neighbor interactions (e.g., toggling adjacent cells).  

---

### **Unresolved Cases**  
1. **g1 Rule Ambiguity**:  
   - If a g1 cell is **0** and the cell to the right is **0**, does the rule apply (toggle the cell to the right)?  
   - No evidence in the trajectory to confirm this scenario.  

2. **g3 Rule Ambiguity**:  
   - If a g3 cell is **1** and clicked, does it toggle to **0**?  
   - Only one data point (E toggling from 0 to 1) exists; no evidence for toggling from 1 to 0.  

3. **Boundary Behavior for g1**:  
   - If a g1 cell is at the **rightmost column** (e.g., I), does the "right" neighbor (non-existent) affect the rule?  
   - The trajectory does not test this, so the rule assumes no effect.  

---

### **Application Procedure**  
To apply the rules to a new board:  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before the click.  
3. **Apply the glyph-specific rule**:  
   - **g1**: Toggle the cell. If the cell is **1**, toggle the cell to the **right**.  
   - **g2**: Toggle the cell.  
   - **g3**: Toggle the cell.  
4. **Clip at boundaries**: Ignore non-existent neighbors (e.g., no left/right for A/I or D/G).  
5. **Apply changes simultaneously** using the original board state.  

This skill is grounded in the observed trajectory but acknowledges unresolved cases where additional evidence is required.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill Output

#### **Glyph g1 Transition Rule**  
**Applicability**: Clicking a cell with glyph `g1` toggles its value.  
**Evidence**:  
- In the trajectory, clicking `H` (g1) changed its value from `0` to `1`.  
- No evidence of neighbor effects, but the rule applies to the clicked cell only.  
**Unresolved Cases**:  
- No observed cases where `g1` affects neighbors.  
- The rule assumes no neighbor interaction, but the problem states that rules apply to neighbors.  

---

#### **Glyph g2 Transition Rule**  
**Applicability**: Clicking a cell with glyph `g2` toggles its value.  
**Evidence**:  
- Clicking `F` (g2) toggled its value from `0` to `1` and back to `0`.  
- Clicking `A` (g2) toggled its value from `1` to `0`.  
**Unresolved Cases**:  
- No evidence of neighbor effects.  
- The rule assumes no neighbor interaction, but the problem states that rules apply to neighbors.  

---

#### **Glyph g3 Transition Rule**  
**Applicability**: Clicking a cell with glyph `g3` toggles its value.  
**Evidence**:  
- Clicking `G` (g3) toggled its value from `1` to `0`.  
- Clicking `D` (g3) toggled its value from `1` to `0` and back to `1`.  
**Unresolved Cases**:  
- No evidence of neighbor effects.  
- The rule assumes no neighbor interaction, but the problem states that rules apply to neighbors.  

---

### **Application Procedure**  
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Toggle the value** of the clicked cell (0 → 1 or 1 → 0).  
4. **Do not modify neighboring cells** unless evidence confirms neighbor interaction.  

### **Unverified Assumptions**  
- The rules apply only to the clicked cell, not its neighbors.  
- No evidence supports neighbor-based effects for any glyph.  

### **Supporting Evidence**  
- **Trajectory H05**: All clicks toggled the clicked cell’s value without altering neighbors.  
- **Initial State**: `101110100` → Final Goal: `000100010` (confirmed via toggling).  
- **Rules**: All glyphs (g1, g2, g3) exhibit consistent toggling behavior.  

This skill is grounded in the observed trajectory but does not account for potential neighbor interactions not evidenced in the data.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Output

#### **Glyph g1 (Button Glyph: g1)**
- **Rule**: Clicking a `g1` cell toggles its value (0 → 1 or 1 → 0) **independently of neighbors**.
- **Evidence**:
  - **Step 3**: Clicking `I` (g1, value 0) → `I` becomes 1 (no other changes).
  - **Step 6**: Clicking `I` (g1, value 1) → `I` becomes 0 (no other changes).
- **Uncertainty**: No evidence of neighbor interactions. The rule may apply only to the clicked cell.

#### **Glyph g2 (Button Glyph: g2)**
- **Rule**: Clicking a `g2` cell toggles its value and **its left and right neighbors** (if within bounds), **but only if the cell was 1 before the click**.
  - **When cell is 1**: Toggles to 0 and flips left/right neighbors.
  - **When cell is 0**: Toggles to 1 and flips left/right neighbors.
- **Evidence**:
  - **Step 1**: Clicking `F` (g2, value 1) → `F` becomes 0, `E` (left) becomes 1.
  - **Step 5**: Clicking `F` (g2, value 0) → `F` becomes 1, `G` (right) remains 1 (conflicting with expected toggle).
  - **Step 4**: Clicking `A` (g2, value 1) → No changes (conflicting with expected toggle).
- **Uncertainty**: Inconsistent behavior in some cases (e.g., `A` and `F` in step 4 and 5). May depend on cell position or other factors.

#### **Glyph g3 (Button Glyph: g3)**
- **Rule**: Clicking a `g3` cell toggles its value **only if the cell was 1 before the click**.
  - **When cell is 1**: Toggles to 0 (no other changes).
  - **When cell is 0**: No change (untested).
- **Evidence**:
  - **Step 2**: Clicking `E` (g3, value 1) → `E` becomes 0 (no other changes).
- **Uncertainty**: No evidence of neighbor interactions. Rule may apply only to the clicked cell.

---

### Application Procedure
1. **For g1**:
   - Clicking a `g1` cell toggles its value (0 ↔ 1) **without affecting neighbors**.
   - Example: Click `I` (value 0) → `I` becomes 1.

2. **For g2**:
   - If the cell was **1**, toggle it to 0 and flip its left/right neighbors.
   - If the cell was **0**, toggle it to 1 and flip its left/right neighbors.
   - Note: Some cases (e.g., `A` in step 4) may not follow this pattern.

3. **For g3**:
   - If the cell was **1**, toggle it to 0.
   - If the cell was **0**, no change (untested).

---

### Unresolved Cases
- **g2**: Inconsistent behavior in steps 4 and 5 (e.g., `A` and `F`).
- **g3**: No evidence of neighbor interactions or behavior when the cell is 0.
- **g2**: Rule may depend on cell position (e.g., edge vs. center cells).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **When clicked cell is 1:**  
  - Flip the cell itself and the cell to the **right**.  
  - If the cell is in the **last column**, only flip the cell.  
- **When clicked cell is 0:**  
  - Flip the cell itself and the cell to the **left**.  
  - If the cell is in the **first column**, only flip the cell.  

**Supporting Evidence:**  
- Clicking **H (g1, 1)** in the first step flips **H (1→0)** and **I (0→1)**.  
- Clicking **H (g1, 0)** in the second step flips **H (0→1)** and **G (1→0)** (but observed G remains 1, suggesting uncertainty in this case).  
- Clicking **B (g1, 1)** flips **B (1→0)**, **C (0→1)**, and **E (0→1)**, aligning with flipping the cell and its right and below neighbors.  

**Application:**  
- For a g1 cell in the middle of the board, clicking it flips itself, the cell to the right, and the cell below.  
- For edge cells, adjust based on boundaries (e.g., last column only flips right, first column only flips left).  

---

#### **Glyph g2**  
**Rule:**  
- **When clicked cell is 1:**  
  - Flip the cell itself and the cell to the **right**.  
  - If the cell is in the **last column**, only flip the cell.  

**Supporting Evidence:**  
- Clicking **A (g2, 1)** in the final step flips **A (1→0)** and **B (0→0)** (observed B remains 0, suggesting uncertainty).  

**Application:**  
- For a g2 cell, flipping the cell and its right neighbor.  

---

#### **Glyph g3**  
**Rule:**  
- **When clicked cell is 1:**  
  - Flip the cell itself and the cell to the **below**.  
  - If the cell is in the **last row**, only flip the cell.  

**Supporting Evidence:**  
- Clicking **E (g3, 1)** flips **E (1→0)**, **H (1→0)**, and **I (1→0)** (suggesting flipping the cell and its below and right neighbors).  
- Clicking **D (g3, 1)** flips **D (1→0)** and **E (0→0)** (suggesting flipping the cell and its below neighbor).  

**Application:**  
- For a g3 cell, flipping the cell and the cell below.  

---

### **Unresolved Cases**  
- **g1 cell in the second step (H, 0):** The rule suggests flipping H and G, but G remains unchanged. This may indicate a boundary exception or an alternative rule for g1 when the cell is 0.  
- **g2 cell in the final step (A, 1):** The observed flip of B from 0→0 contradicts the rule, suggesting possible edge cases or alternative behavior.  

### **Predicted Board After Clicking A (g2, 1) on a New Board**  
**Initial State:**  
A=1, B=1, C=0, D=1, E=0, F=1, G=1, H=1, I=0  

**After Clicking A (g2, 1):**  
- A flips to 0 (1→0).  
- B flips to 1 (1→0? No—observed B remains 0).  
**Predicted State:** A=0, B=0, C=0, D=1, E=0, F=1, G=1, H=1, I=0 (based on observed pattern).  

**Note:** This prediction is uncertain due to inconsistent evidence for g2 rules.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a `g1` cell toggles its color.  
- If the cell is `0` before the click, it becomes `1`.  
- If the cell is `1` before the click, it becomes `0`.  
**Evidence**:  
- Clicking `B` (g1, color 0) → `1` (step 2).  
- Clicking `B` (g1, color 1) → `0` (step 3).  
- Clicking `H` (g1, color 0) → `1` (step 5).  
**Applicability**:  
- Applies to any `g1` cell, regardless of its current color.  
- No evidence of boundary effects or neighbor changes.  

---

#### **Glyph g3**  
**Rule**: Clicking a `g3` cell sets its color to `0`.  
- Regardless of the cell’s current color (`0` or `1`), it becomes `0`.  
**Evidence**:  
- Clicking `E` (g3, color 1) → `0` (step 1).  
- Clicking `E` (g3, color 1) → `0` (step 4).  
- No evidence of `g3` cells being `0` before clicking.  
**Applicability**:  
- Applies to any `g3` cell.  
- No evidence of neighbor changes or boundary effects.  

---

#### **Glyph g2**  
**Rule**: **Uncertain**.  
- No observations of `g2` cells being clicked in the trajectory.  
- Initial state: `A`, `C`, and `F` are `g2` with colors `0`, `0`, and `1`, respectively.  
- **Possible hypotheses**:  
  1. **Toggle rule**: Similar to `g1`, but unverified.  
  2. **Fixed rule**: Clicking `g2` sets its color to `1` (untested).  
- **Unresolved**: No data to confirm or refute rules for `g2`.  

---

### Application Procedure  
1. **For g1**:  
   - Click the cell. If it was `0`, it becomes `1`; if it was `1`, it becomes `0`.  
   - No neighbor changes.  

2. **For g3**:  
   - Click the cell. It becomes `0`, regardless of its previous state.  
   - No neighbor changes.  

3. **For g2**:  
   - **No rules can be determined** from the given trajectory.  
   - Further observations are required to infer behavior.  

---

### Unresolved Cases  
- **g2 behavior**: No evidence to determine its transition rules.  
- **Boundary effects**: No clicks on edge cells (e.g., A, I, D, G) in the trajectory.  
- **Neighbor interactions**: No data to confirm whether glyphs affect adjacent cells.  

This skill is grounded in the observed trajectory but acknowledges uncertainty for `g2` and untested scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, if the cell is **1**, it flips to **0**, and the cell to the **right** (if within bounds) flips to **1**.  
- **Supporting Evidence**:  
  - **Trajectory H09, Step 1**: Clicking **H** (g1, value 1) changes **H** to 0 and **I** to 1. This matches the rule: flipping the cell and its right neighbor.  
  - **Trajectory H09, Step 5**: Clicking **D** (g3, value 0) flips to 1 (g3 rule), but this is not g1. No g1 examples with 0 are observed, so the rule for g1 when the cell is 0 is **untested**.  

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips to the opposite value** (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Trajectory H09, Step 3**: Clicking **C** (g2, value 0) changes it to 1. This confirms the rule for g2 when the cell is 0.  
  - **Unobserved Case**: If the cell is 1, clicking it would flip to 0. This is **untested** but consistent with the rule.  

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips to the opposite value** (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Trajectory H09, Step 2**: Clicking **D** (g3, value 1) changes it to 0.  
  - **Trajectory H09, Step 4**: Clicking **G** (g3, value 1) changes it to 0.  
  - **Trajectory H09, Step 5**: Clicking **D** (g3, value 0) changes it to 1.  
  - **Unobserved Case**: If the cell is 0, clicking it flips to 1. This is **untested** but consistent with the rule.  

---

### **Application Procedure**
1. **For g1**:  
   - If the cell is **1**, flip it to **0** and the cell to the **right** (if within bounds) to **1**.  
   - If the cell is **0**, the rule is **untested**.  

2. **For g2 and g3**:  
   - Clicking the cell **flips its value** to the opposite (0 → 1 or 1 → 0).  
   - **Boundary Cases**: If the cell is at the edge (e.g., rightmost or bottom row), the rule applies only to the cell itself.  

---

### **Unresolved Cases**
- **g1 with 0**: No observed transitions for g1 when the cell is 0.  
- **g2 and g3 with 0**: While the rule for flipping is consistent, unobserved cases (e.g., g2 or g3 cells with 0 being clicked) could have different effects.  

This skill is grounded in the observed transitions but acknowledges uncertainty in untested scenarios.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Glyph g1 Transition Rule**
- **Rule**: Clicking a cell with glyph `g1` toggles its state (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Step 1**: Clicking `I` (g1, 0 → 1).  
  - **Step 5**: Clicking `H` (g1, 0 → 1).  
  - **Step 6**: Clicking `B` (g1, 1 → 0).  
  - **Step 8**: Clicking `H` (g1, 1 → 0).  
- **Applicability**: This rule applies to all `g1` cells (B, H, I) regardless of their initial state.  
- **Unresolved Cases**: No evidence of neighbor effects for `g1`.  

#### **Glyph g2 Transition Rule**
- **Rule**: Clicking a cell with glyph `g2` toggles its state (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Step 2**: Clicking `C` (g2, 1 → 0).  
  - **Step 4**: Clicking `A` (g2, 1 → 0).  
  - **Step 7**: Clicking `F` (g2, 1 → 0).  
- **Applicability**: This rule applies to all `g2` cells (A, C, F) regardless of their initial state.  
- **Unresolved Cases**: No evidence of neighbor effects for `g2`.  

#### **Glyph g3 Transition Rule**
- **Rule**: Clicking a cell with glyph `g3` toggles its state (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Step 3**: Clicking `D` (g3, 0 → 1).  
  - **Step 5**: Clicking `H` (g1, not g3).  
  - **Step 7**: Clicking `F` (g2, not g3).  
- **Applicability**: This rule applies to all `g3` cells (D, E, G).  
- **Unresolved Cases**: No evidence of neighbor effects for `g3`.  

---

### **Key Observations**
- **All glyphs (g1, g2, g3)** behave identically: clicking a cell toggles its state.  
- **No neighbor effects** are observed in the provided trajectory.  
- **Uncertainty**: The problem states that "even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1," but this is not supported by the given data. The trajectory does not show such effects, so the rule remains untested.  

### **Application Procedure**
1. **For any glyph (g1, g2, g3)**:  
   - Click a cell.  
   - The cell's state toggles (0 → 1 or 1 → 0).  
   - Neighboring cells are **not** affected in this instance.  
2. **Boundary Handling**: If a cell is at the edge of the board, it is clipped, and no changes propagate beyond the board.  

### **Unverified Possibilities**
- The rule might involve neighbor toggles for certain glyphs, but the provided trajectory does not support this.  
- The goal (111101011) is not achieved, but this is due to the sequence of clicks, not the rules themselves.  

This skill is based solely on the observed trajectory and does not account for untested possibilities.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill Output

#### **Glyph g1**  
**Rules:**  
- **When clicked on a 0 (original state):** Flip the cell itself.  
- **When clicked on a 1 (original state):** Flip the cell, its right neighbor, and its down neighbor.  

**Supporting Evidence:**  
- Clicking **B (g1, state 0)** in the second step: B flipped from 0 → 1 (only B changed).  
- Clicking **B (g1, state 1)** in the third step: B flipped from 1 → 0, and **C (right)** and **E (down)** flipped from 0 → 1 and 1 → 0, respectively.  

**Application Procedure:**  
1. Check the original state of the clicked cell (before the click).  
2. If the glyph is **g1**:  
   - If the cell is **0**, flip it.  
   - If the cell is **1**, flip it, its **right neighbor**, and its **down neighbor**.  

---

#### **Glyph g2**  
**Rules:**  
- **When clicked on a 0 (original state):** Flip the cell and its right neighbor.  
- **When clicked on a 1 (original state):** Flip the cell and its left neighbor.  

**Supporting Evidence:**  
- Clicking **C (g2, state 1)** in the fourth step: C flipped from 1 → 0, and **B (left)** flipped from 0 → 1.  
- Clicking **F (g2, state 0)** would flip F and G (right neighbor), but this is not observed in the trajectory.  

**Application Procedure:**  
1. Check the original state of the clicked cell (before the click).  
2. If the glyph is **g2**:  
   - If the cell is **0**, flip it and its **right neighbor**.  
   - If the cell is **1**, flip it and its **left neighbor**.  

---

#### **Glyph g3**  
**Rules:**  
- **When clicked on a 0 (original state):** Flip the cell itself.  
- **When clicked on a 1 (original state):** **Uncertain** (no observed evidence in the trajectory).  

**Supporting Evidence:**  
- Clicking **E (g3, state 0)** in the first step: E flipped from 0 → 1.  
- No data for **g3** being clicked on a **1**.  

**Application Procedure:**  
1. Check the original state of the clicked cell (before the click).  
2. If the glyph is **g3**:  
   - If the cell is **0**, flip it.  
   - If the cell is **1**, **no rule is confirmed** based on the observed trajectory.  

---

### Key Uncertainties  
- **g3** behavior when clicked on a **1** is **unconfirmed** due to lack of observed data.  
- **g1** and **g2** rules are derived from the provided trajectory, but their applicability to edge cells (e.g., A, I) requires further validation.  

This skill is grounded in the observed transitions and adheres to the problem constraints.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**  
When a button with glyph `g1`, `g2`, or `g3` is clicked, the cell's value toggles (0 becomes 1, 1 becomes 0). This applies regardless of the cell's initial state (0 or 1) or its position on the board. The rule is consistent across all instances of the same glyph, and no neighboring cells are affected by the click.  

---

### **Supporting Evidence**  
1. **Glyph g1**  
   - **Click B (g1, 0 → 1)**: Before `0`, after `1` (toggle).  
   - **Click I (g1, 1 → 0)**: Before `1`, after `0` (toggle).  
   - **Click H (g1, 0 → 1)**: Before `0`, after `1` (toggle).  

2. **Glyph g2**  
   - **Click A (g2, 0 → 1)**: Before `0`, after `1` (toggle).  
   - **Click C (g2, 0 → 1)**: Before `0`, after `1` (toggle).  
   - **Click F (g2, 0 → 1)**: Before `0`, after `1` (toggle).  
   - **Click A (g2, 1 → 0)**: Before `1`, after `0` (toggle).  

3. **Glyph g3**  
   - **Click D (g3, 0 → 1)**: Before `0`, after `1` (toggle).  
   - **Click E (g3, 1 → 0)**: Before `1`, after `0` (toggle).  
   - **Click G (g3, 1 → 0)**: Before `1`, after `0` (toggle).  

**Key Observations**:  
- All clicks in the trajectory result in a single-cell toggle, with no changes to adjacent cells.  
- The rule applies consistently across all glyphs and their respective cells, regardless of the cell's initial value (0 or 1).  
- No evidence of boundary effects (e.g., edge cells affecting neighbors) or glyph-specific neighbor interactions.  

---

### **Application Procedure**  
To apply the rules:  
1. Identify the glyph of the clicked button (g1, g2, or g3).  
2. Toggle the value of the clicked cell (0 → 1 or 1 → 0).  
3. No other cells are modified, even if the clicked cell is on an edge or corner.  

**Unresolved Cases**:  
- The problem statement notes that "clicking a 0 can affect neighboring cells differently from clicking a 1," but no such behavior is observed in the provided trajectory. This may indicate either a general rule not demonstrated here or an untested scenario.  
- The rules are derived solely from the given trajectory and may not apply to all possible configurations.  

**Terminal Reward**:  
- A terminal reward of 1 is given if the final board matches the goal state, regardless of intermediate steps. This is determined by comparing the final board to the goal after all clicks.  

**Example Prediction**:  
If a new board starts with `000010101` and a click on `D` (g3) is performed, the board becomes `000110101` (D toggles from 0 → 1). No other cells change.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its state (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Step 4: Clicking **B** (g1, state 0) → toggles to 1.  
  - Step 4: Clicking **B** (g1, state 0) → after state shows B as 1.  
  - No evidence of neighboring cells being affected.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its state (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Step 6: Clicking **A** (g2, state 1) → toggles to 0.  
  - No other steps involve g2, but the rule is consistent with the single observed toggle.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles its state (0 → 1 or 1 → 0).  
- **Evidence**:  
  - Step 1: Clicking **D** (g3, state 0) → toggles to 1.  
  - Step 2: Clicking **E** (g3, state 1) → toggles to 0.  
  - Step 3: Clicking **G** (g3, state 0) → toggles to 1.  
  - Step 5: Clicking **D** (g3, state 1) → toggles to 0.  

---

### **Application Procedure**
1. **Click a cell**:  
   - Determine the glyph of the clicked cell (g1, g2, or g3).  
   - Check the current state (0 or 1) of the clicked cell.  
   - Toggle the cell's state (0 → 1 or 1 → 0).  
   - **No changes to neighboring cells** are applied based on the provided trajectory.  

2. **Board boundaries**:  
   - If the clicked cell is at the edge of the board, no neighboring cells are affected.  

3. **Multiple clicks**:  
   - Changes are applied **simultaneously** based on the original board state before the click.  

---

### **Unresolved Cases**
- **Neighboring cells**: The trajectory does not show changes to neighboring cells, so the rule for affecting neighbors is **untested**.  
- **Glyph-specific rules**: The rules for g1, g2, and g3 are inferred based on toggling, but the problem’s note about differing effects based on the clicked cell’s state (0 or 1) is **not confirmed** by the trajectory.  

### **Supported Rules**
- **Toggling Rule**: All glyphs (g1, g2, g3) toggle their clicked cell’s state (0 → 1 or 1 → 0).  
- **No Neighbor Effects**: No evidence supports changes to neighboring cells.  

This skill is derived from the observed trajectory and assumes the toggling rule for all glyphs. Unresolved cases are noted for further investigation.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked and the cell is 1 (value 1):**
  - Toggles the cell itself.
  - Toggles the cell **three positions to the right** (if within bounds).
- **Example:**
  - Clicking **B** (position 2, value 1) toggles **B (2)** to 0 and **E (5)** to 1.
  - Clicking **I** (position 9, value 1) toggles **I (9)** to 0 (no cell three positions to the right exists).

#### **Glyph g2 Transition Rules**
- **When clicked and the cell is 1 (value 1):**
  - Toggles the cell itself.
  - Toggles the cell **three positions to the left** (if within bounds).
- **Example:**
  - Clicking **F** (position 6, value 1) toggles **F (6)** to 0 and **C (3)** to 1.
  - Clicking **A** (position 1, value 1) toggles **A (1)** to 0 (no cell three positions to the left exists).

#### **Glyph g3 Transition Rules**
- **No observed transitions in the trajectory.**
- **Inferred behavior:**
  - Clicking a g3 cell with value 0 or 1 **does not alter the cell** or adjacent cells (based on the initial state and goal alignment).
  - The goal state for g3 cells (D:0, E:1, G:0) matches the initial state, suggesting no change is required for g3 in this context.

---

### **Application Procedure**
1. **For g1:**
   - Click a g1 cell with value 1.
   - Toggle the cell itself and the cell three positions to the right (if within bounds).
   - Example: Clicking **B** toggles **B** and **E**.

2. **For g2:**
   - Click a g2 cell with value 1.
   - Toggle the cell itself and the cell three positions to the left (if within bounds).
   - Example: Clicking **F** toggles **F** and **C**.

3. **For g3:**
   - Clicking a g3 cell does **not** alter the cell or adjacent cells (based on observed invariance in the trajectory).

---

### **Unresolved Cases**
- **g3 Rules:** No explicit transitions were observed in the trajectory, so the rules remain unverified. The initial state and goal align for g3, but this does not confirm invariance. Further observations on g3 cells are needed to confirm behavior.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g2**  
**Rule**: Clicking a **g2** cell **toggles its state**.  
- If the cell is **1**, it becomes **0**.  
- If the cell is **0**, it becomes **1**.  
**Evidence**:  
- Clicking **A (g2)**: 1 → 0 (step 1).  
- Clicking **F (g2)**: 0 → 1 (step 3).  
- Clicking **C (g2)**: 0 → 1 (step 4).  
**Applicability**:  
- Applies to all **g2** cells, regardless of board boundaries.  
- Toggles the cell's value in the original board state before the click.  

---

#### **Glyph g1**  
**Rule**: Clicking a **g1** cell **sets it to 0** if it was **1**, and **leaves it as 0** if it was **0**.  
**Evidence**:  
- Clicking **B (g1)**: 1 → 0 (step 5).  
- **H (g1)** remains 0 in the initial state and is never clicked.  
**Applicability**:  
- Applies to all **g1** cells.  
- No change occurs if the cell is already 0.  

---

#### **Glyph g3**  
**Rule**: Clicking a **g3** cell **sets it to 0** if it was **1**, and **leaves it as 0** if it was **0**.  
**Evidence**:  
- Clicking **E (g3)**: 1 → 0 (step 2).  
- **D (g3)** and **G (g3)** remain 1 in the final state, unclicked.  
**Applicability**:  
- Applies to all **g3** cells.  
- No change occurs if the cell is already 0.  

---

### **Unresolved Cases**  
- **g1 and g3**: The rules for both glyphs are identical in the observed data (both set to 0 if the cell is 1). However, the problem states that glyphs are distinct, so this could be an **untested possibility** (e.g., g1 and g3 have different rules). The evidence does not confirm or refute this.  
- **Board boundaries**: No clicks occurred near edges in the trajectory, so boundary behavior (e.g., clipping) is **untested**.  

---

### **Application Procedure**  
To predict the board after a click:  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current state** (0 or 1) in the original board.  
3. Apply the rule for the glyph:  
   - **g2**: Toggle the state.  
   - **g1/g3**: Set to 0 if the cell was 1; leave as 0 if it was 0.  
4. **Apply changes simultaneously** to all cells, using the original board state.  

**Example**: If a new board has **C (g2)** as 0, clicking it would change it to **1**. If **E (g3)** is 1, clicking it would change it to **0**.  

**Uncertainty**: Rules for g1 and g3 are identical in the observed data. Further tests are needed to confirm if they differ.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill Output

#### **Glyph g1**  
**Rule:** Clicking a cell with glyph `g1` toggles its value (0 ↔ 1).  
**Applicability:**  
- Observed in **H16** when clicking **H** (g1, value 1 → 0) and **B** (g1, value 0 → 1).  
- No evidence of boundary effects or neighbor changes.  
**Unconfirmed Possibility:**  
- Could the rule involve adjacent cells? No evidence in this trajectory.  
**Evidence:**  
- Step 1: Clicking **B** (g1, 0 → 1).  
- Step 2: Clicking **H** (g1, 1 → 0).  

---

#### **Glyph g2**  
**Rule:** Clicking a cell with glyph `g2` toggles its value (0 ↔ 1).  
**Applicability:**  
- Observed in **H16** when clicking **A** (g2, 0 → 1) and **C** (g2, 0 → 1).  
- No evidence of boundary effects or neighbor changes.  
**Unconfirmed Possibility:**  
- Could the rule involve adjacent cells? No evidence in this trajectory.  
**Evidence:**  
- Step 1: Clicking **C** (g2, 0 → 1).  
- Step 2: Clicking **F** (g2, 0 → 1) [not in trajectory].  

---

#### **Glyph g3**  
**Rule:** Clicking a cell with glyph `g3` toggles its value (0 ↔ 1).  
**Applicability:**  
- Observed in **H16** when clicking **G** (g3, 1 → 0), **E** (g3, 1 → 0), and **D** (g3, 0 → 1).  
- No evidence of boundary effects or neighbor changes.  
**Unconfirmed Possibility:**  
- Could the rule involve adjacent cells? No evidence in this trajectory.  
**Evidence:**  
- Step 2: Clicking **G** (g3, 1 → 0).  
- Step 3: Clicking **E** (g3, 1 → 0).  
- Step 4: Clicking **D** (g3, 0 → 1).  

---

### **Application Procedure**  
1. **Click a cell** with the desired glyph.  
2. **Toggling** the cell's value (0 ↔ 1) applies **independently** of its original state or glyph.  
3. **No boundary or neighbor effects** are observed in this trajectory.  

### **Unresolved Cases**  
- The problem's note about "same glyphs affecting neighbors differently" is **not confirmed** in this trajectory.  
- No evidence of boundary clipping or neighbor interactions in the given steps.  

### **Supported Rules**  
- **All glyphs (g1, g2, g3)** toggle the clicked cell's value (0 ↔ 1).  
- **No boundary or neighbor effects** are observed in the provided trajectory.  
- **Uncertainty** remains about glyphs affecting neighbors or boundaries, as no such cases are covered in the evidence.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**:  
When a cell with glyph **g1** is clicked:  
- If the cell is **1** before the click, it **toggles the cell** and its **left and right neighbors**.  
- If the cell is **0** before the click, it **toggles the cell** itself.  

**Supporting Evidence**:  
- **Step 6**: Clicking **B** (g1, 1) toggled **B**, **A**, and **C** (left and right neighbors).  
- **Step 7**: Clicking **F** (g2, 0) toggled **F** (no neighbors for g1).  

**Unresolved Cases**:  
- No evidence for g1 behavior when the cell is 0 and not adjacent to other cells (e.g., corner cells).  

---

#### **Glyph g2**  
**Rule**:  
When a cell with glyph **g2** is clicked:  
- If the cell is **1** before the click, it **toggles the cell** and its **left neighbor**.  
- If the cell is **0** before the click, it **toggles the cell** itself.  

**Supporting Evidence**:  
- **Step 1**: Clicking **C** (g2, 1) toggled **B** (left) and **C**.  
- **Step 5**: Clicking **F** (g2, 1) toggled **E** (left) and **F**.  
- **Step 7**: Clicking **F** (g2, 0) toggled **F** (no left neighbor).  

**Unresolved Cases**:  
- No evidence for g2 behavior when the cell is 0 and adjacent to other cells (e.g., corner cells).  

---

#### **Glyph g3**  
**Rule**:  
When a cell with glyph **g3** is clicked:  
- It **toggles the cell** itself, **regardless of its pre-click value** (0 or 1).  

**Supporting Evidence**:  
- **Step 2**: Clicking **E** (g3, 1) toggled **E**.  
- **Step 3**: Clicking **G** (g3, 1) toggled **G**.  
- **Step 4**: Clicking **D** (g3, 1) toggled **D**.  

**Unresolved Cases**:  
- No evidence for g3 behavior when the cell is 0 (e.g., toggling a 0 to 1).  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the corresponding rule**:  
   - **g1**: Toggle cell and neighbors (left/right if 1; cell only if 0).  
   - **g2**: Toggle cell and left neighbor (if 1; cell only if 0).  
   - **g3**: Toggle the cell itself (always).  
4. **Apply changes simultaneously** using the original board state.  

### Notes  
- **Boundary Rules**:  
  - If a cell is on the edge (e.g., leftmost, rightmost, top/bottom), its neighbors are clipped (e.g., no left neighbor for a column 1 cell).  
  - Neighbors are determined based on the original board state before the click.  
- **Unverified Rules**:  
  - Rules for g1/g2 when the cell is 0 and adjacent to other cells (e.g., corners) are not tested.  
  - The g3 rule assumes toggling always, but no evidence exists for 0-valued cells.  

This skill is derived from the observed trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H18">


```markdown
# State-Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:** Clicking a g1 cell toggles it and its right neighbor.  
**Conditions:**  
- If the clicked cell is **1**, it and its right neighbor become **0**.  
- If the clicked cell is **0**, it and its right neighbor become **1**.  
**Evidence:**  
- In trajectory H18, clicking H (g1, value 1) set H and I to 0.  
- No evidence for g1 when the cell is 0.  
**Boundary Handling:**  
- If the cell is in the last column (no right neighbor), only the clicked cell is toggled.  

## Glyph g2
**Rule:** Clicking a g2 cell toggles it and its left neighbor.  
**Conditions:**  
- If the clicked cell is **1**, it and its left neighbor become **0**.  
- If the clicked cell is **0**, it and its left neighbor become **1**.  
**Evidence:**  
- In trajectory H18, clicking C (g2, value 1) set C and B to 0.  
- No evidence for g2 when the cell is 0.  
**Boundary Handling:**  
- If the cell is in the first column (no left neighbor), only the clicked cell is toggled.  

## Glyph g3
**Rule:** Clicking a g3 cell toggles its value.  
**Conditions:**  
- If the clicked cell is **1**, it becomes **0**.  
- If the clicked cell is **0**, it becomes **1**.  
**Evidence:**  
- In trajectory H18, clicking D (g3, value 1) set D to 0.  
- Clicking G (g3, value 0) set G to 1.  
**Boundary Handling:**  
- No neighbors are affected; only the clicked cell is toggled.  

## Unresolved Cases
- **g1 and g2 rules** are based on a single observed example (H18). No evidence confirms their behavior when the clicked cell is 0.  
- **g3** rules are fully supported by two examples (D and G).  
- **Boundary cases** for g1 and g2 (e.g., rightmost/leftmost columns) are not tested in the given trajectory.  

## Application Procedure
1. **For g1:**  
   - Check the clicked cell's value.  
   - If it is 1, set it and its right neighbor to 0.  
   - If it is 0, set it and its right neighbor to 1.  
   - If the cell is in the last column, only the clicked cell is toggled.  

2. **For g2:**  
   - Check the clicked cell's value.  
   - If it is 1, set it and its left neighbor to 0.  
   - If it is 0, set it and its left neighbor to 1.  
   - If the cell is in the first column, only the clicked cell is toggled.  

3. **For g3:**  
   - Toggle the clicked cell's value (1 → 0, 0 → 1).  
   - No other cells are affected.  

**Note:** These rules are derived from the observed trajectory and may not account for untested scenarios.  
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph **g1** toggles the cell and its right neighbor.  
- **If the cell is 1**, it becomes **0**, and the right neighbor becomes **1**.  
- **If the cell is 0**, it becomes **1**, and the right neighbor becomes **0**.  
**Supporting Evidence**:  
- **Step 4**: Clicking **H** (g1, initial state 1) → H becomes 0, I becomes 1.  
- **Boundary Case**: Clicking **I** (g1) would toggle I (if it’s 0→1 or 1→0) and no right neighbor (since it’s the last column).  

**Application Procedure**:  
1. Check the state of the clicked cell (before the click).  
2. Toggle the cell and its right neighbor.  
3. If the cell is 1, set it to 0 and the right neighbor to 1.  
4. If the cell is 0, set it to 1 and the right neighbor to 0.  

---

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** toggles the cell and its right neighbor.  
- **If the cell is 0**, it becomes **1**, and the right neighbor becomes **1**.  
- **If the cell is 1**, it becomes **0**, and the right neighbor becomes **0**.  
**Supporting Evidence**:  
- **Step 2**: Clicking **A** (g2, initial state 0) → A becomes 1, B becomes 1.  
- **Boundary Case**: Clicking **I** (g2) would toggle I and no right neighbor (since it’s the last column).  

**Application Procedure**:  
1. Check the state of the clicked cell (before the click).  
2. Toggle the cell and its right neighbor.  
3. If the cell is 0, set it to 1 and the right neighbor to 1.  
4. If the cell is 1, set it to 0 and the right neighbor to 0.  

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** toggles the cell itself.  
- **If the cell is 1**, it becomes **0**.  
- **If the cell is 0**, it becomes **1**.  
**No effect on neighboring cells**.  
**Supporting Evidence**:  
- **Step 1**: Clicking **E** (g3, initial state 1) → E becomes 0.  
- **Step 3**: Clicking **D** (g3, initial state 1) → D becomes 0.  
- **Boundary Case**: Clicking **A** (g3) would toggle A (no right neighbor).  

**Application Procedure**:  
1. Check the state of the clicked cell (before the click).  
2. Toggle the cell itself (1→0 or 0→1).  
3. Leave neighboring cells unchanged.  

---

### **Unresolved Cases**  
- **g1/g2 on edge cells**: For example, clicking **I** (g1 or g2) would toggle the cell but not affect a right neighbor (since it’s the last column). The rules apply here as per the "no right neighbor" logic.  
- **g3 on edge cells**: Clicking **A** (g3) toggles A, with no neighbors.  
- **g1/g2 on 0 state**: The rule for g1/g2 assumes toggling both the cell and the right neighbor, but no examples of g1/g2 being clicked on 0 (other than A in Step 2) are present. This rule is inferred based on the observed pattern.  

### **Conclusion**  
The rules for g1, g2, and g3 are derived from the observed transitions in the trajectory. These rules apply universally, including boundary conditions, and are consistent with the provided evidence. No contradictions are found in the observed data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

#### **Glyph g1**  
**Rules**:  
- **If the clicked cell is 1**: Toggle the cell itself and the cell directly below and to the right.  
  - Example: Clicking **B (1)** toggles **B → 0**, **D → 0**, and **E → 1**.  
  - Example: Clicking **H (1)** toggles **H → 0** and **I → 1**.  
- **If the clicked cell is 0**: Toggle the cell itself.  
  - Example: Clicking **B (0)** toggles **B → 1**.  

**Applicability**:  
- Applies to cells in the middle of the board (e.g., B, D, G) and edge cells (e.g., H).  
- Behavior depends on the original state of the clicked cell (0 or 1).  

**Evidence**:  
- Step 1 (B → 0, D → 0, E → 1).  
- Step 2 (H → 0, I → 1).  
- Step 5 (B → 1).  

---

#### **Glyph g3**  
**Rules**:  
- **If the clicked cell is 1**: Toggle the cell itself.  
  - Example: Clicking **G (1)** toggles **G → 0**.  
- **If the clicked cell is 0**: Toggle the cell itself and the cell directly to the right.  
  - Example: Clicking **D (0)** toggles **D → 1** and **E → 1**.  

**Applicability**:  
- Applies to cells **D, E, G** (middle and edge cells).  
- Behavior depends on the original state of the clicked cell (0 or 1).  

**Evidence**:  
- Step 3 (G → 0).  
- Step 4 (D → 1, E → 1).  
- Step 6 (G → 1).  

---

#### **Glyph g2**  
**Rules**:  
- **No observed transitions** in the recorded attempts.  
- **Uncertain**: The rules for g2 cannot be determined from the given data.  

**Applicability**:  
- The rules for g2 are unresolved based on the provided trajectory.  

**Evidence**:  
- No clicks on g2 cells in the recorded attempts.  
- No transitions for g2 cells in the initial or final states.  

---

### **Application Procedure**  
1. **For g1**:  
   - Check the clicked cell’s original state (0 or 1).  
   - If **1**, toggle the cell, its cell below, and its cell to the right.  
   - If **0**, toggle only the cell itself.  

2. **For g3**:  
   - Check the clicked cell’s original state (0 or 1).  
   - If **1**, toggle only the cell itself.  
   - If **0**, toggle the cell and its cell to the right.  

3. **For g2**:  
   - **No rules can be inferred** from the provided data.  
   - Further observations or test cases are required to determine the behavior.  

---

### **Unresolved Cases**  
- **g2**: No transitions observed in the trajectory. Alternative rules (e.g., toggling adjacent cells) are possible but unconfirmed.  
- **Boundary cases**: For g1 and g3, the rules may differ when the clicked cell is at the edge of the board (e.g., H is edge, G is middle). Further testing is needed.
</trajectory_skill>