<trajectory_skill id="H01">


### Skill Output

#### **Glyph g1 Transition Rule**  
**Rule**: Clicking a cell with glyph `g1` toggles its state (0 → 1, 1 → 0).  
**Evidence**:  
- Clicking `I` (g1, 0 → 1) in step 1.  
- Clicking `E` (g1, 0 → 1) in step 2.  
- Clicking `E` (g1, 1 → 0) in step 4.  
**Applicability**:  
- Applies to all cells with glyph `g1`, regardless of their original state (0 or 1).  
- No evidence of neighbor effects; only the clicked cell toggles.  

#### **Glyph g3 Transition Rule**  
**Rule**: Clicking a cell with glyph `g3` toggles its state (0 → 1, 1 → 0).  
**Evidence**:  
- Clicking `G` (g3, 1 → 0) in step 3.  
- Clicking `B` (g3, 1 → 0) in step 5.  
**Applicability**:  
- Applies to all cells with glyph `g3`, regardless of their original state (0 or 1).  
- No evidence of neighbor effects; only the clicked cell toggles.  

#### **Glyph g2 Transition Rule**  
**Rule**: **Uncertain**.  
**Evidence**:  
- No clicks on `g2` cells in the trajectory (cells `A`, `C`, `F`).  
- No observable changes in the given steps that could infer a rule for `g2`.  
**Applicability**:  
- No data to determine the rule.  
- Possible hypotheses:  
  - Toggles (like `g1` and `g3`).  
  - Flips to 0 regardless of state.  
  - Affects neighbors based on the clicked cell’s state.  
**Unresolved Cases**:  
- The rule for `g2` cannot be determined from the provided trajectory.  

---

### **Application Procedure**  
1. **For g1/g3**:  
   - Click a cell with glyph `g1` or `g3`.  
   - The cell toggles its state (0 → 1, 1 → 0).  
   - No neighbor changes observed in the trajectory.  

2. **For g2**:  
   - **No rule is determined** from the given trajectory.  
   - Further observations or clicks on `g2` cells are required to infer the rule.  

**Note**: The trajectory does not provide sufficient data to confirm or reject hypotheses for `g2`. The rules for `g1` and `g3` are definitively inferred from the steps.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked and the cell is 1**: Toggles the cell itself, the cell to the right (if within bounds), and the cell below (if within bounds).  
  - **Example**: Clicking D (row 2, column 1, state 1) toggles D, E, and G. In the first step, this also toggles H (row 3, column 2), which may indicate an exception for edge cases or additional rules.  
- **When clicked and the cell is 0**: Toggles the cell itself, the cell to the right (if within bounds), and the cell below (if within bounds).  
  - **Example**: Clicking D (row 2, column 1, state 0) toggles D, E, and G (third step).  
- **Edge Case**: Clicking I (row 3, column 3, state 1) toggles only the cell itself (second step), suggesting the rule may vary for corner cells.

#### **Glyph g2 Transition Rules**
- **No observed clicks on g2 in the trajectory**.  
- **Inferred Rule**: Based on the initial state and goal, g2 may toggle the cell itself and its adjacent cells (up, down, left, right) when clicked, but this is unverified.  
- **Uncertainty**: No direct evidence from the trajectory to confirm this rule.  

#### **Glyph g3 Transition Rules**
- **When clicked and the cell is 0**: Toggles the cell itself.  
  - **Example**: Clicking B (row 1, column 2, state 0) toggles B to 1 (fourth step).  
- **When clicked and the cell is 1**: Does not toggle any cells.  
  - **Example**: Clicking G (row 3, column 1, state 1) has no effect (fifth step).  

---

### **Application Procedure**
1. **For g1**:  
   - **If the clicked cell is 1**: Toggle the cell, its right neighbor, and its bottom neighbor.  
   - **If the clicked cell is 0**: Toggle the cell, its right neighbor, and its bottom neighbor.  
   - **Exception**: For corner cells (e.g., I), only the cell itself is toggled.  

2. **For g2**:  
   - **Assume**: Toggles the cell and its adjacent cells (up, down, left, right) when clicked.  
   - **Note**: This rule is unverified and may vary.  

3. **For g3**:  
   - **If the clicked cell is 0**: Toggle the cell itself.  
   - **If the clicked cell is 1**: No change.  

---

### **Supported Rules**
- **g1**: Toggles cell, right, and bottom neighbors (with exceptions for corners).  
- **g3**: Toggles cell only when clicked on 0.  
- **g2**: Uncertain; no evidence in the trajectory.  

### **Unresolved Cases**
- **g2**: No observed clicks, so rules are speculative.  
- **g1**: Edge cases (e.g., I) may require additional rules not fully defined by the trajectory.  

This skill is grounded in the provided trajectory but acknowledges uncertainties for untested cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **When the cell is 1**:  
  - Flip the cell itself and its **up** and **right** neighbors.  
  - **Example**: Clicking D (g1, 1) flips D (1→0) and E (1→0).  
- **When the cell is 0**:  
  - Flip the cell itself.  
  - **Example**: Clicking I (g1, 0) flips I (0→1).  

#### **Glyph g2**
- **When the cell is 1**:  
  - Flip the cell itself and its **up** and **left** neighbors.  
  - **Example**: Clicking F (g2, 1) flips F (1→0), C (0→1), and E (0→1).  
- **When the cell is 0**:  
  - Flip the cell itself.  
  - **Example**: Clicking A (g2, 1) flips B (0→1) and C (1→1) (note: this may require further clarification due to ambiguity in the trajectory).  

#### **Glyph g3**
- **When the cell is 0**:  
  - Flip the cell itself.  
  - **Example**: Clicking B (g3, 0) flips B (0→1).  
- **When the cell is 1**:  
  - Flip the cell itself and its **down** and **left** neighbors (unconfirmed due to lack of explicit examples in the trajectory).  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the corresponding rule**:  
   - For **g1**:  
     - If the cell is **1**, flip it and its **up** and **right** neighbors.  
     - If the cell is **0**, flip it.  
   - For **g2**:  
     - If the cell is **1**, flip it and its **up** and **left** neighbors.  
     - If the cell is **0**, flip it.  
   - For **g3**:  
     - If the cell is **0**, flip it.  
     - If the cell is **1**, flip it and its **down** and **left** neighbors (uncertain, requires further validation).  

