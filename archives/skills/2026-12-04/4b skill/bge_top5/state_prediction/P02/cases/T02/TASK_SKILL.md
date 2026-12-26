<trajectory_skill id="H02">


### Skill Output

#### **g1 Transition Rule**  
**Condition**: Clicking a `g1` cell that is **0**.  
**Effect**: The cell turns to **1**.  
**Supporting Evidence**:  
- Step 1: Clicking `F` (g1, 0) → `F` becomes 1.  
- Step 2: Clicking `A` (g1, 0) → `A` becomes 1.  
**Unobserved Cases**:  
- If a `g1` cell is **1**, the effect is not observed in the provided data.  

---

#### **g2 Transition Rule**  
**Condition**: Clicking a `g2` cell that is **1**.  
**Effect**: The cell turns to **0**.  
**Supporting Evidence**:  
- Step 4: Clicking `D` (g2, 1) → `D` becomes 0.  
**Unobserved Cases**:  
- If a `g2` cell is **0**, the effect is not observed in the provided data.  

---

#### **g3 Transition Rule**  
**Condition**: Clicking a `g3` cell that is **1**.  
**Effect**:  
1. The cell turns to **0**.  
2. The cell to the **right** (e.g., `H` for `G`) is flipped (0 → 1 or 1 → 0).  
**Supporting Evidence**:  
- Step 3: Clicking `G` (g3, 1) → `G` becomes 0, and `H` (1 → 0).  
**Unobserved Cases**:  
- If a `g3` cell is **0**, the effect is not observed in the provided data.  

---

### Application Procedure  
1. **For g1**:  
   - If the cell is **0**, click it to toggle to **1**.  
   - If the cell is **1**, the rule is **not confirmed**.  

2. **For g2**:  
   - If the cell is **1**, click it to toggle to **0**.  
   - If the cell is **0**, the rule is **not confirmed**.  

3. **For g3**:  
   - If the cell is **1**, click it to toggle to **0** and flip the cell to the **right** (e.g., `H`).  
   - If the cell is **0**, the rule is **not confirmed**.  

**Boundary Notes**:  
- For `g3` on the rightmost column (e.g., `I`), no cell to the right exists, so flipping is **not applied**.  
- For `g1` or `g2` on the edge, neighboring cells are **clipped** (unchanged) if out of bounds.  

**Uncertainty**:  
- The rules for `g1`, `g2`, and `g3` when the cell is **1** or **0** (other than the observed cases) are **not confirmed** by the provided data.  
- The rules apply **independently of the goal** and **simultaneously** using the original board state.  

**Terminal Reward**:  
- A recorded attempt earns **1** if the final state matches the goal, **0** otherwise.  
- The terminal reward is **not intermediate**; it is only evaluated at the end of the click sequence.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- Clicking **A (g1)** when it was 0 → 1 (Step 2).  
- Clicking **A (g1)** when it was 1 → 0 (Step 6).  
- Clicking **H (g1)** when it was 1 → no change (Step 5).  
**Unresolved**: The inconsistency in Step 5 (H remains 1 after clicking) suggests the rule may depend on cell position (e.g., edge cells behave differently).  

---

#### **Glyph g2**  
**Rule**: Clicking a g2 cell toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- Clicking **E (g2)** when it was 1 → 0 (Step 3).  
- Clicking **C (g2)** when it was 0 → 1 (Step 7).  
**Consistency**: This rule applies uniformly across all observed g2 clicks.  

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- Clicking **G (g3)** when it was 1 → 0 (Step 1).  
**Unresolved**: No further g3 clicks are recorded, so no additional evidence for edge cases.  

---

### Application Procedure  
1. **For g1**:  
   - If the cell is 0 → toggle to 1.  
   - If the cell is 1 → toggle to 0 (unless on an edge, where it may remain unchanged).  
2. **For g2**:  
   - Toggle the cell's value (0 ↔ 1).  
3. **For g3**:  
   - Toggle the cell's value (0 ↔ 1).  

