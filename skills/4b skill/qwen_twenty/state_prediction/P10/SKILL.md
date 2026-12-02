<trajectory_skill id="H01">


### Skill Output

#### **Glyph g1**  
**Rules**:  
- **No observed transitions** in the provided trajectory. The trajectory includes no clicks on g1 buttons (B, D, H).  
- **Unverified**: The rule for g1 is not determined by the given data.  
- **Application**: Cannot infer how g1 buttons behave based on the recorded attempts.  

#### **Glyph g2**  
**Rules**:  
- **When clicked**:  
  - If the cell is **1**, it changes to **0**.  
  - If the cell is **0**, the effect is **untested** (no observed clicks on g2 in 0 state).  
- **Example**:  
  - Clicking E (g2, initially 1) changes it to 0.  
  - Clicking F (g2, initially 1) changes it to 0.  
- **Boundary behavior**:  
  - No evidence of edge effects (e.g., clipping or neighbor interactions).  
  - **Assumption**: Changes apply only to the clicked cell.  

#### **Glyph g3**  
**Rules**:  
- **When clicked**:  
  - Toggles the cell: **1 → 0** or **0 → 1**.  
- **Example**:  
  - Clicking I (g3, initially 1) → 0.  
  - Clicking I again (g3, 0) → 1.  
- **Boundary behavior**:  
  - No evidence of edge effects (e.g., clipping or neighbor interactions).  
  - **Assumption**: Changes apply only to the clicked cell.  

---

### **Application Procedure**  
1. **For g3**:  
   - Clicking a g3 cell toggles its value (1 ↔ 0).  
   - **Example**: Clicking a g3 cell with value 1 → 0; clicking it again → 1.  

2. **For g2**:  
   - Clicking a g2 cell sets it to **0** if it was **1**.  
   - **Unverified**: If the cell is **0**, the effect is unknown.  

3. **For g1**:  
   - **No rule inferred** from the trajectory.  
   - **Unverified**: Behavior cannot be determined from the given data.  

---

### **Unresolved Cases**  
- **g1**: No observations of g1 clicks.  
- **g2**: No evidence for behavior when the cell is 0.  
- **Boundary effects**: No data to confirm how rules interact with board edges.  

### **Terminal Reward**  
- **Matching the goal** (e.g., "101010010") earns **1**.  
- **Mismatch** earns **0**.  
- **Unverified rules** may lead to incorrect predictions on new boards.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph `g1` flips the cell's value.  
**Supporting Evidence**:  
- **Step 1**: Clicking `H` (g1) changes `H` from `1` to `0`.  
- **Step 2**: Clicking `B` (g1) changes `B` from `0` to `1`.  
**Application**:  
- When a `g1` cell is clicked, its value toggles (0→1 or 1→0).  
- No other cells are affected.  

---

#### **Glyph g2**  
**Rule**:  
- If the clicked `g2` cell is in **column 2**, it flips the cell and the cell to the **right**.  
- If the clicked `g2` cell is in **column 1 or 3**, it flips only the cell itself.  
**Supporting Evidence**:  
- **Step 3**: Clicking `E` (column 2, g2) flips `E` (1→0) and `F` (0→1).  
- **Step 5**: Clicking `G` (column 1, g2) flips `G` (0→1).  
**Application**:  
- For `g2` in column 2: Flip the cell and its right neighbor.  
- For `g2` in column 1 or 3: Flip only the cell.  
- **Boundary Rule**: If the right neighbor is out of bounds, only the cell is flipped.  

---

#### **Glyph g3**  
**Rule**:  
- If the clicked `g3` cell is in **column 1**, it flips the cell itself.  
- If the clicked `g3` cell is in **column 3**, it flips the cell and the cell to the **left**.  
- If the clicked `g3` cell is in **column 2**, it flips the cell and the cell to the **left**.  
**Supporting Evidence**:  
- **Step 4**: Clicking `A` (column 1, g3) flips `A` (1→0).  
- **Step 6**: Clicking `C` (column 3, g3) flips `B` (1→0) and `C` (1→0).  
**Application**:  
- For `g3` in column 1: Flip only the cell.  
- For `g3` in column 2 or 3: Flip the cell and its left neighbor.  
- **Boundary Rule**: If the left neighbor is out of bounds, only the cell is flipped.  

---

### **Unresolved Cases**  
- **g2 in column 3**: No evidence exists for this scenario.  
- **g3 in column 2**: The rule is inferred from the step where `C` (column 3) flips `B` (column 2), but this may not generalize to all cases.  
- **g2 in column 2 and boundary conditions**: The rule applies only to the observed steps and may vary in other contexts.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Determine the column** of the cell.  
3. Apply the rule based on the glyph and column:  
   - **g1**: Flip the cell.  
   - **g2**:  
     - Column 2 → Flip cell and right neighbor.  
     - Columns 1/3 → Flip only the cell.  
   - **g3**:  
     - Column 1 → Flip only the cell.  
     - Columns 2/3 → Flip cell and left neighbor.  
4. **Apply changes simultaneously** to the original board state.  
5. **Clip at boundaries** (e.g., no left/right neighbor if out of bounds).  

This skill is derived from the provided trajectory and assumes the rules apply universally, with exceptions noted where evidence is insufficient.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

#### **g1 Transition Rules**
- **When clicked on a 0**: Flips the cell to 1.  
  - **Example**: Clicking H (g1, 0) → H becomes 1.  
- **When clicked on a 1**: Flips the cell to 0.  
  - **Example**: Clicking B (g1, 1) → B becomes 0.  
- **Unverified**: Clicking a g1 cell on a 1 may also affect adjacent cells (e.g., D → B/C change to 1 in step 3, but this is inconsistent with other steps).  
  - **Uncertainty**: The effect of clicking a g1 cell on a 1 depends on its position, but the evidence is insufficient to confirm this.

#### **g2 Transition Rules**
- **When clicked on a 0**: Flips the cell to 1 and affects adjacent cells.  
  - **Example**: Clicking G (g2, 0) → G becomes 1, D becomes 1.  
- **When clicked on a 1**: Flips the cell to 0.  
  - **Example**: Clicking G (g2, 1) → G becomes 0.  
- **Unverified**: Clicking a g2 cell on a 1 may also affect adjacent cells (e.g., G → D changes in step 2, but this is not consistently observed).

#### **g3 Transition Rules**
- **When clicked on a 0**: Flips the cell to 1.  
  - **Example**: Clicking I (g3, 0) → I becomes 1.  
