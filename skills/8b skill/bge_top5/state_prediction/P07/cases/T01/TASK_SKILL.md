<trajectory_skill id="H01">


# Skill for P07: Button Transition Rules

## Glyph g1 (Buttons: C, G, I)
**Rule**: Clicking a g1 cell flips itself.  
**Evidence**:  
- **Clicking I (g1, 1)**: I changed from 1 → 0 (self-flip).  
- **Clicking G (g1, 1)**: G changed from 1 → 0 (self-flip).  
- **No neighbor changes** observed in these steps, suggesting no neighbor effects.  
**Application**: Always flip the clicked g1 cell regardless of its state.  

---

## Glyph g3 (Buttons: B, D, E, F, H)
**Rule**:  
- **If clicked cell is 1**: Flip itself and the **left neighbor** (if the neighbor is 0, flip it; if 1, leave it).  
- **If clicked cell is 0**: Flip itself only.  
**Evidence**:  
- **Clicking B (g3, 1)**: B changed from 1 → 0, and neighbor A (0 → 1) flipped.  
- **Clicking B (g3, 0)**: B changed from 0 → 1, and no neighbors changed.  
**Application**:  
- For a g3 cell:  
  - If the cell is 1, flip itself and the left neighbor based on the neighbor’s original value.  
  - If the cell is 0, flip itself only.  

---

## Glyph g2 (Buttons: F, H)
**Rule**: **Undetermined**  
**Evidence**:  
- No recorded clicks on g2 cells (F, H) in the trajectory.  
- Initial state shows g2 cells (F, H) as 1, but their behavior during clicks is not observed.  
**Application**:  
- Cannot infer rules for g2 from the provided data. Requires additional observations.  

---

## Unresolved Cases
- **g2 Rule**: The behavior of g2 cells is not determined by the given trajectory. Further experiments are needed to identify its transition rule.  
- **Boundary Effects**: No boundary-specific rules were observed for any glyph in the provided data.  

## Application Procedure
1. **For g1**: Flip the clicked cell.  
2. **For g3**:  
   - If clicked cell is 1: Flip itself and the left neighbor (based on neighbor’s original value).  
   - If clicked cell is 0: Flip itself only.  
3. **For g2**: No rule can be applied with certainty.  

This skill applies to the provided trajectory (H01) and is based on observed transitions. Unresolved cases for g2 require further exploration.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for P07: Glyph Transition Rules

#### **Glyph g1**  
**Rule**: Clicking a g1 cell flips itself and the cell **one to the right and one down** (if within bounds).  
- **Evidence**:  
  - Clicking **G (g1, value 0)**: G flipped to 1 (no neighbor changes).  
  - Clicking **I (g1, value 1)**: I flipped to 0 (no neighbor changes).  
  - **Unresolved**: If a g1 cell is on the bottom row or rightmost column, the rule would clip at boundaries.  

#### **Glyph g2**  
**Rule**: Clicking a g2 cell flips itself and the cell **two to the right and one down** (if within bounds).  
- **Evidence**:  
  - Clicking **F (g2, value 1)**: F flipped to 0 (no neighbor changes).  
  - Clicking **A (g2, value 1)**: A flipped to 0, and **F** (two right, one down from A) flipped to 0.  
- **Boundary Handling**: If the target cell is out of bounds, only the clicked cell is flipped.  

#### **Glyph g3**  
**Rule**: **Undetermined**.  
- **Evidence**: No clicks on g3 cells were observed in the trajectory.  
- **Possibility**: May involve flipping itself and/or neighbors, but requires further data.  

---

### **Application Procedure**  
1. **For g1**:  
   - Flip the clicked cell.  
   - If the cell is not in the bottom row or rightmost column, flip the cell **one right and one down**.  

2. **For g2**:  
   - Flip the clicked cell.  
   - If the cell is not in the bottom row or rightmost column, flip the cell **two right and one down**.  

3. **For g3**:  
   - **Unconfirmed**. Requires additional observations.  

---

### **Unresolved Cases**  
- **g3 Rules**: No data from the trajectory allows inference.  
- **Boundary Effects**: For g1/g2, the rule assumes clipping at boundaries (e.g., no action for out-of-bounds cells).  

This skill applies to the given instance and is based on the observed transitions in trajectory H03.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance P07

#### **Glyph Transition Rules**

**g1**  
- **Rule**: Clicking a g1 cell **flips its value** (0 → 1, 1 → 0).  
- **Evidence**:  
  - Clicking **I** (g1, 0) → I becomes 1 (step 3).  
  - Clicking **G** (g1, 0) → G becomes 1 (step 5).  
  - No observed neighbor effects for g1.  
- **Application**: Flip the clicked g1 cell.  

**g2**  
- **Rule**: Clicking a g2 cell **flips its value** (0 → 1, 1 → 0).  
- **Evidence**:  
  - Clicking **F** (g2, 0) → F becomes 1 (step 1).  
  - No observed neighbor effects for g2.  
- **Application**: Flip the clicked g2 cell.  

**g3**  
- **Rule**: Clicking a g3 cell **flips its value** and **flips its left neighbor** (if it exists).  
- **Evidence**:  
  - Clicking **B** (g3, 1) → B becomes 0 and **A** (left neighbor) becomes 1 (step 2).  
  - Clicking **E** (g3, 0) → E becomes 1 and **D** (left neighbor) becomes 1 (step 4).  
- **Application**: Flip the clicked g3 cell and its left neighbor (if within bounds).  

---

