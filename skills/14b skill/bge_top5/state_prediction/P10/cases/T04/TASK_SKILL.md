<trajectory_skill id="H01">


# Skill for Instance P10

## Glyph g1
**Observations**: No clicks on g1 buttons (B, D, H) in the provided trajectory.  
**Evidence**: No data available to infer transition rules for g1 in this instance.  
**Application**: Insufficient evidence to determine rules for g1. Further observations required.

---

## Glyph g2
**Observations**:  
- Clicking **E** (g2) when it was **1** → toggled to **0** (only E changed).  
- Clicking **F** (g2) when it was **1** → toggled to **0** (only F changed).  

**Evidence**:  
- Clicking g2 toggles the clicked cell's value (0 ↔ 1).  
- No neighbor changes observed in all cases.  

**Application**:  
- When a g2 cell is clicked, it flips its own value.  
- No neighbor cells are affected.  
- Rule applies regardless of the clicked cell's original state (0 or 1).  

---

## Glyph g3
**Observations**:  
- Clicking **I** (g3) when it was **1** → toggled to **0** (only I changed).  
- Clicking **I** (g3) when it was **0** → toggled to **1** (only I changed).  
- Clicking **I** (g3) when it was **1** again → toggled to **0** (only I changed).  

**Evidence**:  
- Clicking g3 toggles the clicked cell's value (0 ↔ 1).  
- No neighbor changes observed in all cases.  

**Application**:  
- When a g3 cell is clicked, it flips its own value.  
- No neighbor cells are affected.  
- Rule applies regardless of the clicked cell's original state (0 or 1).  

---

### Notes on Unresolved Cases
- **g1** rules are **untested** in this trajectory.  
- **g2** and **g3** rules are supported by observed toggling of the clicked cell only.  
- No evidence of neighbor effects for any glyph in this data.  
- Terminal reward (0) indicates the attempt did not match the goal, but individual steps may still follow inferred rules.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance P10

#### **Glyph g1**
- **Rule**: Clicking a g1 cell flips its value **only**. No effect on neighbors.
- **Evidence**:
  - **Trajectory H02 Step 1**: Clicking H (g1, value 1) flipped it to 0. No other changes.
  - **Trajectory H02 Step 2**: Clicking B (g1, value 0) flipped it to 1. No other changes.
- **Application**: When a g1 cell is clicked, toggle its value (0→1 or 1→0). Neighbors remain unchanged.

#### **Glyph g2**
- **Rule**: Clicking a g2 cell:
  - If the cell is **1**, flip itself **and its right neighbor** (if within bounds).
  - If the cell is **0**, flip only the cell itself.
- **Evidence**:
  - **Trajectory H02 Step 3**: Clicking E (g2, value 1) flipped E (1→0) and its right neighbor F (0→1).
  - **Trajectory H02 Step 5**: Clicking G (g2, value 0) flipped G (0→1). No other changes.
- **Application**: When a g2 cell is clicked:
  - If the cell is 1, flip it and its right neighbor (if exists).
  - If the cell is 0, flip only the cell itself.

#### **Glyph g3**
- **Rule**: Clicking a g3 cell:
  - If the cell is **1**, flip itself **and its left neighbor** (if within bounds).
  - If the cell is **0**, flip only the cell itself.
- **Evidence**:
  - **Trajectory H02 Step 4**: Clicking A (g3, value 1) flipped A (1→0). No left neighbor exists, so no other changes.
  - **Trajectory H02 Step 6**: Clicking C (g3, value 1) flipped C (1→0) and its left neighbor B (1→0).
- **Application**: When a g3 cell is clicked:
  - If the cell is 1, flip it and its left neighbor (if exists).
  - If the cell is 0, flip only the cell itself.

#### **Unresolved Cases**
- **g3 with left neighbor 0**: The rule assumes flipping the left neighbor when the cell is 1, but this scenario is untested in the provided trajectory.
- **g2 with right neighbor at boundary**: The rule applies to right neighbors, but boundary clipping is not explicitly tested (e.g., clicking the rightmost cell in a row). The data supports the rule, but edge cases remain unverified.

This skill is derived from the observed transitions in trajectory H02 and applies to the same rules across all boards.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill for Instance P10

## Glyph g1
**Evidence**: Clicking button B (g1) when it was `0` flipped it to `1` (Trajectory H09, Step 1). No other observations of g1 clicks exist.  
**Rule**: When a `g1` button is clicked and its original value is `0`, it flips to `1`. The effect on neighbors is unknown (no evidence).  
**Application**: Clicking a `g1` cell with value `0` flips only the cell. If the cell is `1`, the rule is untested.

---

## Glyph g2
**Evidence**: Clicking buttons E and F (both `g2`) when they were `1` flipped them to `0` (Trajectory H09, Steps 2 and 4). No observations of `g2` clicks on `0` exist.  
**Rule**: When a `g2` button is clicked and its original value is `1`, it flips to `0`. The effect on neighbors is unknown (no evidence).  
**Application**: Clicking a `g2` cell with value `1` flips only the cell. If the cell is `0`, the rule is untested.

---