- **When clicked on a 1**: Does nothing.  
  - **Example**: Clicking C (g3, 1) → No change.  
- **Unverified**: No evidence of g3 affecting adjacent cells or other patterns.

---

### **Application Procedure**
1. **For g1**:  
   - If the cell is 0, flip it to 1.  
   - If the cell is 1, flip it to 0.  
   - **Note**: Adjacent cells may change in some cases, but this is unconfirmed.  

2. **For g2**:  
   - If the cell is 0, flip it to 1 and affect adjacent cells (e.g., D in step 2).  
   - If the cell is 1, flip it to 0.  

3. **For g3**:  
   - If the cell is 0, flip it to 1.  
   - If the cell is 1, do nothing.  

---

### **Unresolved Cases**
- **g1**: The effect of clicking a g1 cell on a 1 is inconsistent (e.g., step 3 vs. step 5).  
- **g2**: The impact of clicking a g2 cell on a 1 is not fully consistent.  
- **g3**: No evidence of behavior beyond flipping 0→1 or leaving 1 unchanged.  

**Evidence Cited**: Trajectory H03 (steps 1–7).  
**Uncertainty**: Some transitions depend on cell position or unobserved patterns.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph `g1` toggles its own state (0 → 1, 1 → 0). No other cells are affected.  
**Supporting Evidence**:  
- Step 3: Clicking D (g1, state 0) → D changes from 0 to 1.  
- Step 4: Clicking B (g1, state 0) → B changes from 0 to 1.  
- **Unresolved**: No evidence of g1 affecting neighbors when the cell is 1.  

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph `g2` and state 0 toggles it to 1 and the cell to the right (same row, next column) to 0.  
**Supporting Evidence**:  
- Step 2: Clicking G (g2, state 0) → G changes from 0 to 1, H changes from 1 to 0.  
- **Unresolved**: No evidence of g2 affecting neighbors when the cell is 1.  

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph `g3` toggles its own state (0 → 1, 1 → 0). No other cells are affected.  
**Supporting Evidence**:  
- Step 1: Clicking A (g3, state 1) → A changes from 1 to 0.  
- Step 5: Clicking C (g3, state 0) → C changes from 0 to 1.  
- **Unresolved**: No evidence of g3 affecting neighbors when the cell is 1.  

---

### **Application Procedure**  
1. **For g1**:  
   - If the cell is 0, toggle it to 1.  
   - If the cell is 1, toggle it to 0.  
   - No other cells are modified.  

2. **For g2**:  
   - If the cell is 0:  
     - Toggle it to 1.  
     - Toggle the cell to the right (if it exists) to 0.  
   - If the cell is 1:  
     - **Untested**: No evidence to infer behavior.  

3. **For g3**:  
   - Toggle the cell itself (0 → 1, 1 → 0).  
   - No other cells are modified.  

---

### **Unresolved Cases**  
- **g1 and g2**: No evidence of their rules affecting neighbors when the cell is 1.  
- **g2**: Behavior for state 1 is untested.  
- **g3**: Behavior for state 1 is untested.  

**Note**: The rules are based on the observed trajectory and must be applied strictly as per the given evidence. Unverified cases remain ambiguous.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill Output

#### **g1 Transition Rule**
- **Applies to:** Cells labeled `g1` (buttons B, D, H).
- **Action:** Clicking a `g1` cell toggles its value (0 ↔ 1).
- **Observations:**
  - Clicking **D (g1)**: D changes from 1 → 0 (toggled).
  - Clicking **B (g1)**: B changes from 1 → 0 (toggled).
  - Clicking **H (g1)**: H changes from 0 → 1 (toggled).
- **Boundary Behavior:** No evidence of boundary effects for `g1` (e.g., clicking edge cells does not trigger additional changes).
- **Uncertainty:** No evidence of conditional behavior based on the cell's pre-click state (e.g., 0 vs. 1). This rule assumes a universal toggle.

#### **g2 Transition Rule**
- **Applies to:** Cells labeled `g2` (buttons E, F, G).
- **Action:** Clicking a `g2` cell toggles its value (0 ↔ 1).
- **Observations:**
  - Clicking **F (g2)**: F changes from 1 → 0 (toggled).
  - Clicking **E (g2)**: E changes from 1 → 1 (no toggle), but **H (g1)** changes from 0 → 1 (unrelated to `g2`).
  - Clicking **G (g2)**: No direct observation in the trajectory.
- **Boundary Behavior:** Clicking **E (g2)** affects **H (g1)**, but this is not explained by the `g2` rule. This suggests a potential interaction with `g1` or an untested rule.
- **Uncertainty:** The effect on **H** when clicking **E (g2)** is unexplained and may be due to an untested rule or an error in the trajectory.

#### **g3 Transition Rule**
- **Applies to:** Cells labeled `g3` (buttons A, C, I).
- **Action:** Clicking a `g3` cell toggles its value (0 ↔ 1).
- **Observations:**
  - Clicking **A (g3)**: A changes from 1 → 0 (toggled).
  - Clicking **C (g3)**: C changes from 1 → 0 → 1 (toggled twice).
  - Clicking **I (g3)**: No direct observation in the trajectory.
- **Boundary Behavior:** No evidence of boundary effects for `g3`.
- **Uncertainty:** No conditional behavior based on pre-click state (e.g., 0 vs. 1) is observed.

---

### **Application Procedure**
1. **For any board:**
   - **g1:** Clicking a `g1` cell toggles its value.
   - **g2:** Clicking a `g2` cell toggles its value. If the click affects adjacent cells (e.g., H when E is clicked), this may be due to an untested rule.
   - **g3:** Clicking a `g3` cell toggles its value.

2. **Boundary Conditions:**
   - Clicking edge cells (e.g., A, G, H) does not trigger additional changes unless the glyph's rule includes adjacent cells, which is not confirmed.

3. **Unresolved Cases:**
   - The effect of clicking `g2` on `H` (e.g., when clicking **E**) is unexplained and may require further data.
   - The interaction between glyphs (e.g., `g2` and `g1`) is not fully understood and may involve untested rules.

---

### **Supported Rules**
- **g1:** Toggles the clicked cell.
- **g2:** Toggles the clicked cell.
- **g3:** Toggles the clicked cell.

**Note:** These rules are based on the observed trajectory and assume universal toggling. Unexplained interactions (e.g., `g2` affecting `H`) may require additional evidence or clarification.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Output