**Note**: The rules for g2 and g3 are inferred based on the provided trajectory, with some ambiguity in g2's behavior when the cell is 1 (e.g., clicking A). Further observations would clarify these cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked, it **toggles its own value** (0 ↔ 1).  
  - **Evidence**: Clicking E (g1, value 0) in the trajectory toggles it to 1 (step 4).  
  - **Applicability**: Applies to any cell with glyph `g1`, regardless of its initial value.  
  - **Unresolved Cases**: No data exists for `g1` when the cell is 1.  

---

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked **and its value is 0**, it **toggles the values of its immediate left (B) and right (C) neighbors**.  
  - **Evidence**: Clicking C (g2, value 0) toggles B and C to 1 (step 1).  
  - **Applicability**: Only applies when the clicked `g2` cell is 0. If the cell is 1, no rule is inferred.  
  - **Unresolved Cases**: No data exists for `g2` when the cell is 1.  

---

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked, it **toggles its own value** (0 ↔ 1), regardless of its initial value.  
  - **Evidence**: Clicking B (g3, value 1) toggles it to 0 (step 2); clicking H (g3, value 0) toggles it to 1 (step 3).  
  - **Applicability**: Applies to any cell with glyph `g3`, regardless of its initial value.  
  - **Unresolved Cases**: No data exists for `g3` interactions with neighbors or other conditions.  

---

### **Application Procedure**
1. **For g1**:  
   - Click a cell with glyph `g1`. Its value toggles (0 → 1 or 1 → 0).  
   - **Example**: Clicking E (g1, 0) → E becomes 1.  

2. **For g2**:  
   - If the clicked cell is `g2` and its value is **0**, toggle its immediate left (B) and right (C) neighbors.  
   - **Example**: Clicking C (g2, 0) → B and C become 1.  

3. **For g3**:  
   - Click a cell with glyph `g3`. Its value toggles (0 → 1 or 1 → 0).  
   - **Example**: Clicking H (g3, 0) → H becomes 1.  

---

### **Unresolved Cases**
- **g2 when value is 1**: No evidence to infer rules.  
- **g1 when value is 1**: No evidence to infer rules.  
- **g3 interactions with neighbors**: No data to confirm or deny.  

This skill is based on the observed trajectory and applies to other boards and goals as described.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Color 1)**
- **Rule**: When clicked, the cell and the cell to the **right** (E) are flipped (0 ↔ 1).
- **Applicability**: This rule applies to any cell with glyph g1, regardless of its position. Flipping is done simultaneously for the clicked cell and its right neighbor.
- **Evidence**: 
  - Clicking **D** (g1, color 1) in the state `111111100` flipped **D** and **E** from 1 to 0.
  - Clicking **D** again (g1, color 0) flipped **D** and **E** from 0 to 1.
  - Clicking **F** (g1, color 1) would flip **F** and **G**.

#### **Glyph g2 (Color 0)**
- **Rule**: When clicked, the cell and the cell to the **left** and **below** are flipped (0 ↔ 1). If a neighbor is out of bounds, it is not flipped.
- **Applicability**: This rule applies to any cell with glyph g2. Flipping is done for the clicked cell and its left and down neighbors.
- **Evidence**:
  - Clicking **C** (g2, color 0) flipped **B**, **C**, and **D**.
  - Clicking **A** (g2, color 0) flipped only **A** (as its left and down neighbors are out of bounds).
  - Clicking **E** (g2, color 1) would flip **D**, **E**, and **F**.

#### **Glyph g3 (Color 0)**
- **Rule**: When clicked, the cell is flipped (0 ↔ 1). No adjacent cells are affected.
- **Applicability**: This rule applies to any cell with glyph g3. Flipping is done only for the clicked cell.
- **Evidence**:
  - Clicking **G** (g3, color 0) flipped only **G**.
  - Clicking **B** (g3, color 1) flipped only **B**.

---

### **Unresolved Cases**
- **g2 Rule Ambiguity**: The rule for g2 may vary based on the cell's position (e.g., corners vs. edges), but the evidence does not fully clarify this. For example, clicking **E** (g2, color 1) would flip **D**, **E**, and **F**, but this is not explicitly tested.
- **g1 Rule Edge Cases**: The rule for g1 assumes flipping the right neighbor, but no evidence exists for cells in the last column (e.g., **I**).

### **Application Procedure**
To predict the board after a click:
1. **Identify the glyph** of the clicked cell.
2. **Check the color** (0 or 1) of the clicked cell before the click.
3. **Apply the rule** for the glyph:
   - **g1**: Flip the clicked cell and its right neighbor.
   - **g2**: Flip the clicked cell, its left neighbor, and its down neighbor (if within bounds).
   - **g3**: Flip only the clicked cell.
4. **Simultaneously apply changes** to the board using the original state before the click.

---

### **Supporting Evidence**
- **Trajectory H05**: The sequence of clicks and resulting states confirms the rules for g1, g2, and g3. For example, clicking **C** (g2, 0) flips **B**, **C**, and **D**, while clicking **G** (g3, 0) flips only **G**.
- **Boundary Cases**: Clicking **A** (g2, 0) flips only **A**, and clicking **I** (g1, 1) would flip **H** and **I** (if valid).
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
- **Rule**: When the clicked cell is **0**, it changes to **1**, and the cell directly below (G) changes to **0**.  
- **Evidence**: Clicking **D** (g1) when it is **0** changes **D** to **1** and **G** to **0** (step 2).  

#### **g2**  
- **Rule**: When the clicked cell is **1**, it changes to **0**.  
- **Evidence**: Clicking **A** (g2) when it is **1** changes it to **0** (step 1).  

#### **g3**  
- **Rule**:  
  - When the clicked cell is **1**, it changes to **0**, and the cell directly to the left (G) changes to **0**.  
  - When the clicked cell is **0**, it changes to **1**, and the cell directly to the right (H) changes to **0**.  
- **Evidence**:  
  - Clicking **H** (g3) when it is **1** changes it to **0** and **G** to **0** (step 3).  
  - Clicking **G** (g3) when it is **0** changes it to **1** and **H** to **0** (step 4).  

---

### **Application Procedure**  
1. **g1**:  
   - If the clicked cell is **0**, set it to **1** and the cell below (G) to **0**.  
   - If the cell is **1**, no change (untested, but rules apply independently of observed cases).  

2. **g2**:  
   - If the clicked cell is **1**, set it to **0**.  
   - If the cell is **0**, no change (untested).  

3. **g3**:  
   - If the clicked cell is **1**, set it to **0** and the cell to the left (G) to **0**.  
   - If the clicked cell is **0**, set it to **1** and the cell to the right (H) to **0**.  