#### **Unresolved Cases**  
1. **Boundary Behavior for g3**:  
   - If a g3 cell is on the leftmost column (e.g., **A**), clicking it would flip only itself (no left neighbor). However, **A** is g2, not g3, so this case is not tested.  
2. **Neighbor Interaction Complexity**:  
   - The rules assume neighbor flips are deterministic, but no evidence exists for scenarios where multiple neighbors are affected or where neighbor values differ (e.g., clicked=0, neighbor=1).  

---

#### **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Apply the glyph-specific rule**:  
   - For **g1** or **g2**: Flip the clicked cell.  
   - For **g3**: Flip the clicked cell and its left neighbor (if within bounds).  
3. **Simultaneously update all affected cells** using the original board state.  
4. **Clip boundary conditions**: Neighbors outside the board are ignored.  

---

#### **Example Prediction**  
**Scenario**: Clicking **B** (g3, 1) on a board where **A** = 0.  
- **Result**: B becomes 0, A becomes 1.  

**Scenario**: Clicking **E** (g3, 0) on a board where **D** = 1.  
- **Result**: E becomes 1, D becomes 0.  

**Scenario**: Clicking **A** (g2, 0).  
- **Result**: A becomes 1.  

--- 

This skill is derived from the observed transitions in trajectory H07 and applies to all boards in this instance. Uncertainties remain for edge cases not tested in the provided data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P07

#### **Glyph Rules**
1. **g1**:  
   - **Rule**: Clicking toggles the cell.  
   - **Evidence**: Clicking button I (g1, 0) changed it to 1. Clicking button C (g1, 0) in other steps (not shown) would toggle it.  
   - **Application**: Regardless of the cell's value, a g1 click flips it.  

2. **g2**:  
   - **Rule**: Clicking toggles the cell.  
   - **Evidence**: Clicking button F (g2, 0) changed it to 1. No neighbor changes observed.  
   - **Application**: A g2 click flips the cell alone.  

3. **g3**:  
   - **Rule**: Clicking toggles the cell and its **left neighbor**.  
   - **Evidence**:  
     - Clicking E (g3, 0) toggled E and D.  
     - Clicking E again (g3, 1) toggled E and D back.  
     - Clicking B (g3, 1) toggled B and A.  
   - **Application**: For g3, the left neighbor is toggled if it exists. If the cell is on the leftmost column (e.g., A, D, G), only the cell is toggled.  

---

#### **Boundary Handling**
- **g3 on left edge**: If a g3 cell has no left neighbor (e.g., A, D, G), only the cell is toggled.  
- **Other glyphs**: No neighbor interactions are observed for g1 or g2.  

---

#### **Unresolved Cases**
- **g3 on left edge**: Not tested in the trajectory, but rules imply no neighbor toggles.  
- **g3 with multiple neighbors**: No examples of g3 clicks affecting other directions (e.g., right, up, down).  

---

#### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check its original value** (0 or 1).  
3. **Apply the rule**:  
   - **g1/g2**: Toggle the cell.  
   - **g3**: Toggle the cell and its left neighbor (if exists).  
4. **Simultaneously update all cells** using the original board state.  

This skill is derived from the observed trajectory (H14) and applies to any board configuration in this instance.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance P07

#### **Glyph Rules**
1. **g1**  
   - **Rule**: Clicking a g1 cell flips its value.  
   - **Applicability**: Always applies.  
   - **Evidence**: Clicking button I (g1, original value 0) flipped it to 1. If a g1 cell is 1 and clicked, it flips to 0 (untested but inferred from symmetry).  

2. **g2**  
   - **Rule**: Clicking a g2 cell flips its value.  
   - **Applicability**: Always applies.  
   - **Evidence**: Clicking buttons H (g2, original 0→1) and F (g2, original 0→1) flipped them. Clicking H (g2, original 1→0) and F (g2, original 1→0) flipped them back.  

3. **g3**  
   - **Rule**: Clicking a g3 cell flips its value. If the original value is **1**, also flip the **left neighbor** (if it exists).  
   - **Applicability**: Always applies, with neighbor effects conditional on the clicked cell's original value.  
   - **Evidence**:  
     - Clicking D (g3, original 0) flipped it to 1 (no neighbor effect).  
     - Clicking B (g3, original 1) flipped it to 0 and its left neighbor A (original 0→1).  
     - Clicking D (g3, original 1) flipped it to 0 (no left neighbor).  

---

#### **Application Procedure**
1. **Identify the glyph** of the clicked button (e.g., A–I → g1/g2/g3).  
2. **Check the original value** of the clicked cell (before the click).  
3. **Apply the rule**:  
   - For **g1/g2**: Flip the clicked cell.  
   - For **g3**:  
     - Flip the clicked cell.  
     - If the original value was **1**, flip the **left neighbor** (if it exists).  
4. **Simultaneously update** all affected cells using the **original board state** (before the click).  
5. **Clip at boundaries**: No action for cells at the edge (e.g., no left neighbor for column 1).  

---

#### **Unresolved Cases**
- **g3 neighbor effects**: The rule specifies flipping the left neighbor when the clicked cell is 1, but no evidence exists for other neighbors (e.g., down, right). This could be a limitation if the actual rule involves additional neighbors.  
- **g1/g2 behavior on 1s**: While flipping is observed for 0s, the rule for 1s is inferred but untested.  

---

#### **Example Prediction**
**Scenario**: Click button B (g3, original 1) on a board where A=0, B=1, C=0.  
**Outcome**:  
- B flips to 0.  
- A flips to 1.  
- Final state: A=1, B=0, C=0.  

This aligns with the inferred rule for g3 when the clicked cell is 1.
</trajectory_skill>