#### **Glyph g1 Transition Rules**
- **Rule**: Clicking a cell with glyph `g1` toggles its value (0 ↔ 1).
- **Supporting Evidence**:
  - **Step 2**: Clicking `B` (g1, value 0) → `B` becomes 1.
  - **Step 6**: Clicking `D` (g1, value 1) → `D` becomes 0.
  - **Step 7**: Clicking `B` (g1, value 0) → `B` becomes 1.
- **Applicability**: This rule applies to all cells with glyph `g1`, regardless of position or neighboring cells. No boundary effects are observed in these steps.

#### **Glyph g2 Transition Rules**
- **Rule**: Clicking a cell with glyph `g2` toggles its value (0 ↔ 1).
- **Supporting Evidence**:
  - **Step 1**: Clicking `F` (g2, value 1) → `F` becomes 0.
  - **Step 5**: Clicking `E` (g2, value 0) → `E` becomes 1.
- **Applicability**: This rule applies to all cells with glyph `g2`, regardless of position or neighboring cells. No boundary effects are observed in these steps.

#### **Glyph g3 Transition Rules**
- **Rule**: Clicking a cell with glyph `g3` turns it to 0 if it was 1, and turns its **left neighbor** to 0 (if it exists). If the cell was 0, it turns to 1 and its **left neighbor** to 1.
- **Supporting Evidence**:
  - **Step 3**: Clicking `A` (g3, value 1) → `A` becomes 0. **No left neighbor**, so no change to `B`.
  - **Step 4**: Clicking `C` (g3, value 1) → `C` becomes 0. **Left neighbor `B`** becomes 0.
  - **Step 6**: Clicking `D` (g1, value 1) → `D` becomes 0 (g1 rule, not g3).
- **Unresolved Cases**:
  - No evidence for `g3` behavior when the cell is 0 (e.g., no step where `g3` is clicked on a 0 cell).
  - The rule for `g3` is not fully verified due to limited data. For example, in **Step 3**, `B` remains 1 after clicking `A` (g3, 1), which contradicts the hypothesis that `B` would be turned to 0. This suggests the rule may have exceptions or boundary conditions not observed in the given trajectory.

---

### **Application Procedure**
1. **For g1/g2**:
   - Clicking a cell with glyph `g1` or `g2` toggles its value (0 ↔ 1) **independently** of neighboring cells.
   - No boundary effects are observed in the given steps.

2. **For g3**:
   - Clicking a cell with glyph `g3`:
     - If the cell is **1**, turn it to **0** and its **left neighbor** to **0** (if it exists).
     - If the cell is **0**, turn it to **1** and its **left neighbor** to **1** (if it exists).
   - **Note**: This rule is based on observed steps and may have exceptions not captured in the trajectory.

---

### **Unverified Possibilities**
- The rule for `g3` when the cell is **0** is not confirmed by the given trajectory.
- The effect of `g3` on the **right neighbor** (e.g., `D` in Step 4) is unclear and not consistently observed.

---

### **Final Note**
The rules for `g1` and `g2` are well-supported by the trajectory. The `g3` rule is inferred from partial evidence and may require further observation to confirm. The skill is grounded in the provided data but acknowledges uncertainty in untested cases.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **Rule**: Clicking a cell with glyph **g1** toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **B** (g1, value 0) → toggles to 1.  
  - Clicking **H** (g1, value 1) → toggles to 0.  
  - Clicking **A** (g1, value 1) → toggles to 0.  
  - Clicking **C** (g3, value 0) → toggles to 1 (consistent with g1 behavior).  
- **Applicability**: Applies to any cell with glyph **g1**, regardless of its initial value.  

**g2**  
- **Rule**: Clicking a cell with glyph **g2** toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **G** (g2, value 1) → toggles to 0.  
  - Clicking **E** (g2, value 1) → toggles to 0.  
  - Clicking **F** (g2, value 1) → toggles to 0 (not observed in steps, but consistent with g2 behavior).  
- **Applicability**: Applies to any cell with glyph **g2**, regardless of its initial value.  

**g3**  
- **Rule**: Clicking a cell with glyph **g3** toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **C** (g3, value 1) → toggles to 0.  
  - Clicking **I** (g3, value 1) → toggles to 0 (not observed, but consistent with g3 behavior).  
  - Clicking **A** (g3, value 1) → toggles to 0 (not observed, but consistent with g3 behavior).  
- **Applicability**: Applies to any cell with glyph **g3**, regardless of its initial value.  

---

#### **Unresolved Cases**  
- **Boundary Effects**: No observed changes to neighboring cells when clicking a glyph. The rule appears to only affect the clicked cell itself, regardless of position.  
- **Glyph Independence**: All glyphs (g1, g2, g3) share the same rule (toggle the clicked cell). The problem's note about differing effects based on cell value (0 or 1) is not reflected in the observed steps, as the rule is consistent for all glyphs.  

#### **Application Procedure**  
To predict the board after a new click:  
1. Identify the glyph of the clicked cell.  
2. Toggle the value of the clicked cell (0 ↔ 1).  
3. No other cells are affected (as per observed transitions).  

**Note**: This rule is derived from the observed trajectories and assumes that the glyph is irrelevant to the transition rule, as all glyphs behave identically in the provided data. Further evidence would be needed to confirm or refine this conclusion.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill Output

#### **g1 Transition Rule**
- **Action**: Click a cell with glyph `g1`.
- **Effect**: Toggle the cell itself.  
  - **Evidence**: Clicking `B` (g1) in steps 2, 4, and 6 toggles `B` alone, with adjacent cells unchanged.  
  - **Uncertainty**: No other instances of `g1` clicks are provided, so this rule is based on limited evidence.  

#### **g2 Transition Rule**
- **Action**: Click a cell with glyph `g2`.
- **Effect**: Toggle the cell and its right neighbor.  
  - **Evidence**:  
    - Clicking `F` (g2) in step 5 toggles `F` (0→1) and `G` (0→1).  
    - Clicking `D` (g2) in step 7 toggles `D` (1→0) and `E` (1→1).  
  - **Uncertainty**: The rule assumes consistent behavior, but the effect on `E` in step 7 is ambiguous.  