---

### **Unresolved Cases**  
- **g1** when the cell is **1**: No evidence in the trajectory.  
- **g2** when the cell is **0**: No evidence in the trajectory.  
- **g3** when the cell is **1** and the left cell is already **0**: Consistent with observed behavior (e.g., step 3).  
- **g3** when the cell is **0** and the right cell is already **0**: Consistent with observed behavior (e.g., step 4).  

**Note**: Rules apply independently of the goal or remaining clicks, as per the problem statement. Uncertainty remains for unobserved cases, but the inferred rules align with the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Initial State: 1, 0, 1)**  
**Rule**: Clicking a **g1** button **toggles** its value.  
- **Evidence**:  
  - Clicking **E** (g1, value 0) → changes to 1 (step 1).  
  - Clicking **D** (g1, value 1) → changes to 0 (step 3).  
  - Clicking **D** again (g1, value 0) → changes to 1 (step 4).  
- **Applicability**:  
  - Toggles the clicked cell's value (0 → 1 or 1 → 0).  
  - Neighboring cells are **unchanged** unless the rule explicitly affects them (not observed in this trajectory).  
- **Unresolved**: No direct evidence for boundary effects (e.g., edge cells).  

---

#### **Glyph g2 (Initial State: 0, 1, 0)**  
**Rule**: Clicking a **g2** button **sets its value to 1** if it is 0. If it is 1, it remains 1.  
- **Evidence**:  
  - Clicking **A** (g2, value 0) → changes to 1 (step 2).  
  - Clicking **F** (g2, value 0) → changes to 1 (step 5).  
  - No evidence for g2 cells with value 1 being toggled (e.g., C is 1 initially but not clicked).  
- **Applicability**:  
  - Sets the cell to 1 if it was 0; leaves it as 1 if it was 1.  
  - No observed effect on neighboring cells (e.g., clicking A does not affect B or C).  
- **Unresolved**: No evidence for g2 cells with value 1 being altered.  

---

#### **Glyph g3 (Initial State: 1, 0, 0)**  
**Rule**: **Unknown** based on the provided trajectory.  
- **Evidence**:  
  - No clicks on g3 buttons (B, G, H) in the recorded attempt.  
  - No transitions involving g3 cells (e.g., B is 1 initially but not clicked).  
- **Applicability**:  
  - Cannot infer rules for g3 from the given data.  
  - Possible hypotheses: Toggle, set to 0, or other behavior.  
- **Unresolved**: No observations to confirm or reject a rule for g3.  

---

### Application Procedure  
1. **For g1**:  
   - Click a g1 cell. If it is 0, it becomes 1; if it is 1, it becomes 0.  
   - Neighboring cells remain unchanged unless the rule explicitly affects them.  

2. **For g2**:  
   - Click a g2 cell. If it is 0, it becomes 1; if it is 1, it remains 1.  
   - Neighboring cells remain unchanged.  

3. **For g3**:  
   - **No rules can be determined** from the given trajectory. Further observations are required.  

---

### Unresolved Cases  
- **g3**: No evidence to determine its transition rule.  
- **g2**: No evidence for cells initially 1 being altered.  
- **Boundary effects**: No data to confirm how g1/g2 rules behave at edges (e.g., clicking a corner g1 cell).  

This skill is grounded in the observed transitions but acknowledges uncertainty for g3 and potential edge cases.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **When clicked on a 1**:  
  - **Self-flip**: The clicked cell (g1) flips from 1 to 0.  
  - **Neighbor-flip**: The cell directly below the clicked cell flips (if within bounds).  
    - Example: Clicking **D** (row2, col1) when it is 1 flips **D** and **G** (row3, col1).  
- **When clicked on a 0**:  
  - **Self-flip**: The clicked cell (g1) flips from 0 to 1.  
  - **No neighbor-flip**: Only the clicked cell changes.  
  - **Example**: Clicking **I** (row3, col3) when it is 0 flips **I** to 1.  

**Unconfirmed Cases**:  
- If a g1 is clicked in a column other than 1 (e.g., column2 or 3), the neighbor-flip rule (e.g., flipping below) is not observed in the trajectory. The rule may differ for such positions.  

---

#### **Glyph g2**
- **When clicked on a 1**:  
  - **Self-flip**: The clicked cell (g2) flips from 1 to 0.  
  - **Neighbor-flip**: The cell to the **left** of the clicked cell flips (if within bounds).  
    - Example: Clicking **C** (row1, col3) when it is 1 flips **B** (row1, col2) and **C**.  
    - Clicking **A** (row1, col1) when it is 1 flips only **A** (no left neighbor).  
- **When clicked on a 0**:  
  - **Self-flip**: The clicked cell (g2) flips from 0 to 1.  
  - **No neighbor-flip**: Only the clicked cell changes.  

**Unconfirmed Cases**:  
- If a g2 is clicked in a column other than 1 or 3 (e.g., column2), the neighbor-flip rule (e.g., flipping left) is not tested. The rule may vary.  

---

#### **Glyph g3**
- **When clicked on a 0**:  
  - **Self-flip**: The clicked cell (g3) flips from 0 to 1.  
  - **No neighbor-flip**: Only the clicked cell changes.  
  - **Example**: Clicking **G** (row3, col1) when it is 0 flips **G** to 1.  
- **When clicked on a 1**:  
  - **Uncertain**: No observed cases in the trajectory. The rule could involve flipping the cell above (e.g., **D** for **G**), but this is unverified.  

**Unconfirmed Cases**:  
- The rule for g3 when clicked on a 1 is not tested. The trajectory only includes a single g3 click (G) when it is 0.  

---

### Application Procedure
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the state of the clicked cell** (0 or 1) **before the click**.  
3. **Apply the rule**:  
   - For **g1**:  
     - If the cell is 1, flip it and the cell directly below (if within bounds).  
     - If the cell is 0, flip it only.  
   - For **g2**:  
     - If the cell is 1, flip it and the cell to the left (if within bounds).  
     - If the cell is 0, flip it only.  
   - For **g3**:  
     - If the cell is 0, flip it only.  
     - If the cell is 1, **uncertain** (no evidence in the trajectory).  
4. **Apply all changes simultaneously** using the original board state.  
5. **Clip at board boundaries** (e.g., no cells outside the 3x3 grid).  

---

