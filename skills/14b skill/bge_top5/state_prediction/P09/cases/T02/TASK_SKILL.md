<trajectory_skill id="H02">


# Skill for Instance P09

## Glyph g1
**Evidence:**  
- Clicking D (g1) when it was 1 flipped D, E (right), and G (down).  
- Clicking D (g1) when it was 0 flipped D and E (right), but not G (down).  
- Clicking I (g1) when it was 1 flipped only I (no right/down neighbors).  

**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **1**, flip the clicked cell and its **right** and **down** neighbors (clip at boundaries).  
- If the cell is **0**, flip the clicked cell and its **right** neighbor only.  

**Application:**  
For any g1 cell, check its original value. Apply the corresponding flip to itself and specified neighbors using the original board state.  

---

## Glyph g3  
**Evidence:**  
- Clicking B (g3) when it was 1 flipped B and its **down** neighbor E.  
- Clicking B (g3) when it was 0 flipped B and its **down** neighbor E.  

**Rule:**  
When a **g3** cell is clicked, **always** flip the clicked cell and its **down** neighbor (clip at boundaries), regardless of the cell’s original value (0 or 1).  

**Application:**  
For any g3 cell, flip the clicked cell and its **down** neighbor using the original board state.  

---

## Glyph g2  
**Observations:**  
No clicks on g2 cells (A, C, F, H) were recorded in the provided trajectory.  

**Conclusion:**  
**No evidence** is available to determine the transition rules for **g2** in this instance.  

**Application:**  
Cannot be determined from the given data. Further observations are required.  

---

### Summary  
- **g1** and **g3** rules are supported by the trajectory.  
- **g2** rules are **undetermined** due to lack of data.  
- Always apply rules using the **original board state** and **clip at boundaries**.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P09

#### Glyph g1
**Evidence:**  
- Clicked on E (g1) when its original value was 0. The clicked cell (E) flipped from 0→1, and the right neighbor (F) flipped from 1→0.  
- **Rule:** When a g1 cell is clicked and its original value is 0, it flips the clicked cell and its right neighbor.  
- **Uncertainty:** No observations for g1 clicked on 1. The rule for 1 is unresolved.  

#### Glyph g2
**Evidence:**  
- Clicked on C (g2) when its original value was 0. The clicked cell (C) flipped from 0→1, and the left neighbor (B) flipped from 0→1.  
- **Rule:** When a g2 cell is clicked and its original value is 0, it flips the clicked cell and its left neighbor.  
- **Uncertainty:** No observations for g2 clicked on 1. The rule for 1 is unresolved.  

#### Glyph g3
**Evidence:**  
- Clicked on B (g3) when its original value was 1. The clicked cell (B) flipped from 1→0.  
- Clicked on H (g3) when its original value was 0. The clicked cell (H) flipped from 0→1.  
- **Rule:** When a g3 cell is clicked, it always flips the clicked cell, regardless of its original value.  
- **Uncertainty:** No evidence of neighbors being affected. The rule applies only to the clicked cell.  

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** based on the glyph and original value:  
   - **g1 (0):** Flip the clicked cell and its right neighbor.  
   - **g2 (0):** Flip the clicked cell and its left neighbor.  
   - **g3 (any):** Flip the clicked cell only.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1, no right neighbor for column 3).  
5. **Update all cells simultaneously** using the original board state.  

**Note:** Rules for g1 and g2 when clicked on 1 are untested and unresolved.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance P09

#### Glyph g1
**Evidence**:  
- Clicking **E** (g1) on value **0** flipped only the cell **E** (step 1).  
- Clicking **D** (g1) on value **1** flipped **D** and its right neighbor **E** (step 3).  
- Clicking **D** (g1) on value **0** flipped only **D** (step 4).  

**Rule**:  
When a **g1** cell is clicked:  
- If the cell was **0**, flip only the cell itself.  
- If the cell was **1**, flip the cell and its **right neighbor** (if within bounds).  

**Application**:  
For any **g1** cell, check its value before the click. If **0**, flip only the cell. If **1**, flip the cell and its right neighbor (if it exists).  

---

#### Glyph g2
**Evidence**:  
- Clicking **A** (g2) on value **0** flipped only **A** (step 2).  
- Clicking **F** (g2) on value **0** flipped **F** and its **left neighbor** **E** (step 5).  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell was **0**, flip the cell and its **left neighbor** (if within bounds).  

**Application**:  
For any **g2** cell, check its value before the click. If **0**, flip the cell and its left neighbor (if it exists).  

---

#### Glyph g3  
**Evidence**:  
No clicks on **g3** (buttons **B**, **G**, **H**) were recorded in the trajectory.  