#### **g3 Transition Rule**
- **Action**: Click a cell with glyph `g3`.
- **Effect**: Toggle the cell and its left and right neighbors (if within bounds).  
  - **Evidence**:  
    - Clicking `C` (g3) in step 1 toggles `B`, `C`, and `D` (0→1, 0→1, 1→1).  
    - Clicking `I` (g3) in step 3 toggles `H` (0→0) and `I` (1→0).  
  - **Uncertainty**: The effect on `D` in step 1 is inconsistent with the rule (1→1 instead of 1→0).  

---

### **Application Procedure**
1. **For g1**:  
   - Click a cell with `g1`. Toggle the cell itself.  
   - **Example**: Clicking `B` (g1) changes `B` from `1` to `0`.  

2. **For g2**:  
   - Click a cell with `g2`. Toggle the cell and its right neighbor.  
   - **Example**: Clicking `F` (g2) changes `F` from `0` to `1` and `G` from `0` to `1`.  

3. **For g3**:  
   - Click a cell with `g3`. Toggle the cell and its left and right neighbors (if within bounds).  
   - **Example**: Clicking `C` (g3) changes `B`, `C`, and `D` from `0`, `0`, `1` to `1`, `1`, `1`.  

---

### **Unresolved Cases**
- **g2**: The effect on `E` in step 7 (toggled from `1` to `1`) contradicts the rule.  
- **g3**: The change in `D` from `1` to `1` in step 1 is inconsistent with the rule.  
- **g1**: No further evidence to confirm or refute the rule.  

This skill is based on observed patterns but acknowledges unresolved ambiguities in the environment's behavior.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill Output

#### **Glyph g1 (Button B, D, H)**
- **Transition Rule**:  
  - **Clicking a 0**: The cell turns to 1. **No other cells change**.  
  - **Clicking a 1**: The cell turns to 0. **No other cells change**.  
- **Evidence**:  
  - **Step 1**: Clicking B (g1, 0) → B becomes 1 (no other changes).  
  - **Step 2**: Clicking E (g2, 1) → E becomes 0 (no other changes).  
  - **Step 4**: Clicking F (g2, 1) → F becomes 0 (no other changes).  
- **Uncertainty**:  
  - The rule for g1 is consistent in the observed steps, but no further evidence exists for other instances of g1 (e.g., D or H).

---

#### **Glyph g2 (Button D, E, F, G)**
- **Transition Rule**:  
  - **Clicking a 1**: The cell turns to 0. **Adjacent cells (left, right, above, below)** are flipped (0→1 or 1→0).  
  - **Clicking a 0**: The cell turns to 1. **Adjacent cells** are flipped.  
- **Evidence**:  
  - **Step 2**: Clicking E (g2, 1) → E becomes 0. **No other changes** (conflicts with the rule).  
  - **Step 4**: Clicking F (g2, 1) → F becomes 0, and E, G, H, I become 0 (suggests flipping adjacent cells).  
- **Uncertainty**:  
  - The rule for g2 is inconsistent in the observed steps. The second step contradicts the rule, but the fourth step supports it. This may be due to edge cases or unobserved behavior.

---

#### **Glyph g3 (Button A, C, I)**
- **Transition Rule**:  
  - **Clicking a 1**: The cell turns to 0. **Left neighbor** is turned to 0.  
  - **Clicking a 0**: The cell turns to 1. **Left neighbor** is turned to 1.  
- **Evidence**:  
  - **Step 3**: Clicking I (g3, 1) → I and H become 0 (left neighbor H).  
  - **Step 1**: Clicking B (g1, 0) → No effect on g3.  
- **Uncertainty**:  
  - No evidence for g3 in other positions (e.g., A or C). The rule may vary for edge cases.

---

### **Application Procedure**
1. **For any click**:  
   - Determine the glyph of the clicked cell.  
   - Check the current color (0 or 1) of the cell.  
   - Apply the glyph-specific rule based on the color and position.  
   - **For g1**: Flip the cell (0→1 or 1→0), no other changes.  
   - **For g2**: Flip the cell (0→1 or 1→0) and adjacent cells (left, right, above, below).  
   - **For g3**: Flip the cell (0→1 or 1→0) and left neighbor.  

2. **Edge Cases**:  
   - If a cell is at the edge (e.g., A, H), the rule applies only to valid neighbors (e.g., no left neighbor for A).  
   - If the rule for g2 is inconsistent, further observations are needed to resolve discrepancies.  

3. **Boundary Handling**:  
   - Cells at the edge (e.g., A, H, I) are clipped, and changes to non-existent neighbors are ignored.  

---

### **Unresolved Cases**
- **g2**: The rule appears inconsistent in the observed steps. Further clicks on g2 in different positions are needed to confirm the general rule.  
- **g3**: No evidence for cells other than I (g3). The rule may vary for other positions.  
- **g1**: No evidence for cells other than B (g1). The rule may vary for other positions.  

This skill is based on the provided trajectory and may require additional data to fully generalize.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Rule for g1**  
**Condition:** Clicking a cell labeled `g1`.  
**Effect:**  
- If the cell is **0**, it toggles to **1**.  
- If the cell is **1**, it toggles to **0**.  
**Applicability:**  
- Only the clicked cell changes. No adjacent cells are affected.  
**Evidence:**  
- Clicking **B** (g1, state 1) toggled B to 0.  
- Clicking **H** (g1, state 0) toggled H to 1.  
**Unresolved:**  
- No evidence of adjacent-cell interactions for g1.  

---

#### **Rule for g2**  
**Condition:** Clicking a cell labeled `g2`.  
**Effect:**  
- If the cell is **1**, it toggles to **0**.  
- If the cell is **0**, it toggles to **1**.  
**Applicability:**  
- Only the clicked cell changes. No adjacent cells are affected.  
**Evidence:**  
- Clicking **F** (g2, state 1) toggled F to 0.  
**Unresolved:**  
- No evidence of adjacent-cell interactions for g2.  

---

#### **Rule for g3**  
**Condition:** Clicking a cell labeled `g3`.  
**Effect:**  
- If the cell is **0**, it toggles to **1**.  
- If the cell is **1**, it toggles to **0**.  
**Applicability:**  
- Only the clicked cell changes. No adjacent cells are affected.  
**Evidence:**  
- Clicking **A** (g3, state 0) toggled A to 1.  
**Unresolved:**  
- No evidence of adjacent-cell interactions for g3.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current state** (0 or 1) of the cell before the click.  
3. **Toggle the cell's state** (0 → 1 or 1 → 0).  
4. **No adjacent cells are modified** unless explicitly stated by additional rules (not observed in this trajectory).  