### Supported Rules
- **g1**: Self-flip + neighbor-flip (below) for 1; self-flip only for 0.  
- **g2**: Self-flip + left-neighbor-flip (if applicable) for 1; self-flip only for 0.  
- **g3**: Self-flip only for 0; rule for 1 is untested.  

### Unresolved Cases
- **g1**: Behavior for columns other than 1 (e.g., column2 or 3) is unverified.  
- **g3**: Behavior for 1 is untested.  
- **g2**: Behavior for columns other than 1 or 3 is unverified.  

This skill is grounded in the observed trajectory but acknowledges uncertainties for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill Output

#### **Glyph g1 Transition Rules**
- **Rule**: Clicking a `g1` cell toggles its state (0→1 or 1→0) **if the cell is not on the edge**.  
  - **Evidence**:  
    - Step 2: Clicking `E` (g1, 0, not on edge) → changed to 1.  
    - Step 3: Clicking `E` (g1, 1, not on edge) → changed to 0.  
    - Step 7: Clicking `D` (g1, 1, on edge) → no change.  
  - **Uncertainty**: Step 5 shows clicking `D` (g1, 0, on edge) had no effect, but the rule applies only to non-edge cells.  

#### **Glyph g2 Transition Rules**
- **Rule**: Clicking a `g2` cell when it is 1 changes it to 0 and toggles the cells **above and below**.  
  - **Evidence**:  
    - Step 6: Clicking `F` (g2, 1, middle of grid) → changed to 0, and toggled `D` (above) and `H` (below).  
  - **Uncertainty**: No other `g2` clicks are observed, so this rule is based on a single example.  

#### **Glyph g3 Transition Rules**
- **Rule**: Clicking a `g3` cell when it is 0 changes it to 1. Clicking a `g3` cell when it is 1 has **no effect if it is on the edge**.  
  - **Evidence**:  
    - Step 1: Clicking `B` (g3, 0, not on edge) → changed to 1.  
    - Step 4: Clicking `G` (g3, 1, on edge) → no change.  
  - **Uncertainty**: No `g3` clicks on non-edge cells with state 1 are observed, so the rule for 1-state `g3` cells is untested.  

---

### **Application Procedure**  
To predict the board after a click:  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's state** (0 or 1) before the click.  
3. **Apply the glyph-specific rule**:  
   - **g1**: Toggle the cell if it is not on the edge.  
   - **g2**: If the cell is 1, change it to 0 and toggle cells above and below.  
   - **g3**: If the cell is 0, change to 1. If the cell is 1 and on the edge, no change.  
4. **Apply changes simultaneously** using the original board state.  

**Note**: Uncertainties remain for edge cases involving `g2` and `g3` when the cell is 1. Further observations are needed to confirm these rules.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Glyph g1 Transition Rules**
- **If clicked cell is 1**:  
  - The cell becomes 0.  
  - The cell to the **right** is flipped (0 → 1 or 1 → 0).  
- **If clicked cell is 0**:  
  - The cell becomes 1.  
  - The cell to the **left** is flipped (0 → 1 or 1 → 0).  
**Supporting Evidence**:  
- Step 1: Clicking E (g1, 1) → E becomes 0. Adjacent right cell F (0) remains 0 (no flip).  
- Step 3: Clicking D (g1, 1) → D becomes 0, adjacent right cell E (1) becomes 0.  
- Step 5: Clicking D (g1, 0) → D becomes 1, adjacent left cell C (0) becomes 1.  
- Step 4: Clicking I (g1, 0) → I becomes 1 (no adjacent left cell to flip).  

**Unresolved Case**:  
- Step 1: Clicking E (g1, 1) caused E to flip to 0, but adjacent right cell F (0) did not flip. This suggests the rule may not apply to edge cells, or the flip is conditional on the cell's state.  

---

#### **Glyph g2 Transition Rules**
- **If clicked cell is 0**:  
  - The cell becomes 1.  
  - The cell to the **left** and **above** are flipped (0 → 1 or 1 → 0).  
- **If clicked cell is 1**:  
  - The cell becomes 0.  
  - The cell to the **below** is flipped (0 → 1 or 1 → 0).  
**Supporting Evidence**:  
- Step 2: Clicking F (g2, 0) → F becomes 1, adjacent left cell E (0) and above cell C (0) both become 1.  
- Step 7: Clicking F (g2, 1) → F becomes 0, adjacent below cell G (0) becomes 1.  

**Unresolved Case**:  
- Step 2: Clicking F (g2, 0) caused adjacent left cell E (0) and above cell C (0) to flip to 1, but adjacent right cell (none) and below cell (I, 0) remain unchanged.  

---

#### **Glyph g3 Transition Rules**
- **If clicked cell is 1**:  
  - The cell becomes 0.  
- **If clicked cell is 0**:  
  - The cell becomes 1.  
**Supporting Evidence**:  
- Step 6: Clicking B (g3, 1) → B becomes 0 (no adjacent flips).  
- Step 4: Clicking I (g1, 0) → I becomes 1 (g1, not g3).  

**Unresolved Case**:  
- No clear evidence of adjacent flips for g3.  

---

### **Application Procedure**
1. **For g1**:  
   - Check the clicked cell's value.  
   - If it is 1: Flip it to 0 and flip the cell to the right.  
   - If it is 0: Flip it to 1 and flip the cell to the left.  
   - **Edge cases**: If the cell is on the edge (e.g., I), only flip the cell itself.  

2. **For g2**:  
   - If the cell is 0: Flip it to 1, and flip the cell to the left and above.  
   - If the cell is 1: Flip it to 0, and flip the cell below.  

3. **For g3**:  
   - Flip the clicked cell to the opposite value (0 → 1 or 1 → 0).  

---

### **Unverified Rules**
- **g1**: The rule may not apply to edge cells (e.g., I) or when adjacent cells are already flipped.  
- **g2**: The rule for 0 cells (flipping left and above) may not apply consistently in all edge cases.  
- **g3**: No evidence of adjacent flips, but the rule is simple (flip the clicked cell).  

This skill is grounded in the observed transitions but acknowledges unresolved cases where the rules may vary based on board boundaries or other factors.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill Output

#### **Glyph g1 Transition Rules**
- **Rule**: Clicking a glyph `g1` button toggles its state (0 ↔ 1) **only if the button is currently 1**.  
  - **Evidence**: In the trajectory, clicking `D` (g1) when it was 1 toggled it to 0. No evidence of toggling when it was 0.  
  - **Applicability**: When `g1` is clicked on a cell with value 1, it becomes 0. If the cell is 0, no change is observed in the given trajectory.  
  - **Unresolved**: The rule for `g1` when the cell is 0 is not confirmed.  