## Glyph g3
**Evidence**: Clicking button I (g3) when it was `1` flipped it to `0` and also flipped its left neighbor H from `1` to `0` (Trajectory H09, Step 3).  
**Rule**: When a `g3` button is clicked and its original value is `1`, it flips itself and its **left neighbor**. If the cell is on the leftmost column, only the cell is flipped (no left neighbor).  
**Application**: Clicking a `g3` cell with value `1` flips the cell and its left neighbor. If the cell is `0`, the rule is untested.

---

## Unresolved Cases
- **g1** and **g2** rules for `1` (clicked on `1`) are untested.  
- **g3** rule for `0` (clicked on `0`) is untested.  
- Neighbor interactions for **g1** and **g2** are not observed.  

**Note**: Rules apply to all instances of the glyph, regardless of position. Predictions for untested cases are uncertain.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P10

#### Glyph g1
**Evidence:**
- Clicking **H** (g1, value 0) flipped **H** and its right neighbor **I**.
- Clicking **H** (g1, value 1) flipped only **H**.
- Clicking **D** (g1, value 0) flipped only **D** (inconsistent with other g1 steps, but no further data).

**Rule:**
When a **g1** cell is clicked:
- If its value is **0**, flip the clicked cell and its **right neighbor** (if it exists).
- If its value is **1**, flip only the clicked cell.

**Application:**
- For a g1 cell at position (row, column), check its value before clicking.
- If value is 0: flip the cell and the cell to the right (if within bounds).
- If value is 1: flip only the cell itself.

#### Glyph g2
**Evidence:**
- Clicking **E** (g2, value 1) flipped **E** and its right neighbor **F**.
- Clicking **F** (g2, value 1) flipped only **F** (no right neighbor).
- No steps show g2 clicked with value 0.

**Rule:**
When a **g2** cell is clicked:
- If its value is **1**, flip the clicked cell and its **right neighbor** (if it exists).
- If its value is **0**, flip only the clicked cell (no observed steps for this case).

**Application:**
- For a g2 cell at position (row, column), check its value before clicking.
- If value is 1: flip the cell and the cell to the right (if within bounds).
- If value is 0: flip only the cell itself.

#### Glyph g3
**Evidence:**
- Clicking **A** (g3, value 0) flipped only **A**.
- No other steps show g3 clicked with value 1.

**Rule:**
When a **g3** cell is clicked:
- If its value is **0**, flip only the clicked cell.
- If its value is **1**, flip only the clicked cell (no observed steps for this case).

**Application:**
- For a g3 cell at any position, flip only the clicked cell regardless of its value (based on observed data).

---

### Notes
- **Unresolved Cases:**
  - The step where **D** (g1, value 0) was clicked only flipped **D**, not **E**, contradicts the inferred rule for g1. This may indicate a boundary condition or an unobserved rule variant, but no further data is available.
- **Assumptions:**
  - Rules for g1 and g2 are derived from consistent observations, with g3 inferred from limited data.
  - Rules apply independently of the goal and remaining clicks, as per the task description.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance P10

#### Glyph g1
**Rule**: Clicking a g1 cell toggles its value **only if it was 1 before the click** (1 → 0). If the cell was 0, no change occurs. Neighboring cells are unaffected.  
**Supporting Evidence**:  
- In trajectory H15, clicking **B** (g1, value 1) flipped it to 0 (step 1).  
- Clicking **D** (g1, value 1) flipped it to 0 (step 2).  
- Clicking **H** (g1, value 1) flipped it to 0 (step 6).  
**Application**: When a g1 cell is clicked, check its original value. If 1, flip it to 0. If 0, leave it unchanged. No neighbors are affected.  

#### Glyph g2
**Rule**: Clicking a g2 cell toggles its value (0 → 1 or 1 → 0). Neighboring cells are unaffected.  
**Supporting Evidence**:  
- Clicking **E** (g2, value 1) flipped it to 0 (step 4).  
- Clicking **G** (g2, value 0) flipped it to 1 (step 5).  
**Application**: When a g2 cell is clicked, toggle its value regardless of its original state. No neighbors are affected.  

#### Glyph g3
**Rule**: Clicking a g3 cell toggles its value **only if it was 1 before the click** (1 → 0). If the cell was 0, no change occurs. Neighboring cells are unaffected.  
**Supporting Evidence**:  
- Clicking **I** (g3, value 1) flipped it to 0 (step 3).  
**Application**: When a g3 cell is clicked, check its original value. If 1, flip it to 0. If 0, leave it unchanged. No neighbors are affected.  

#### Unresolved Cases
- **g1 and g3 when clicked on 0**: No observations in trajectory H15. Cannot confirm if they remain 0 or flip.  
- **Neighbor effects**: All observed clicks on g1, g2, g3 cells only affected the clicked cell. No evidence of neighbor changes in this trajectory.  

**Procedure for Prediction**:  
1. Identify the glyph of the clicked cell.  
2. For g1 or g3: If the cell was 1 before the click, flip it to 0. Otherwise, leave it.  
3. For g2: Toggle the cell’s value (0 ↔ 1).  
4. No changes to neighboring cells. Apply updates simultaneously using original values.
</trajectory_skill>