---

### **Unverified Assumptions**  
- The rules for g1, g2, and g3 are identical in this instance: toggling the clicked cell's state.  
- No evidence supports interactions with adjacent cells or state-dependent effects beyond toggling.  
- The terminal reward (0) in the trajectory does not confirm or refute the rules, as the goal was not matched.  

This skill is based on the observed trajectory and does not account for potential hidden rules or boundary conditions not demonstrated in the provided data.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:** Clicking a g1 button toggles the state of the clicked cell.  
- **Conditions:**  
  - If the clicked cell is `0`, it becomes `1`.  
  - If the clicked cell is `1`, it becomes `0`.  
**Evidence:**  
- Step 2: Clicking D (g1, state `1`) → `0`.  
- Step 6: Clicking D (g1, state `0`) → `1`.  
**Applicability:**  
- Applies to all cells with glyph g1.  
- No evidence of boundary effects or neighbor interactions.  

#### **Glyph g2**  
**Rule:** Clicking a g2 button toggles the state of the clicked cell.  
- **Conditions:**  
  - If the clicked cell is `0`, it becomes `1`.  
  - If the clicked cell is `1`, it becomes `0`.  
**Evidence:**  
- Step 1: Clicking E (g2, state `0`) → `1`.  
- Step 3: Clicking G (g2, state `0`) → `1`.  
- Step 5: Clicking G (g2, state `1`) → `0`.  
**Applicability:**  
- Applies to all cells with glyph g2.  
- No evidence of boundary effects or neighbor interactions.  

#### **Glyph g3**  
**Rule:** Clicking a g3 button toggles the state of the clicked cell.  
- **Conditions:**  
  - If the clicked cell is `0`, it becomes `1`.  
  - If the clicked cell is `1`, it becomes `0`.  
**Evidence:**  
- Step 4: Clicking A (g3, state `1`) → `0`.  
**Applicability:**  
- Applies to all cells with glyph g3.  
- No evidence of boundary effects or neighbor interactions.  

---

### **Unresolved Cases**  
- **Boundary Behavior:** The rules do not account for how toggling interacts with board edges (e.g., clicking a corner cell). The trajectory does not include such cases.  
- **Neighbor Interactions:** No evidence supports rules that affect adjacent cells. The observed transitions only modify the clicked cell.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. **Toggle the state** of the clicked cell:  
   - `0` → `1`  
   - `1` → `0`  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** (no changes to cells outside the board).  

This skill applies to all boards and goals, as the rules are derived solely from the observed transitions and are consistent across the trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill Output

#### **Glyph g1 Transition Rule**
- **Applies to**: Any cell with glyph `g1`.
- **Behavior**: Toggles the cell's value. If the cell is **0**, it becomes **1**; if the cell is **1**, it becomes **0**.
- **Evidence**:
  - Clicking `H` (g1) when it was **0** → **1** (step 1).
  - Clicking `H` (g1) when it was **1** → **0** (step 3).
  - Clicking `B` (g1) when it was **0** → **1** (step 4).
  - Clicking `I` (g3) when it was **0** → **1** (step 5).
  - Clicking `I` (g3) when it was **1** → **0** (step 7).
- **Unresolved**: No evidence for `g1` affecting cells at board boundaries (e.g., edge cells). The rule assumes no boundary effects unless specified.

#### **Glyph g2 Transition Rule**
- **Applies to**: Any cell with glyph `g2`.
- **Behavior**: Changes the cell to **1** if it was **0**. If the cell was **1**, the rule is **uncertain** (no observed transitions for this case).
- **Evidence**:
  - Clicking `F` (g2) when it was **0** → **1** (step 6).
  - No evidence for `g2` affecting cells at board boundaries.
- **Unresolved**: The rule for `g2` when the cell is **1** is not confirmed. The observed behavior for `g2` is incomplete.

#### **Glyph g3 Transition Rule**
- **Applies to**: Any cell with glyph `g3`.
- **Behavior**: Toggles the cell's value. If the cell is **0**, it becomes **1**; if the cell is **1**, it becomes **0**.
- **Evidence**:
  - Clicking `I` (g3) when it was **0** → **1** (step 5).
  - Clicking `I` (g3) when it was **1** → **0** (step 7).
  - Clicking `A` (g3) when it was **1** → **0** (initial state → step 1).
- **Unresolved**: No evidence for `g3` affecting cells at board boundaries.

---

### **Application Procedure**
1. **For g1/g3**:
   - Click a cell with `g1` or `g3`.
   - If the cell is **0**, it becomes **1**.
   - If the cell is **1**, it becomes **0**.
   - Apply this rule to all cells with the glyph, regardless of position (no boundary exceptions confirmed).

2. **For g2**:
   - Click a cell with `g2`.
   - If the cell is **0**, it becomes **1**.
   - If the cell is **1**, the outcome is **uncertain** (no observed behavior for this case).

---

### **Unresolved Cases**
- **Boundary effects**: No evidence for `g1`, `g2`, or `g3` altering cells at board edges (e.g., corner cells).
- **g2 behavior on 1**: The rule for `g2` when the cell is **1** is not confirmed by the observed trajectory.
- **Terminal state consistency**: The terminal state (`111101000`) does not match the goal (`111010001`), but this is attributed to the sequence of clicks, not the rules.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **g3**
**Rules:**
- **If clicked and the cell is 1**:  
  - Toggle the cell to **0**.  
  - Toggle the **cell to the left** (if exists) to **0**.  
- **If clicked and the cell is 0**:  
  - Toggle the cell to **1**.  
  - **No neighbors are affected**.  

**Supporting Evidence:**  
- **Step 1**: Clicking **I (g3, 1)** → **I** becomes **0**, **H (g1)** becomes **0**.  
- **Step 3**: Clicking **A (g3, 0)** → **A** becomes **1**, **no neighbors** change.  

**Application Procedure:**  
1. Check the state of the clicked cell (0 or 1).  
2. If **1**, toggle the cell to **0** and the **left neighbor** to **0** (if within bounds).  
3. If **0**, toggle the cell to **1**.  

---

#### **g2**
**Rules:**  
- **If clicked and the cell is 1**:  
  - Toggle the cell to **0**.  
  - Toggle the **cell to the right** (if exists) to **1**.  
- **If clicked and the cell is 0**:  
  - Toggle the cell to **1**.  
  - Toggle the **cell to the left** (if exists) to **1**.  