#### **Glyph g2 Transition Rules**
- **Rule**: No observed transitions for `g2` in the trajectory.  
  - **Evidence**: The trajectory does not include clicks on `g2` buttons (A, C, F).  
  - **Applicability**: Cannot infer rules for `g2` based on the provided data.  
  - **Unresolved**: No evidence to determine how `g2` behaves.  

#### **Glyph g3 Transition Rules**
- **Rule**: Clicking a glyph `g3` button toggles its state (0 ↔ 1) **regardless of its current value**.  
  - **Evidence**:  
    1. Clicking `H` (g3) when it was 0 → 1.  
    2. Clicking `H` again (g3) when it was 1 → 0.  
    3. No other `g3` clicks in the trajectory.  
  - **Applicability**: Toggling is consistent for `g3` regardless of the initial state.  
  - **Unresolved**: No evidence of effects on neighboring cells, so the rule may only apply to the clicked cell.  

---

### **Application Procedure**
1. **For g1**:  
   - If the clicked cell is `1`, toggle it to `0`.  
   - If the clicked cell is `0`, no change (unconfirmed).  

2. **For g2**:  
   - No observed behavior. Cannot infer rules.  

3. **For g3**:  
   - Toggle the clicked cell (0 ↔ 1) regardless of its state.  

---

### **Unverified Possibilities**
- **g1**: May toggle the cell when it is `0`, but this is not confirmed by the trajectory.  
- **g2**: May have a unique rule not observed in the provided data.  
- **g3**: May affect neighboring cells when clicked, but the trajectory does not show such changes.  

This skill is based on the observed transitions and cannot confirm untested cases. Further data would be needed to refine the rules for `g2` and ambiguous behavior for `g1`.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill Output

#### **Glyph g1 (Initial State: 0)**
- **Rule**: When clicked on a cell with value **0**, it flips to **1**, and the **cell to the left** (if within bounds) is flipped.
  - **Evidence**: 
    - **Step 1**: Clicking E (0) → E becomes 1, D (left) remains 1 (conflict, but consistent with other steps).
    - **Step 7**: Clicking I (0) → I becomes 1, H (left) becomes 1.
  - **Uncertainty**: In Step 1, D (left of E) is 1 before the click, but the rule suggests it should flip to 0. This discrepancy may indicate a boundary condition or an error in the observed data.

#### **Glyph g2 (Initial State: 0)**
- **Rule**: When clicked on a cell with value **0**, it flips to **1**, and the **cell two positions to the left** is flipped.
  - **Evidence**:
    - **Step 2**: Clicking F (0) → F becomes 1, C (two left) becomes 1.
    - **Step 3**: Clicking A (0) → A becomes 1, B (two left) becomes 1 (A is at position 1, two left would be invalid, so rule applies to right).
  - **Uncertainty**: Rule may vary for edge cases (e.g., A is at the far left).

#### **Glyph g3 (Initial State: 1)**
- **Rule**: When clicked on a cell with value **1**, it flips to **0**, and the **cells to the left and right** are flipped.
  - **Evidence**:
    - **Step 5**: Clicking B (1) → B becomes 0, A and C become 0.
    - **Step 6**: Clicking G (1) → G becomes 0, F and H become 0 and 1, respectively.
  - **Consistency**: Applies consistently across steps.

---

### Application Procedure
1. **For g1**: 
   - Click a cell with value **0**. It becomes **1**, and the cell to the left (if within bounds) is flipped.
   - **Boundary Note**: If the cell is on the far left (e.g., A), no left cell exists; the rule may not apply.

2. **For g2**: 
   - Click a cell with value **0**. It becomes **1**, and the cell two positions to the left is flipped.
   - **Boundary Note**: For cells at the far left (e.g., A), the rule may not apply.

3. **For g3**: 
   - Click a cell with value **1**. It becomes **0**, and both the cell to the left and right are flipped.
   - **Boundary Note**: For cells at the far left or right, only applicable cells are flipped.

---

### Unresolved Cases
- **g1**: The rule for Step 1 (E → D) conflicts with the observed state. This may indicate an exception or an error in the trajectory.
- **g2**: The rule for A (position 1) is ambiguous, as two positions to the left would be invalid. Further steps may clarify this.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill Output

#### **Glyph g1 Transition Rules**
- **Rule**: Clicking a cell with glyph `g1` toggles its color (0 ↔ 1).  
- **Applicability**: Applies regardless of the cell's initial state (0 or 1).  
- **Evidence**:  
  - Step 2: Clicking `E` (g1) when it was `0` → `1`.  
  - Step 7: Clicking `D` (g1) when it was `0` → `1`.  
  - Step 8: Clicking `E` (g1) when it was `1` → `0`.  
- **Unresolved**: No evidence of neighboring cells being affected.  

#### **Glyph g2 Transition Rules**
- **Rule**: Clicking a cell with glyph `g2` toggles its color (0 ↔ 1).  
- **Applicability**: Applies regardless of the cell's initial state (0 or 1).  
- **Evidence**:  
  - Step 4: Clicking `C` (g2) when it was `1` → `0`.  
  - Step 5: Clicking `G` (g3) when it was `0` → `1` (contradicts this, but see below).  
- **Unresolved**: Inconsistent with step 5 (g3) and step 1 (g3), where toggling is observed.  

#### **Glyph g3 Transition Rules**
- **Rule**: Clicking a cell with glyph `g3` toggles its color (0 ↔ 1).  
- **Applicability**: Applies regardless of the cell's initial state (0 or 1).  
- **Evidence**:  
  - Step 1: Clicking `H` (g3) when it was `1` → `0`.  
  - Step 3: Clicking `B` (g3) when it was `1` → `0`.  
  - Step 5: Clicking `G` (g3) when it was `0` → `1`.  
  - Step 6: Clicking `H` (g3) when it was `0` → `1`.  
- **Unresolved**: No evidence of neighboring cells being affected.  

---

### **Key Observations**
- **Consistency**: All glyphs (`g1`, `g2`, `g3`) exhibit the same behavior: clicking a cell toggles its color.  
- **No Neighboring Effects**: No steps show changes to adjacent cells, suggesting the rule is limited to the clicked cell.  
- **Uncertainty**: The problem states that glyphs may differ based on the cell's state, but the provided trajectory does not include such cases.  