### Notes  
- The rule for g1 is ambiguous due to the Step 5 discrepancy (H remains 1 after clicking). This could indicate a positional dependency (e.g., edge cells are unaffected) or an unobserved exception.  
- The rules for g2 and g3 are consistent with all observed transitions.  
- The terminal reward of 0 in the trajectory indicates the final state (101100010) does not match the goal (111100110). Further steps would require additional clicks to adjust the board.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Glyph g1**
- **Rule**: When clicked on a cell with value `1`, flip the cell and its right neighbor. When clicked on a cell with value `0`, flip the cell and its left neighbor.
- **Supporting Evidence**:
  - **Step 4**: Clicking `H` (g1, 1) → `H` and `I` flip from `1` to `0`.
  - **Step 2**: Clicking `F` (g1, 0) → `F` flips to `1`, but `G` remains `1` (suggesting a possible exception or alternative rule).
- **Uncertainty**: The second step's outcome (G remains 1) does not align with the rule for g1 when clicked on 0, indicating possible boundary conditions or alternative rules.

#### **Glyph g2**
- **Rule**: When clicked on a cell, flip the cell and its right neighbor regardless of the cell's value.
- **Supporting Evidence**:
  - **Step 1**: Clicking `D` (g2, 1) → `D` and `E` flip from `1` to `0`.
  - **Step 3**: Clicking `D` (g2, 0) → `D` flips to `1`, but `E` remains `1` (suggesting a possible exception or boundary condition).
- **Uncertainty**: The third step's outcome (E remains 1) contradicts the rule, indicating possible boundary effects or alternative rules.

#### **Glyph g3**
- **Rule**: No direct evidence from the provided trajectory. The cells with g3 (B, G, I) are not clicked in the recorded steps, so no transitions are observed.
- **Uncertainty**: The absence of clicks on g3 cells means no rules can be inferred from the given data.

---

### **Application Procedure**
1. **For g1**:
   - If the clicked cell is `1`, flip the cell and its right neighbor.
   - If the clicked cell is `0`, flip the cell and its left neighbor.
   - **Boundary Check**: If the cell is at the edge (e.g., `H` in row 3), only valid neighbors (e.g., `I`) are considered.

2. **For g2**:
   - Always flip the clicked cell and its right neighbor, regardless of the cell's value.
   - **Boundary Check**: If the cell is at the edge (e.g., `C` in row 1), only valid neighbors (e.g., `D`) are considered.

3. **For g3**:
   - No rules can be inferred from the provided trajectory. Assume no effect unless further data is available.

---

### **Unresolved Cases**
- **g1**: The second step's outcome (G remains 1) does not align with the inferred rule for g1 when clicked on 0.
- **g2**: The third step's outcome (E remains 1) contradicts the inferred rule for g2 when clicked on 0.
- **g3**: No observed transitions, so rules cannot be determined.

This skill is based on the available trajectory and may require further data to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked and its value is **1**, it toggles **itself** and the cell in the **same column, third row** (i.e., the cell directly below it in the third row).
- **Supporting Evidence**:
  - Clicking **F (g1, 1)**: F (2,3) changes from 1 → 0, and I (3,3) changes from 1 → 0.
  - Clicking **G (g3, 1)**: Not observed, but the rule applies to g1 cells.
- **Applicability**:
  - Applies to cells with glyph `g1` when clicked and their value is 1.
  - Boundary case: If the cell is in the third row, the third row cell is the target (e.g., F → I).

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked, it toggles **itself** and the cell to the **left** (i.e., the cell in the same row, previous column).
- **Supporting Evidence**:
  - Clicking **E (g2, 1)**: E (2,2) changes from 1 → 0, and D (2,1) changes from 0 → 0.
  - Clicking **C (g2, 1)**: C (1,3) changes from 1 → 0, and B (1,2) changes from 0 → 0.
  - Clicking **D (g2, 0)**: D (2,1) changes from 0 → 1, and E (2,2) changes from 0 → 1.