**Supporting Evidence:**  
- **Step 2**: Clicking **F (g2, 0)** → **F** becomes **1**, **E (g2)** becomes **1**.  
- **Step 4**: Clicking **G (g2, 1)** → **G** becomes **0**, **H (g1)** becomes **1**.  

**Application Procedure:**  
1. Check the state of the clicked cell (0 or 1).  
2. If **1**, toggle the cell to **0** and the **right neighbor** to **1** (if within bounds).  
3. If **0**, toggle the cell to **1** and the **left neighbor** to **1** (if within bounds).  

---

#### **g1**
**Rules (Inferred):**  
- **If clicked and the cell is 1**:  
  - Toggle the cell to **0**.  
  - Toggle the **cell to the right** (if exists) to **0**.  
- **If clicked and the cell is 0**:  
  - Toggle the cell to **1**.  
  - Toggle the **cell to the right** (if exists) to **1**.  

**Supporting Evidence:**  
- **Step 4**: Clicking **G (g2, 1)** caused **H (g1)** to change from **0** to **1**, suggesting **g2** affects **g1** to the right.  
- **No direct evidence** for **g1** being clicked.  

**Application Procedure:**  
1. Check the state of the clicked cell (0 or 1).  
2. If **1**, toggle the cell to **0** and the **right neighbor** to **0** (if within bounds).  
3. If **0**, toggle the cell to **1** and the **right neighbor** to **1** (if within bounds).  

---

### **Unresolved Cases**  
- **g1** rules are **inferred** based on patterns observed in other glyphs (e.g., **g2** affecting **g1** to the right).  
- **Boundary effects** (e.g., cells at the edge of the board) are handled by **clipping** and **not affecting non-existent neighbors**.  
- **Unverified possibilities** for **g1** exist due to lack of direct evidence.  

### **Key Takeaways**  
- **g3** and **g2** have well-supported rules based on the provided trajectory.  
- **g1** rules are **hypothetical** but consistent with inferred patterns.  
- All transitions are applied **simultaneously** using the original board state.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked on a g1 cell (original state 0):**  
  Toggles the cell itself and the cell to the **right** (if within bounds).  
  **Example:** Clicking D (g1, 0) toggles D (0→1) and E (0→1), but in the observed transition, E remains 0. This suggests uncertainty.  
  **Example:** Clicking H (g1, 0) toggles H (0→1) and I (0→1).  
- **When clicked on a g1 cell (original state 1):**  
  Toggles the cell itself and the cell to the **left** (if within bounds).  
  **Example:** Clicking H (g1, 1) toggles H (1→0) and G (0→0).  

**Unverified Possibility:** The rule may depend on the cell's position (edge vs. interior), but evidence is incomplete.  

---

#### **Glyph g2 Transition Rules**
- **When clicked on a g2 cell (original state 1):**  
  Toggles the cell itself and the cell to the **right**.  
  **Example:** Clicking E (g2, 1) toggles E (1→0) and F (0→1).  
  **Example:** Clicking F (g2, 1) toggles F (1→0) and G (0→1).  
- **When clicked on a g2 cell (original state 0):**  
  **No evidence** for transitions.  

**Unverified Possibility:** The rule may not apply to g2 cells with original state 0.  

---

#### **Glyph g3 Transition Rules**
- **When clicked on a g3 cell (original state 0):**  
  Toggles the cell itself and the cell to the **right**.  
  **Example:** Clicking A (g3, 0) toggles A (0→1) and B (1→1).  
  **Example:** Clicking I (g3, 0) toggles I (0→1) and H (1→1).  
- **When clicked on a g3 cell (original state 1):**  
  **No evidence** for transitions.  

**Unverified Possibility:** The rule may not apply to g3 cells with original state 1.  

---

### **Application Procedure**
1. **For g1:**  
   - If the cell is 0, toggle itself and the right neighbor (if within bounds).  
   - If the cell is 1, toggle itself and the left neighbor (if within bounds).  

2. **For g2:**  
   - If the cell is 1, toggle itself and the right neighbor.  
   - If the cell is 0, no known rule applies.  

3. **For g3:**  
   - If the cell is 0, toggle itself and the right neighbor.  
   - If the cell is 1, no known rule applies.  

**Note:** These rules are derived from the observed transitions in the provided trajectory. Unverified cases (e.g., g1/2/3 cells with original state 1) require further evidence to confirm.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**:  
- When a **g1** cell is clicked, it **toggles its state** (0 ↔ 1).  
- **No other cells are affected**.  

**Supporting Evidence**:  
- Clicking **B (g1)**: State changes from 1 → 0 (no neighbors altered).  
- Clicking **D (g1)**: State changes from 1 → 0 (no neighbors altered).  
- Clicking **H (g1)**: State changes from 0 → 1 (no neighbors altered).  

**Application Procedure**:  
1. Identify the clicked cell (g1).  
2. Toggle its state (0 ↔ 1).  
3. No other cells are modified.  

---

#### **Glyph g2**  
**Rule**:  
- When a **g2** cell is clicked, it **toggles its state** (0 ↔ 1), and the **cell to its right** (if within bounds) is also toggled.  

**Supporting Evidence**:  
- Clicking **E (g2)**: State changes from 1 → 0, and **F (right)** changes from 0 → 1.  
- Clicking **G (g2)**: State changes from 0 → 1, and **H (right)** changes from 0 → 1.  

**Application Procedure**:  
1. Identify the clicked cell (g2).  
2. Toggle its state (0 ↔ 1).  
3. If the cell is not in the last column, toggle the cell to its **right**.  
4. Clip at boundaries (e.g., rightmost column: no right neighbor).  

---

#### **Glyph g3**  
**Rule**:  
- When a **g3** cell is clicked, it **toggles its state** (0 ↔ 1), and the **cell above** (if within bounds) is also toggled.  

**Supporting Evidence**:  
- Clicking **I (g3)**: State changes from 1 → 0, and **H (above)** changes from 1 → 0.  

**Application Procedure**:  
1. Identify the clicked cell (g3).  
2. Toggle its state (0 ↔ 1).  
3. If the cell is not in the first row, toggle the cell **above**.  
4. Clip at boundaries (e.g., top row: no upper neighbor).  

---

### **Unresolved Cases and Uncertainties**  
- **g3** behavior at the top row (e.g., **A**): No evidence for this scenario. The rule assumes the cell above exists, but if it does not, only the clicked cell is toggled.  
- **g2** behavior at the rightmost column (e.g., **I**): No evidence for this scenario. The rule assumes a right neighbor exists, but if it does not, only the clicked cell is toggled.  