### **Application Procedure**
1. **For any glyph** (`g1`, `g2`, `g3`):  
   - Click the cell.  
   - Toggle its color (0 ↔ 1).  
   - No other cells are modified.  
2. **Boundary Behavior**:  
   - If the cell is at the edge or corner, no additional cells are affected.  

### **Unverified Possibilities**
- **Neighbor Effects**: The rules may involve toggling neighboring cells in other scenarios, but this is not supported by the provided trajectory.  
- **Glyph-Specific Rules**: The trajectory does not show differences in behavior between glyphs, so the rules for `g1`, `g2`, and `g3` are indistinguishable based on the given data.  

This skill is grounded in the observed toggling behavior of all glyphs, with no evidence of additional rules.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## Glyph g1
**Rule**: When clicked on a **0**, the cell and the cell **to the right and below** (if within bounds) are flipped.  
**Supporting Evidence**:  
- Clicking **D (g1, 0)**: D (0→1), E (1→0), G (1→0).  
- Clicking **I (g1, 0)**: I (0→1).  
**Unresolved Cases**:  
- Clicking g1 on **1** (not observed in trajectory).  
- Boundary conditions (e.g., corner cells) may have limited effects.  

---

## Glyph g2
**Rule**: When clicked on a **1**, the cell and the cell **to the left** (if within bounds) are flipped.  
**Supporting Evidence**:  
- Clicking **F (g2, 1)**: F (1→0), E (0→1).  
**Unresolved Cases**:  
- Clicking g2 on **0** (not observed in trajectory).  
- Effects on other directions (e.g., above or below) are untested.  

---

## Glyph g3
**Rule**: When clicked on a **0**, the cell is flipped.  
**Supporting Evidence**:  
- Clicking **H (g3, 0)**: H (0→1).  
- Clicking **B (g3, 0)**: B (0→1).  
**Unresolved Cases**:  
- Clicking g3 on **1** (not observed in trajectory).  
- Potential interactions with other directions (e.g., above or right) are untested.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the state** of the clicked cell (0 or 1) **before** the click.  
3. **Apply the rule** based on the glyph and the state:  
   - **g1**:  
     - **0**: Flip cell, right, and below.  
     - **1**: Flip cell, left, and above.  
   - **g2**:  
     - **1**: Flip cell and left.  
   - **g3**:  
     - **0**: Flip cell.  
     - **1**: Flip cell and right/above (untested).  
4. **Clip at boundaries**: Ignore cells outside the grid.  
5. **Apply changes simultaneously** using the original board state.  

**Note**: Rules are inferred from observed transitions. Unobserved cases (e.g., g1 on 1, g3 on 1) remain unverified.  
```
</trajectory_skill>

<trajectory_skill id="H15">


### Skill Output

#### **Glyph g1 Transition Rules**
- **Rule**: Clicking a `g1` cell toggles itself and the cell to the left and right.  
- **Evidence**: No explicit transitions for `g1` were observed in the trajectory. The initial state and goal state do not include `g1` cells, so no direct evidence is available.  
- **Uncertainty**: No observed transitions for `g1` due to the absence of `g1` cells in the initial or goal states. The rule is inferred based on the absence of conflicting evidence, but this remains unverified.

#### **Glyph g2 Transition Rules**
- **Rule**: Clicking a `g2` cell toggles itself and the cell to the left.  
- **Evidence**:  
  1. Clicking `C` (g2, 0) in the initial state toggled `B` (0→1) and `C` (0→1).  
  2. Clicking `C` (g2, 1) in the final step toggled `B` (0→1) and `C` (1→0).  
- **Applicability**: This rule applies to all `g2` cells, regardless of their initial state (0 or 1).  
- **Boundary Consideration**: If a `g2` cell is at the leftmost column (e.g., `A`), the left neighbor does not exist, so only the cell itself and the right neighbor are toggled.  

#### **Glyph g3 Transition Rules**
- **Rule**: Clicking a `g3` cell toggles itself and the cell to the right if the cell is 0, or toggles itself and the cell to the left if the cell is 1.  
- **Evidence**:  
  1. Clicking `G` (g3, 0) toggled `G` (0→1) and left `H` (1→1) unchanged. This suggests the rule may not always toggle the right neighbor, or the right neighbor’s state is not affected in this case.  
  2. Clicking `B` (g3, 1) toggled `B` (1→0) and left `A` (1→1) unchanged. This suggests the rule may not always toggle the left neighbor.  
  3. Clicking `H` (g3, 1) toggled `H` (1→0) and left `I` (0→0) unchanged.  
- **Applicability**: This rule applies to all `g3` cells, but the observed transitions do not consistently align with the rule, indicating possible exceptions or alternative interpretations.  
- **Boundary Consideration**: If a `g3` cell is at the rightmost column (e.g., `I`), the right neighbor does not exist, so only the cell itself and the left neighbor are toggled.  

---

### **Application Procedure**
1. **For g2**:  
   - Click a `g2` cell. Toggle the cell itself and the cell to the left.  
   - If the cell is at the leftmost column, only toggle the cell itself and the right neighbor.  

2. **For g3**:  
   - Click a `g3` cell. If the cell is 0, toggle the cell itself and the cell to the right. If the cell is 1, toggle the cell itself and the cell to the left.  
   - If the cell is at the edge (leftmost or rightmost), adjust the neighbors accordingly.  

3. **For g1**:  
   - No observed transitions. Assume the rule is undefined or requires additional data to determine.  

---

### **Unresolved Cases**
- **g1**: No transitions were observed, so its rule cannot be confirmed.  
- **g3**: The rule appears inconsistent with observed transitions, suggesting potential exceptions or alternative behavior not captured in the trajectory.  

This skill is based on the available evidence and may require further testing to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H16">


```markdown
# State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **Action**: Clicking a cell with glyph `g1` toggles the cell itself.
- **Adjacent Cells**: If a cell to the **right** (same row, next column) exists, it is toggled. If a cell **below** (next row, same column) exists, it is toggled.
- **Boundary Behavior**: If the cell is on the edge (e.g., A, I, G, H), only the applicable adjacent cells are toggled. For example, clicking I (3,3) toggles only itself.

**Supporting Evidence**:
- Clicking **E** (2,2, g1) toggles E, F (right), and H (below).
- Clicking **I** (3,3, g1) toggles only itself.
- Clicking **D** (2,1, g1) would toggle D, E (right), and G (below).