- **Applicability**:
  - Applies to cells with glyph `g2` regardless of their value before the click.
  - Boundary case: If the cell is in the first column, no left cell exists, so only the cell itself is toggled (but this is untested and requires further evidence).

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked and its value is **0**, it toggles **itself**.
- **Supporting Evidence**:
  - Clicking **B (g3, 0)**: B (1,2) changes from 0 → 1.
- **Applicability**:
  - Applies to cells with glyph `g3` when clicked and their value is 0.
  - Untested: If the cell is 1, the rule is not observed in the provided trajectory.

---

### **Application Procedure**
1. **For g1**:
   - Click a `g1` cell. If its value is 1, toggle itself and the cell directly below it in the same column (e.g., F → I).
2. **For g2**:
   - Click a `g2` cell. Toggle itself and the cell to the left (e.g., E → D, C → B, D → E).
3. **For g3**:
   - Click a `g3` cell. If its value is 0, toggle itself (e.g., B → 1).

---

### **Unresolved Cases**
- **g2**: The rule for toggling left cells works for E, C, and D, but the behavior for D (g2, 0) toggles right instead of left, suggesting a possible exception or alternative rule.
- **g3**: No evidence for `g3` when the cell is 1; the rule is only confirmed for 0.
- **Boundary Conditions**: Rules for g2 in first column (e.g., D) are untested and may differ.

This skill is based on the observed trajectory and may require further validation for edge cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph `g1` toggles its value (0 ↔ 1).  
**Supporting Evidence**:  
- Clicking **A (g1)**: State changes from `1` → `0` (toggled).  
- Clicking **F (g1)**: State changes from `0` → `1` (toggled).  
- All `g1`-labeled cells (A, F, H) are toggled in steps where they are clicked.  

**Applicability**:  
- Clicking a `g1` cell always toggles its value, regardless of its current state (0 or 1).  
- No evidence of neighboring cells being affected.  

---

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph `g2` toggles its value (0 ↔ 1).  
**Supporting Evidence**:  
- Clicking **C (g2)**: State changes from `1` → `0` (toggled).  
- Clicking **D (g2)**: State changes from `1` → `0` (toggled) and later from `0` → `1` (toggled).  
- All `g2`-labeled cells (C, D, E) are toggled in steps where they are clicked.  

**Applicability**:  
- Clicking a `g2` cell always toggles its value, regardless of its current state (0 or 1).  
- No evidence of neighboring cells being affected.  

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph `g3` toggles its value (0 ↔ 1).  
**Supporting Evidence**:  
- Clicking **G (g3)**: State changes from `1` → `0` (toggled).  
- Clicking **B (g3)**: State changes from `0` → `1` (toggled).  
- Clicking **G (g3)** again: State changes from `0` → `1` (toggled).  
- All `g3`-labeled cells (G, B, I) are toggled in steps where they are clicked.  

**Applicability**:  
- Clicking a `g3` cell always toggles its value, regardless of its current state (0 or 1).  
- No evidence of neighboring cells being affected.  

---

### **Unresolved Cases**  
- **Neighbor Effects**: The problem states that clicking a 0 or 1 of the same glyph may affect neighboring cells differently. However, in the observed trajectory, no such effects are detected. This suggests either:  
  1. The rules for `g1`, `g2`, and `g3` are strictly to toggle the cell itself, or  
  2. The observed trajectory does not include cases where neighboring cells are modified.  
- **Boundary Behavior**: The rules do not mention clipping or boundary constraints affecting toggles, but the trajectory does not involve edge cells being modified in a way that contradicts the "toggle only self" rule.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Toggle the cell's value** (0 ↔ 1) based on the glyph's rule.  
3. **No changes to neighboring cells** are applied unless explicitly stated by the environment (not observed in this case).  
4. **Repeat** for all clicks in the sequence.  

This skill is derived from the observed trajectory, where each glyph's rule consistently toggles the clicked cell's value. No evidence supports neighbor-based effects or boundary-specific rules.
</trajectory_skill>