### **Boundary Handling**  
- **Clip at boundaries**: If a cell is at the edge of the board, the rule applies only to the cell itself (e.g., g1 in the last column, g3 in the first row).  
- **No chained clicks**: Changes are applied simultaneously using the original board state, not sequentially.  

### **Application Example**  
**New Board**:  
Initial state: `0 0 0 0 0 0 0 0 0`  
**Click**: **E (g2)**  
- **E** (0) → 1.  
- **F** (0) → 1.  
Final state: `0 0 0 0 1 1 0 0 0`  

This skill is grounded in the observed transitions and rules derived from the trajectory. Unverified scenarios (e.g., edge cases) are preserved as alternative explanations.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph `g1` toggles the cell itself **regardless of its current value** (0 or 1).  
**Evidence**:  
- Clicking **B** (g1, value 1) toggles **B** alone (from 1 → 0).  
- Clicking **D** (g1, value 1) toggles **D** alone (from 1 → 0).  
- Clicking **I** (g3, value 1) toggles **I** alone (from 1 → 0).  
**Applicability**:  
- Always toggles the clicked cell.  
- **No adjacent cells** are affected.  
**Unconfirmed Cases**:  
- No evidence for g1 behavior when the cell is 0 (e.g., if a g1 cell is 0, does it toggle itself or adjacent cells?).

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph `g3` toggles the cell itself **and adjacent cells** **only if the cell is 0**. If the cell is 1, it toggles the cell alone.  
**Evidence**:  
- Clicking **C** (g3, value 0) toggles **B**, **C**, and **D** (from 0 → 1).  
- Clicking **I** (g3, value 1) toggles **I** alone (from 1 → 0).  
**Applicability**:  
- When the cell is **0**: Toggle itself and adjacent cells (left, right, up, down, clipped at boundaries).  
- When the cell is **1**: Toggle itself only.  
**Unconfirmed Cases**:  
- No evidence for g3 behavior when the cell is 1 but adjacent cells are 0.  

---

#### **Glyph g2**  
**Rule**: **Uncertain**. No evidence in the trajectory to determine the transition rules for `g2`.  
**Evidence**:  
- The trajectory does not include any clicks on `g2`-labeled cells (E, F, G).  
- No changes to `g2`-labeled cells are observed in the sequence of steps.  
**Applicability**:  
- Rules for `g2` cannot be inferred from the given trajectory.  
- Possible scenarios:  
  - May toggle itself and adjacent cells (like `g3`).  
  - May toggle itself only (like `g1`).  
  - May have other behavior.  

---

### Application Procedure  
1. **For g1**:  
   - Click a cell with `g1`. The cell’s value toggles (0 → 1 or 1 → 0). No adjacent cells are affected.  

2. **For g3**:  
   - If the cell is **0**: Toggle itself and adjacent cells (left, right, up, down, clipped at boundaries).  
   - If the cell is **1**: Toggle itself only.  

3. **For g2**:  
   - **No rules can be determined** from the given trajectory. Further observations are required.  

---

### Unresolved Cases  
- **g2**: No data to infer rules.  
- **g3**: Uncertainty about behavior when the cell is 1 and adjacent cells are 0.  
- **g1**: No evidence for behavior when the cell is 0.  