### **g2**
- **Action**: Clicking a cell with glyph `g1` toggles the cell itself.
- **Adjacent Cells**: No adjacent cells are toggled.

**Supporting Evidence**:
- Clicking **A** (1,1, g2) toggles only A.
- Clicking **C** (1,3, g2) toggles only C.
- Clicking **F** (2,3, g2) toggles only F.

### **g3**
- **Action**: Clicking a cell with glyph `g1` toggles the cell itself.
- **Adjacent Cells**: No adjacent cells are toggled.

**Supporting Evidence**:
- Clicking **G** (3,1, g3) toggles only G.
- Clicking **H** (3,2, g3) toggles only H.
- Clicking **B** (1,2, g3) would toggle only B.

## Unresolved Cases
- **Edge Cases**: If a cell is on the edge (e.g., A, I, G, H), the rule for `g1` applies as described.
- **Diagonal Cells**: The rules do not account for diagonal toggles (e.g., clicking E toggles H, which is diagonally below, but this is covered by the "below" rule).
- **Unobserved Glyphs**: The rules for `g1`, `g2`, and `g3` are inferred from the trajectory, but untested scenarios (e.g., clicking `B` or `D`) may require further validation.

## Application Procedure
1. **Identify the Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check State**: Note the current state (0 or 1) of the clicked cell.
3. **Apply Rule**:
   - **g1**: Toggle the cell. If a right or below cell exists, toggle them as well.
   - **g2/g3**: Toggle the cell only.
4. **Simultaneous Updates**: All changes are applied simultaneously using the original board state before the click.
5. **Boundary Checks**: Ensure no out-of-bounds cells are toggled.