**Rule**:  
**Unresolved**. No observations in the provided trajectory determine the behavior of **g3**. Further data is required to infer its rules.  

---

### Summary  
The rules for **g1** and **g2** are supported by the trajectory, while **g3** remains undetermined. Apply the rules for **g1** and **g2** as described, and note that **g3** behavior is unknown in this context.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P09

## Glyph g1 Rules
**Evidence**:  
- **Clicking g1 on 0**:  
  - *Step 2*: Clicking E (g1) on 0 flipped E to 1 and set right (F) and down (H) neighbors to 0 if they were 1.  
  - *Step 8*: Clicking E (g1) on 0 flipped E to 1 and set down (H) neighbor to 0 if it was 1 (right neighbor F was 0, unchanged).  
  - **Rule**: When a g1 cell is 0, flipping it to 1 and setting **right** and **down** neighbors to 0 if they were 1.  

- **Clicking g1 on 1**:  
  - No observations in this trajectory (no g1 cell was 1 and clicked).  

**Application**:  
- For a g1 cell:  
  - If the cell is 0 before the click, flip it to 1 and set right/down neighbors to 0 if they were 1.  
  - If the cell is 1 before the click (untested), apply the inverse rule (flip to 0 and set right/down neighbors to 1 if they were 0).  

---

## Glyph g2 Rules  
**Evidence**:  
- **Clicking g2 on 0**:  
  - *Step 5*: Clicking C (g2) on 0 flipped it to 1.  
- **Clicking g2 on 1**:  
  - *Step 1*: Clicking A (g2) on 1 flipped it to 0.  

**Rule**:  
- g2 cells **always flip** (0→1 or 1→0) when clicked. **No effect on neighbors**.  

**Application**:  
- Clicking any g2 cell toggles its value (0↔1) without affecting adjacent cells.  

---

## Glyph g3 Rules  
**Evidence**:  
- **Clicking g3 on 0**:  
  - *Step 7*: Clicking H (g3) on 0 flipped it to 1.  
- **Clicking g3 on 1**:  
  - *Step 6*: Clicking G (g3) on 1 flipped it to 0.  

**Rule**:  
- g3 cells **always flip** (0→1 or 1→0) when clicked. **No effect on neighbors**.  

**Application**:  
- Clicking any g3 cell toggles its value (0↔1) without affecting adjacent cells.  

---

## Unresolved Cases  
- **g1 on 1**: No observations in this trajectory. Cannot confirm if the rule is symmetric (flip and set neighbors to 1 if they were 0).  
- **Boundary behavior for g1**: The rule assumes right/down neighbors exist; at board edges, only applicable neighbors are affected (e.g., corner cells only affect one neighbor).  

**Note**: The step 4 discrepancy (clicking E on 0 had no visible effect) may indicate an error in the data or unobserved rule conditions. The derived rules are supported by the majority of observations.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for Instance P09

## Glyph g1
**Rule:** Clicking a cell with glyph g1 flips only the clicked cell itself.  
**Evidence:**  
- Step 1: Clicking D (g1, value 1) flipped D from 1 to 0. No other cells changed.  
- No data for g1 clicked on 0 (uncertainty remains).  

**Application:**  
When clicking a g1 cell, flip its value (0 ↔ 1) and leave all neighbors unchanged.  

---

## Glyph g2  
**Rule:** Clicking a cell with glyph g2 flips the clicked cell and its **up** and **left** neighbors.  
**Evidence:**  
- Step 2: Clicking F (g2, value 0) flipped F (0→1), C (0→1), and E (0→1).  
- Step 4: Clicking F (g2, value 1) flipped F (1→0), C (1→0), and E (1→0).  

**Application:**  
When clicking a g2 cell:  
1. Flip the clicked cell.  
2. Flip its **up** neighbor (row-1, same column) and **left** neighbor (same row, column-1), if they exist.  

---

## Glyph g3  
**Rule:** Clicking a cell with glyph g3 flips only the clicked cell itself.  
**Evidence:**  
- Step 3: Clicking H (g3, value 0) flipped H from 0 to 1. No other cells changed.  
- No data for g3 clicked on 1 (uncertainty remains).  

**Application:**  
When clicking a g3 cell, flip its value (0 ↔ 1) and leave all neighbors unchanged.  

---

## Unresolved Cases  
- **g1 and g3 on 0:** No observed clicks on g1 or g3 when their value was 0.  
- **g3 on 1:** No data to confirm behavior if a g3 cell with value 1 is clicked.  

These rules are inferred from the given trajectory and apply to all boards with the same glyphs. Use the above procedures to predict board states for future tasks.
</trajectory_skill>