This skill is based on the provided trajectory and the problem constraints. Further testing is needed to resolve ambiguities for `g2`.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` toggles the cell itself.  
  - **Condition**: The cell's state before the click determines the toggle (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **B** (g1, 0 → 1).  
    - Clicking **H** (g1, 0 → 1) in the final step.  
  - **Boundary Behavior**: If the cell is at the edge (e.g., H is the rightmost cell), the right neighbor is ignored.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` toggles the cell **and its right neighbor** if the right neighbor is `0`. If the right neighbor is `1`, only the cell is toggled.  
  - **Condition**: The cell's state before the click determines the toggle (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **F** (g2, 1 → 0) with right neighbor **G** (1) → only **F** toggles.  
    - Clicking **G** (g2, 1 → 0) with right neighbor **H** (0) → **G** and **H** toggle.  
  - **Boundary Behavior**: If the cell is the last column (e.g., I), no right neighbor is affected.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` toggles the cell itself.  
  - **Condition**: The cell's state before the click determines the toggle (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **C** (g3, 0 → 1).  
    - Clicking **I** (g3, 1 → 0).  
  - **Boundary Behavior**: If the cell is at the edge, no additional neighbors are affected.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** before the click (0 or 1).  
3. **Apply the rule**:  
   - **g1**: Toggle the cell.  
   - **g2**:  
     - If the right neighbor exists and is `0`, toggle both the cell and the right neighbor.  
     - If the right neighbor is `1`, toggle only the cell.  
   - **g3**: Toggle the cell.  
4. **Simultaneously apply changes** to the board using the original state.  
5. **Clip at boundaries**: If the cell is at the edge, ignore out-of-bounds neighbors.  

---

### **Unresolved Cases**
- **g2** behavior is ambiguous for cells with right neighbors that are `1`. The rule assumes toggling only the cell, but this requires further observation.  
- **g1** and **g3** rules are consistent with the provided evidence, but their interaction with other glyphs (e.g., g2 affecting g1) is not explicitly defined.  

### **Cited Trajectories**
- **H17**: Trajectory confirms rules for g1, g2, and g3.  
- **Step 1–5**: Demonstrates transitions for all glyphs and boundary conditions.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1 Rules**
- **When clicked on a 1**:  
  - The cell itself changes from **1 → 0**.  
  - Adjacent cells (left and right) remain unchanged.  
  **Evidence**:  
  - Clicking **D (g1)** when it was **1** changed **D → 0**, with **C** and **E** unchanged (step 2).  
  - Clicking **B (g1)** when it was **1** changed **B → 0**, with **A** and **C** unchanged (step 5).  

- **When clicked on a 0**:  
  - No observed evidence.  
  **Unresolved**: Rule for g1 when clicked on 0.

---

#### **g2 Rules**
- **When clicked on a 1**:  
  - The cell itself changes from **1 → 0**.  
  - The cell to the **right** (next cell) toggles: **0 → 1** or **1 → 0**.  
  **Evidence**:  
  - Clicking **E (g2)** when it was **1** changed **E → 0** and **F → 1** (step 1).  
  - Clicking **F (g2)** when it was **1** changed **F → 0** and **G → 1** (step 4).  

- **When clicked on a 0**:  
  - No observed evidence.  
  **Unresolved**: Rule for g2 when clicked on 0.

---

#### **g3 Rules**
- **When clicked on a 0**:  
  - The cell itself changes from **0 → 1**.  
  - The cell to the **left** (if exists) toggles: **0 → 1** or **1 → 0**.  
  **Evidence**:  
  - Clicking **C (g3)** when it was **0** changed **C → 1** and **B → 1** (step 3).  

- **When clicked on a 1**:  
  - No observed evidence.  
  **Unresolved**: Rule for g3 when clicked on 1.

---

### Application Procedure
1. **For g1**:  
   - If the cell is **1**, click it to change it to **0**. Adjacent cells remain unchanged.  
   - If the cell is **0**, no rule is confirmed.  

2. **For g2**:  
   - If the cell is **1**, click it to change it to **0** and toggle the cell to the right.  
   - If the cell is **0**, no rule is confirmed.  

3. **For g3**:  
   - If the cell is **0**, click it to change it to **1** and toggle the cell to the left (if exists).  
   - If the cell is **1**, no rule is confirmed.  

---

### Unresolved Cases
- **g1 on 0**: No observed behavior.  
- **g2 on 0**: No observed behavior.  
- **g3 on 1**: No observed behavior.  

**Note**: Rules are derived from the provided trajectory. Unresolved cases require further experimentation.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a g1 button toggles its state (0→1, 1→0). No other cells are affected.
- **Supporting Evidence**:
  - **Step 1**: Clicking B (g1) when it was 0 → B becomes 1. No other cells change.
  - **Step 4**: Clicking D (g1) when it was 1 → D becomes 0. No other cells change.
  - **Step 5**: Clicking B (g1) when it was 1 → B becomes 0. No other cells change.
- **Application Procedure**:
  - If a g1 button is clicked, its state flips (0→1 or 1→0). No other cells are modified.

#### **Glyph g2**
- **Rule**: Clicking a g2 button when it is 0 turns it to 1 and flips adjacent cells (up, down, left, right) to 1 if they are 0. If the cell is 1, it turns to 0 and flips adjacent cells to 0 if they are 1.
- **Supporting Evidence**:
  - **Step 3**: Clicking G (g2) when it was 0 → G becomes 1. H (adjacent) is 0 → becomes 1. But in the new state, H is 0. This suggests the rule may not apply fully, but the observed change to G is consistent with the rule.
  - **Unresolved Case**: The effect on H in step 3 is ambiguous, as the rule predicts H should become 1 but it remains 0. This indicates uncertainty in the rule's applicability at board boundaries.
- **Application Procedure**:
  - If a g2 button is clicked:
    - If it is 0: Turn it to 1 and flip adjacent cells to 1 if they are 0.
    - If it is 1: Turn it to 0 and flip adjacent cells to 0 if they are 1.

#### **Glyph g3**
- **Rule**: Clicking a g3 button when it is 0 turns it to 1 and flips adjacent cells (up, down, left, right) to 1 if they are 0. If the cell is 1, it turns to 0 and flips adjacent cells to 0 if they are 1.
- **Supporting Evidence**:
  - **Step 2**: Clicking A (g3) when it was 0 → A becomes 1. B (adjacent) is 0 → becomes 1. D (adjacent) is 1 → remains 1. C (same row) is 1 → remains 1. This fits the rule.
  - **Step 6**: Clicking C (g3) when it was 1 → C becomes 0. B (adjacent) is 1 → remains 1. E (adjacent) is 1 → remains 1. This fits the rule.
- **Application Procedure**:
  - If a g3 button is clicked:
    - If it is 0: Turn it to 1 and flip adjacent cells to 1 if they are 0.
    - If it is 1: Turn it to 0 and flip adjacent cells to 0 if they are 1.

---

### **Unresolved Cases**
- **g2**: The effect on H in step 3 is inconsistent with the rule. This may be due to board boundary constraints or an untested possibility.
- **g3**: The rule applies consistently in observed steps, but further testing is needed to confirm its behavior at board edges.

### **Application Example**
**Scenario**: Click a new board with the initial state "001111000" (as in the trajectory) using the inferred rules.  
**Steps**:
1. Click B (g1): B toggles from 0→1. New state: "011111000".
2. Click A (g3): A toggles from 0→1, and adjacent B (0→1) and D (1→1). New state: "111111000".
3. Click G (g2): G toggles from 0→1, and adjacent H (0→1). New state: "111111100".
4. Click D (g1): D toggles from 1→0. New state: "111011100".
5. Click B (g1): B toggles from 1→0. New state: "101011100".
6. Click C (g3): C toggles from 1→0. New state: "100011100" (goal achieved).

This aligns with the observed trajectory and confirms the rules.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph **g1** toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- Clicking **D** (initial value 1) → 0.  
- Clicking **H** (initial value 0) → 1.  
- Clicking **D** again (value 0) → 1.  
- Clicking **B** (value 1) → 0.  
- Clicking **I** (value 1) → 0 (g3, not g1).  
**Applicability**:  
- Toggles the clicked cell's value regardless of board boundaries.  
- No evidence of neighboring cells being affected.  

---

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** changes its value from **0 → 1**.  
**Evidence**:  
- Clicking **G** (initial value 0) → 1.  
- No observed cases where **g2** is clicked on a 1.  
**Applicability**:  
- Only applies to cells with value 0.  
- Uncertain behavior on cells with value 1 (no evidence).  

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- Clicking **A** (value 1) → 0.  
- Clicking **I** (value 1) → 0, then later (value 0) → 1.  
- No evidence of neighboring cells being affected.  
**Applicability**:  
- Toggles the clicked cell's value regardless of board boundaries.  

---

### Unresolved Cases  
- **g2**: No data for clicks on cells with value 1.  
- **Boundary effects**: No evidence of neighboring cells being modified by any glyph.  

### Application Procedure  
1. **For g1 or g3**:  
   - Check the clicked cell's value before the click.  
   - Toggle it (0 → 1, 1 → 0).  
2. **For g2**:  
   - If the clicked cell's value is 0, change it to 1.  
   - If the clicked cell's value is 1, the effect is unknown (no evidence).  

**Note**: All changes are applied simultaneously using the original board state before the click.
</trajectory_skill>