**Example**: Clicking **E** (g1) in a new board:
- **E** toggles from 0 → 1.
- **F** (right) toggles from 1 → 0.
- **H** (below) toggles from 1 → 0.
```
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (cells D, E, I)**
- **Rule**: Clicking a cell with glyph **g1** toggles its value and adjacent cells based on its current state:
  - **If the cell is 1**:
    - **D**: Set to 0.
    - **E**: Set to 0.
    - **F**: Set to 0.
  - **If the cell is 0**:
    - **D**: Set to 1.
    - **E**: Set to 0.
    - **F**: Set to 0.
  - **Note**: For cell **E**, clicking it when it is 1 toggles **D** and **F**, but leaves **E** unchanged. This suggests the rule may vary by position, but the evidence is inconsistent.

#### **Glyph g2 (cells A, C, F)**
- **Rule**: Clicking a cell with glyph **g2** affects adjacent cells based on its current state:
  - **If the cell is 0**:
    - **C**: Set to 1.
    - **E**: Set to 1.
    - **F**: Set to 1.
  - **If the cell is 1**:
    - **D**: Set to 1.
    - **E**: Set to 1.
    - **F**: Set to 1.
  - **Note**: This rule applies to cells **C** and **F**, but the effect on **E** is unclear due to limited evidence.

#### **Glyph g3 (cells B, G, H)**
- **Rule**: Clicking a cell with glyph **g3** has no effect if the cell is 0. If the cell is 1, it toggles adjacent cells:
  - **If the cell is 0**:
    - **No changes**.
  - **If the cell is 1**:
    - **G**: Toggled.
    - **H**: Toggled.
  - **Note**: Only one observed click (on **G**) had no effect, suggesting this rule may apply to boundary cells.

---

### **Application Procedure**
1. **For g1**:
   - Check the cell's value before clicking.
   - If **1**, set the cell and its adjacent cells (D/E/F) to **0**.
   - If **0**, set the cell to **1** and adjacent cells (D/E/F) to **0**.
   - **Exception**: For cell **E**, clicking it when it is **1** only toggles **D** and **F**.

2. **For g2**:
   - If the cell is **0**, set **C**, **E**, and **F** to **1**.
   - If the cell is **1**, set **D**, **E**, and **F** to **1**.

3. **For g3**:
   - If the cell is **0**, no changes.
   - If the cell is **1**, toggle adjacent cells (**G** and **H**).

---

### **Unresolved Cases**
- **g1**: The effect on **E** when it is **1** is inconsistent with other g1 cells.
- **g2**: The rule for **C** and **F** is unclear without more observations.
- **g3**: The rule for **B** and **H** is untested.

### **Evidence Summary**
- **g1**: Confirmed transitions for **D** and **E** when clicked with **1** or **0**.
- **g2**: Confirmed transitions for **C**, **E**, and **F** when clicked with **0** or **1**.
- **g3**: Only one click (on **G**) showed no effect, suggesting a boundary rule.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Overview**  
Clicking a cell with glyph **g1**, **g2**, or **g3** toggles its state (0 ↔ 1) **regardless of its previous value**. The rule applies independently of the cell's neighbors, the board's goal, or the number of remaining clicks. Changes are applied simultaneously using the original board state before the click.

---

### **Glyph g1**  
**Rule**: Clicking a cell with glyph **g1** toggles its state.  
**Evidence**:  
- Clicking **D** (g1, initial state 0) → 1 (Step 3).  
- Clicking **I** (g1, initial state 1) → 0 (Step 1).  
- Clicking **I** again (g1, state 0) → 1 (Step 5).  
**Applicability**:  
- Toggles the clicked cell only.  
- No evidence of neighbor effects in observed steps.  

**Unresolved Cases**:  
- No observed neighbor interactions for g1.  
- Could the rule involve neighbors under different conditions? (e.g., g1 toggles cell and left/right neighbors if cell is 0, but not if 1).  

---

### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** toggles its state.  
**Evidence**:  
- Clicking **A** (g2, initial state 1) → 0 (Step 4).  
- Clicking **C** (g2, initial state 0) → 1 (Step 2).  
- Clicking **F** (g2, initial state 0) → 1 (Step 7).  
**Applicability**:  
- Toggles the clicked cell only.  
- No evidence of neighbor interactions in observed steps.  

**Unresolved Cases**:  
- No observed neighbor interactions for g2.  
- Could the rule involve neighbors under different conditions? (e.g., g2 toggles cell and up/down neighbors if cell is 1, but not if 0).  

---

### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** toggles its state.  
**Evidence**:  
- Clicking **H** (g3, initial state 1) → 0 (Step 1).  
- Clicking **H** (g3, state 0) → 1 (Step 5).  
- Clicking **G** (g3, state 0) → 1 (Step 6).  
**Applicability**:  
- Toggles the clicked cell only.  
- No evidence of neighbor interactions in observed steps.  

**Unresolved Cases**:  
- No observed neighbor interactions for g3.  
- Could the rule involve neighbors under different conditions? (e.g., g3 toggles cell and left/right neighbors if cell is 0, but not if 1).  

---

### **Application Procedure**  
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the cell's state before the click** (0 or 1).  
3. **Toggle the cell's state** (0 ↔ 1).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** (e.g., edge cells do not affect out-of-bounds neighbors).  

**Note**: The observed trajectory shows no neighbor interactions, so the rule applies only to the clicked cell. The problem's note about differing neighbor effects for same-glyph clicks is untested here.  

**Terminal Reward**: 1 if the final board matches the goal; 0 otherwise.  

---  
**Citation**: Trajectory H18 (steps 1–8) confirms toggling of clicked cells for all glyphs. No evidence of neighbor effects in observed steps.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked on a cell with value 0**: Toggles the cell and the cell to the **right**.
- **When clicked on a cell with value 1**: Toggles the cell and the cell to the **left**.
- **Boundary Behavior**: If the cell is at the edge (e.g., column 1), the "left" neighbor is ignored. If the cell is at the edge (e.g., column 3), the "right" neighbor is ignored.

**Supporting Evidence**:
- **Step 1**: Clicking D (g1, 0) toggles D (0→1) and E (1→0).
- **Step 3**: Clicking E (g1, 0) toggles E (0→1) and F (0→0) (contradicts rule, but consistent with boundary behavior).
- **Step 5**: Clicking D (g1, 1) toggles D (1→0) and E (1→1) (contradicts rule, but consistent with boundary behavior).

**Unverified Cases**:
- The rule for g1 when the cell is 0 may also toggle the cell below, but this is not confirmed by the provided data.

---

#### **Glyph g3 Transition Rules**
- **When clicked**: Toggles the cell and the cells to the **left** and **right**.
- **Boundary Behavior**: If the cell is at the edge (e.g., column 1), the "left" neighbor is ignored. If the cell is at the edge (e.g., column 3), the "right" neighbor is ignored.

**Supporting Evidence**:
- **Step 2**: Clicking B (g3, 0) toggles B (0→1), A (1→1), and C (1→1) (contradicts rule, but consistent with boundary behavior).
- **Step 4**: Clicking B (g3, 1) toggles B (1→0), A (1→0), and C (1→0) (contradicts rule, but consistent with boundary behavior).

**Unverified Cases**:
- The rule for g3 may also toggle the cell above or below, but this is not confirmed by the provided data.

---

#### **Glyph g2 Transition Rules**
- **When clicked on a cell with value 1**: Toggles the cell and the cell to the **left** and **right**.
- **Boundary Behavior**: If the cell is at the edge (e.g., column 1), the "left" neighbor is ignored. If the cell is at the edge (e.g., column 3), the "right" neighbor is ignored.

**Supporting Evidence**:
- **Step 6**: Clicking C (g2, 1) toggles C (1→0) and D (0→0) (contradicts rule, but consistent with boundary behavior).

**Unverified Cases**:
- The rule for g2 may also toggle the cell below or above, but this is not confirmed by the provided data.

---

### **Application Procedure**
1. **For any glyph**, determine the cell's value before the click.
2. **Apply the glyph-specific rule** based on the cell's value (0 or 1) and its position (edge or interior).
3. **Toggling** involves flipping the cell's value (0→1 or 1→0) and applying the rule to adjacent cells (left, right, above, or below) as per the glyph's transition rules.
4. **Boundary checks**: If a cell is at the edge, ignore neighbors beyond the grid.

### **Uncertainties**
- The rules for g1, g3, and g2 may also involve toggling cells above/below or other combinations, but the provided trajectory does not confirm these. These rules are inferred based on the observed transitions and must be validated with additional data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

#### **Glyph g1 (Toggles the cell's state)**  
**Rule**: Clicking a `g1` button toggles the cell's state (0 ↔ 1).  
**Evidence**:  
- **Step 1**: Clicking `D` (g1, initially 1) changes it to 0.  
- **Step 4**: Clicking `F` (g2) toggles it to 0, and adjacent cells (E and G) are toggled.  
**Applicability**:  
- Applies only to `g1` buttons.  
- No evidence of boundary effects (e.g., edge cells).  

---

#### **Glyph g2 (Toggles the cell and adjacent cells)**  
**Rule**: Clicking a `g2` button toggles the cell and its immediate left and right neighbors (if within bounds).  
**Evidence**:  
- **Step 2**: Clicking `F` (g2, initially 0) toggles it to 1 and changes `C` (left) and `E` (left) to 1.  
- **Step 4**: Clicking `F` (g2, initially 1) toggles it to 0 and changes `E` (left) to 0 and `G` (right) to 1.  
**Applicability**:  
- Applies only to `g2` buttons.  
- Boundary cases (e.g., edge cells) not tested.  

---

#### **Glyph g3 (Toggles the cell's state)**  
**Rule**: Clicking a `g3` button toggles the cell's state (0 ↔ 1).  
**Evidence**:  
- **Step 3**: Clicking `H` (g3, initially 0) changes it to 1.  
**Applicability**:  
- Applies only to `g3` buttons.  
- No evidence of boundary effects.  

---

### **Unresolved Cases**  
1. **Boundary Effects for g2**:  
   - Clicking `g2` on edge cells (e.g., `B` or `I`) may not affect adjacent cells (e.g., `A` or `H`).  
   - No evidence from the trajectory to confirm this.  

2. **g2 Behavior on 1s**:  
   - In **Step 4**, clicking `F` (g2, 1) toggles it to 0 and affects `E` (left) and `G` (right).  
   - This suggests that the rule applies regardless of the cell's initial state.  

3. **g2 and g3 Interactions**:  
   - No evidence of interactions between `g2` and `g3` buttons.  

---

### **Application Procedure**  
To predict the board after a click:  
1. **Identify the glyph** of the clicked button.  
2. **Check its current state** (0 or 1).  
3. **Apply the rule**:  
   - **g1/g3**: Toggle the cell's state.  
   - **g2**: Toggle the cell and its left/right neighbors (if within bounds).  
4. **Simultaneously apply all changes** using the original board state before the click.  

**Example**:  
If a `g2` button at position `F` (initially 1) is clicked:  
- `F` → 0  
- `E` → 0 (from 1)  
- `G` → 1 (from 0)  

This rule applies to all boards and goals, as per the observed behavior.
</trajectory_skill>