<trajectory_skill id="H01">


### Skill for Instance P05

#### Glyph g1
**Evidence**:  
- **Step 5**: Clicking **F** (g1, original value 0) flipped the **down-right neighbor (I)** from 0 to 1.  
- **Step 7**: Clicking **H** (g1, original value 1) flipped the **clicked cell** from 1 to 0.  

**Rule**:  
When a cell with glyph **g1** is clicked:  
- If the **original value is 0**, flip the **down-right neighbor**.  
- If the **original value is 1**, flip the **clicked cell** itself.  

**Application**:  
1. Identify the clicked cell's original value (0 or 1).  
2. If original value is **0**, locate the **down-right neighbor** (if within bounds) and flip it.  
3. If original value is **1**, flip the **clicked cell**.  

**Uncertainty**:  
No evidence for cases where the clicked cell is 0 and the down-right neighbor is 1 (e.g., (0,1) in the neighbor_table).  

---

#### Glyph g2  
**Evidence**:  
- **Step 2**: Clicking **G** (g2, original value 0) flipped the **clicked cell** from 0 to 1.  
- **Step 3**: Clicking **C** (g2, original value 1) flipped the **clicked cell** from 1 to 0.  
- **Step 4**: Clicking **G** (g2, original value 0) had **no effect**.  

**Rule**:  
When a cell with glyph **g2** is clicked:  
- If the **original value is 1**, flip the **clicked cell**.  
- If the **original value is 0**, the **clicked cell** may or may not flip, depending on unobserved conditions (e.g., neighbor states).  

**Application**:  
1. If the clicked cell is **1**, flip it.  
2. If the clicked cell is **0**, no guaranteed effect; further data is needed to determine neighbor interactions.  

**Uncertainty**:  
Inconsistent behavior when the clicked cell is 0 (e.g., step 2 vs. step 4). No clear stencil or neighbor_table derived from the given data.  

---

#### Glyph g3  
**Evidence**:  
- **Step 1**: Clicking **E** (g3, original value 1) flipped the **clicked cell** from 1 to 0 and the **right neighbor (F)** from 0 to 1.  
- **Step 6**: Clicking **D** (g3, original value 0) flipped the **clicked cell** from 0 to 1 and the **right neighbor (E)** from 0 to 1.  

**Rule**:  
When a cell with glyph **g3** is clicked:  
- Flip the **clicked cell** (regardless of original value).  
- Flip the **right neighbor** (regardless of original value).  

**Application**:  
1. Flip the **clicked cell** (0→1 or 1→0).  
2. Flip the **right neighbor** (if within bounds).  

**Uncertainty**:  
No evidence for cases where the right neighbor is 1 and the clicked cell is 0 or 1 (e.g., (0,1) or (1,1) in the neighbor_table).  

---

### Summary  
- **g1**: Flips the clicked cell (if 1) or the down-right neighbor (if 0).  
- **g2**: Flips the clicked cell if it is 1; behavior for 0 is inconclusive.  
- **g3**: Flips the clicked cell and its right neighbor.  

**Unresolved Cases**:  
- g2's rule when the clicked cell is 0.  
- Neighbor interactions for g1 and g3 when the neighbor is 1.  

**Trajectory Cited**: H01 (steps 1, 2, 3, 4, 5, 6, 7).
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Instance P05

## Glyph g1
**Rule**: Clicking a g1 cell flips the clicked cell itself.  
**Evidence**:  
- Trajectory H02, step 3: Clicking B (g1, original value 1) changed it to 0. No other cells changed.  
**Application**:  
- When a g1 cell is clicked, its value flips (0→1 or 1→0). Neighbors remain unchanged.  
**Unresolved Cases**:  
- No observations for g1 clicked on 0. The rule may differ for 0, but evidence is insufficient to confirm.

---

## Glyph g2
**Rule**: Clicking a g2 cell flips the clicked cell itself.  
**Evidence**:  
- Trajectory H02, step 2: Clicking C (g2, original value 1) changed it to 0. No other cells changed.  
**Application**:  
- When a g2 cell is clicked, its value flips (0→1 or 1→0). Neighbors remain unchanged.  
**Unresolved Cases**:  
- No observations for g2 clicked on 0. The rule may differ for 0, but evidence is insufficient to confirm.

---

## Glyph g3
**Rule**: Clicking a g3 cell flips the clicked cell and its right neighbor (if within bounds).  
**Evidence**:  
- Trajectory H02, step 1: Clicking I (g3, original value 0) flipped I to 1 (no right neighbor).  
- Trajectory H02, step 4: Clicking D (g3, original value 1) flipped D and its right neighbor E (from 1→0).  
- Trajectory H02, step 5: Clicking E (g3, original value 0) flipped E and its right neighbor F (from 0→1).  
**Application**:  
- When a g3 cell is clicked, it and its right neighbor (if within bounds) are flipped (0→1 or 1→0).  
**Unresolved Cases**:  
- No observations for g3 clicked on 0 with a right neighbor that is 1, or for g3 clicked on 1 with a right neighbor that is 0. The rule applies universally based on the observed pattern.  

---

**Summary**:  
- g1 and g2 only flip the clicked cell itself (based on limited evidence).  
- g3 flips the clicked cell and its right neighbor (if exists).  
- Further observations are needed to confirm rules for g1 and g2 when clicked on 0.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Instance P05

## Glyph g2 Rules  
**Evidence**:  
- Clicking **A** (g2, value 1) flipped it to 0.  
- Clicking **C** (g2, value 0) flipped it to 1.  

**Rule**:  
When a **g2** cell is clicked, it **flips its own value** (0 ↔ 1), and **no neighbors** are affected.  

**Application**:  
- For any g2 cell, clicking it toggles its state.  
- No boundary checks needed for neighbors (none are affected).  

---

## Glyph g3 Rules  
**Evidence**:  
- Clicking **D** (g3, value 0) flipped it to 1 and its **right neighbor E** (0 → 1).  
- Clicking **E** (g3, value 1) flipped it to 0 and its **right neighbor F** (0 → 1).  
- Clicking **I** (g3, value 1) flipped it to 0 (no right neighbor exists, so no effect on others).  

**Rule**:  
When a **g3** cell is clicked, it **flips its own value** (0 ↔ 1) and **flips the cell to its right** (if within bounds).  

**Application**:  
- For any g3 cell, clicking it toggles its state and the state of the cell **immediately to the right**.  
- If the clicked cell is in the **rightmost column**, only the cell itself is toggled.  

---

## Glyph g1 Rules  
**Evidence**:  
- No recorded clicks on g1 cells (**B**, **F**, **H**) in the provided trajectory.  

**Rule**:  
**Unknown**.  
- No observations of g1 behavior in this trajectory.  
- Cannot infer rules from this data alone.  

**Application**:  
- Rules for g1 require additional observations to determine.  

---

## Summary  
- **g2**: Toggle self only.  
- **g3**: Toggle self and right neighbor (if exists).  
- **g1**: Rules not determined from this trajectory.  

**Trajectory ID**: H03  
**Unresolved Cases**: g1 behavior.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P05

#### Glyph g1
**Observed Behavior**:  
- Clicking **g1** (button F in step 3) when it was **0** flipped **F** and the cell **below** (I).  
  - **Before**: F=0, I=1  
  - **After**: F=1, I=0  

**Rule**:  
When a **g1** cell is clicked and its original value is **0**, it flips **itself** and the **cell directly below** (if in bounds).  
- **Application**: For any g1 cell, if it is 0, flip itself and the cell below (row+1, same column).  

**Evidence**:  
- Step 3 of trajectory H04: Clicking F (g1, value 0) flipped F and I.  

**Unresolved Cases**:  
- No evidence for g1 when clicked with value 1.  

---

#### Glyph g2
**Observed Behavior**:  
- Clicking **g2** (button G in step 2) when it was **0** flipped **G** only.  
  - **Before**: G=0  
  - **After**: G=1  
- Clicking **g2** (button G in step 5) when it was **0** flipped **E** (above) and **F** (diagonally right).  
  - **Before**: G=0, E=1, F=0  
  - **After**: G=0, E=0, F=1  

**Rule**:  
When a **g2** cell is clicked and its original value is **0**, it flips **itself** and **the cell above** (if in bounds). However, conflicting evidence exists:  
- Step 2: Only G flipped.  
- Step 5: E and F flipped.  

**Application**:  
- **Default**: Flip the cell and the cell above (if in bounds).  
- **Uncertainty**: The effect on F in step 5 may involve additional rules or position-specific behavior.  

**Evidence**:  
- Step 2: Clicking G (g2, value 0) flipped only G.  
- Step 5: Clicking G (g2, value 0) flipped E and F.  

**Unresolved Cases**:  
- Inconsistent behavior for g2 when clicked with value 0. Further data is needed to confirm the exact rule.  

---

#### Glyph g3
**Observed Behavior**:  
- Clicking **g3** (button E in step 1) when it was **1** flipped **E** and the **cell to the right** (F).  
  - **Before**: E=1, F=1  
  - **After**: E=0, F=0  
- Clicking **g3** (button E in step 4) when it was **0** flipped **E** and **F**.  
  - **Before**: E=0, F=1  
  - **After**: E=1, F=0  

**Rule**:  
When a **g3** cell is clicked, it always flips **itself** and the **cell to the right** (if in bounds), regardless of its original value.  

**Application**:  
- For any g3 cell, flip itself and the cell to the right (same row, column+1).  

**Evidence**:  
- Step 1 and step 4 of trajectory H04: Clicking E (g3) flipped E and F in both cases.  

**Unresolved Cases**:  
- No evidence for g3 when clicked with value 1 in a different context.  

---

### Summary of Rules  
- **g1**: Flip self and cell below (if in bounds) when clicked with value 0.  
- **g2**: Flip self and cell above (if in bounds) when clicked with value 0 (inconsistent behavior observed).  
- **g3**: Always flip self and cell to the right (if in bounds).  

**Note**: The rule for **g2** remains uncertain due to conflicting observations. Further testing is recommended.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance P05

#### Glyph g2
**Observations:**
- **Clicking g2 when it is 0** (e.g., button C in step 1 of trajectory H05) flips the cell to 1.
- **Clicking g2 when it is 1** (e.g., button C in step 4 of H05, button A in step 5, button G in step 6) flips the cell to 0.
- **No neighbors are affected** in any observed case.

**Rule:**  
Clicking a **g2** cell toggles its own value (0 ↔ 1) **regardless of its initial state**. No neighboring cells are modified.

**Application:**  
When a **g2** cell is clicked, its value is flipped. This applies to all board boundaries and does not trigger chained clicks.

---

#### Glyph g3
**Observations:**
- **Clicking g3 when it is 1** (e.g., button D in step 2 of H05, button E in step 3 of H05) flips the clicked cell to 0 and toggles the **right neighbor**.
  - Example: Clicking D (value 1) flips D to 0 and toggles E (from 0 → 1).
  - Example: Clicking E (value 1) flips E to 0 and toggles F (from 1 → 0).
- **No observed cases** where g3 is clicked when it is 0.

**Rule:**  
Clicking a **g3** cell with value **1** flips the cell to 0 and toggles the **right neighbor** (if it exists). If the neighbor is at the board boundary, it is **clipped** (i.e., no change).

**Application:**  
When a **g3** cell is clicked and its value is 1:
1. Flip the clicked cell to 0.
2. Toggle the **right neighbor** (if within bounds).  
   - If the neighbor is out of bounds, it remains unchanged.

---

#### Glyph g1
**Observations:**  
- **No clicks** on any **g1** cells (B, F, H) in the provided trajectory (H05).  
- No changes to g1 cells are observed in the given steps.

**Rule:**  
**Insufficient evidence** to determine the transition rule for **g1**. The behavior of g1 cells cannot be inferred from the given trajectory.

**Application:**  
This rule cannot be applied due to lack of observed data. Further experimentation is required to determine how **g1** cells respond to clicks.
</trajectory_skill>

<trajectory_skill id="H06">


# Skill for Instance P05

## Glyph g1
**Rule**: Clicking a `g1` button flips the clicked cell and the cell directly below it (if it exists).  
**Evidence**:  
- Trajectory H06: Clicking **B** (g1, row 1, column 2) flipped **B** (from 1 to 0) and **E** (from 0 to 1).  
- Trajectory H06: Clicking **H** (g1, row 3, column 2) flipped **H** (from 0 to 1), with no cell below to flip.  

**Application**:  
- For a `g1` click at position `(row, col)`, flip the cell at `(row, col)` and `(row+1, col)` (if within bounds).  

---

## Glyph g3
**Rule**: Clicking a `g3` button flips the clicked cell and the cell directly to its right (if it exists).  
**Evidence**:  
- Trajectory H06: Clicking **D** (g3, row 2, column 1) flipped **D** (from 0 to 1) and **E** (from 1 to 0).  
- Trajectory H06: Clicking **I** (g3, row 3, column 3) flipped **I** (from 1 to 0), with no cell to the right.  

**Application**:  
- For a `g3` click at position `(row, col)`, flip the cell at `(row, col)` and `(row, col+1)` (if within bounds).  

---

## Glyph g2
**Rule**: Insufficient data to determine the transition rule for `g2`.  
**Observations**:  
- No clicks on `g2` buttons (A, C, G) in trajectory H06.  
- Cannot infer behavior from untested cases.  

**Application**:  
- Requires further observations involving `g2` clicks to define the rule.  

---

### Summary
- **g1** and **g3** rules are fully determined based on observed transitions.  
- **g2** remains undetermined due to lack of clicks in the provided trajectory.  
- Apply the inferred rules to new boards, ensuring boundary checks for neighbor validity.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
**Evidence from Trajectory H07:**
- **Step 1**: Clicking **F (g1)** on **0** flipped **F** and its **down neighbor (I)**.  
  - Original: F=0, I=0 → New: F=1, I=1.  
- **Step 5**: Clicking **B (g1)** on **1** flipped **B** only.  
  - Original: B=1 → New: B=0.  

**Rule for g1:**
- **If clicked on 0**: Flip the **clicked cell** and its **down neighbor** (if within bounds).  
- **If clicked on 1**: Flip the **clicked cell only**.  

---

#### **Glyph g2**
**Evidence from Trajectory H07:**
- **Step 2**: Clicking **A (g2)** on **1** flipped **A** only.  
  - Original: A=1 → New: A=0.  
- **Step 4**: Clicking **C (g2)** on **0** flipped **C** only.  
  - Original: C=0 → New: C=1.  
- **Step 6**: Clicking **C (g2)** on **1** flipped **C** only.  
  - Original: C=1 → New: C=0.  

**Rule for g2:**
- **Regardless of clicked value (0 or 1)**: Flip the **clicked cell only**.  

---

#### **Glyph g3**
**Evidence from Trajectory H07:**
- **Step 3**: Clicking **I (g3)** on **1** flipped **I** only.  
  - Original: I=1 → New: I=0.  
- **Step 7**: Clicking **D (g3)** on **1** flipped **D**, its **right neighbor (E)**, and **I (diagonally down-right)**.  
  - Original: D=1, E=0, I=0 → New: D=0, E=1, I=1.  

**Rule for g3:**
- **If clicked on 1**: Flip the **clicked cell**, its **right neighbor**, and the **diagonally down-right neighbor** (if within bounds).  
  - **Note**: Inconsistent behavior observed for **I (g3)** in Step 3, where the diagonally down-right neighbor (out of bounds) was not flipped. This may indicate the rule applies only when the diagonally down-right neighbor exists.  

---

### Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the corresponding rule** for the glyph:  
   - **g1**: Flip self and down neighbor (if clicked on 0), or self only (if clicked on 1).  
   - **g2**: Flip self only.  
   - **g3**: Flip self, right neighbor, and diagonally down-right neighbor (if within bounds).  

---

### Unresolved Cases
- **g3**: The effect on **I (g3)** in Step 3 contradicts the proposed rule, as the diagonally down-right neighbor does not exist. This may require additional data to confirm whether the rule applies only when the neighbor is valid.  
- **g3**: The effect on **I** in Step 7 may involve an untested interaction (e.g., indirect influence), which is not fully explained by the current evidence.  

---

### Summary
The rules for g1 and g2 are well-supported by the trajectory, while g3's rule has an edge case that requires further validation. The skill is applicable to boards with similar glyph arrangements and boundary conditions.
</trajectory_skill>

<trajectory_skill id="H08">


# Skill for Instance P05: Glyph Transition Rules

## Glyph g1
**Evidence**:  
- Clicked on **H** (g1) when its value was **1**. Result: **H** flipped to **0** (self only).  
- No observations for g1 when clicked on **0**.  

**Rule**:  
- If a **g1** cell is clicked and its original value is **1**, it flips **itself**.  
- **Uncertainty**: The rule for g1 when clicked on **0** is untested and unknown.  

**Application**:  
- Click a **g1** cell. If its original value is **1**, flip it. If **0**, no change (or unknown behavior).  

---

## Glyph g2
**Evidence**:  
- Clicked on **A** (g2) when its value was **1**. Result: **A** flipped to **0** (self only).  
- Clicked on **G** (g2) when its value was **0**. Result: **G** flipped to **1** (self only).  

**Rule**:  
- Regardless of original value (**0** or **1**), a **g2** cell flips **itself** when clicked.  

**Application**:  
- Click any **g2** cell. Flip it **unconditionally** (regardless of its original state).  

---

## Glyph g3
**Evidence**:  
- Clicked on **E** (g3) when its value was **1**. Result: **E** and **F** flipped (self and right neighbor).  
- Clicked on **I** (g3) when its value was **0**. Result: **I** flipped (self only).  

**Rule**:  
- If a **g3** cell is clicked:  
  - **When original value is 1**: Flip **itself** and the **right neighbor**.  
  - **When original value is 0**: Flip **itself** only.  

**Application**:  
- Click a **g3** cell. If its original value is **1**, flip it and the cell to its **right**. If **0**, flip it only. Clip at board boundaries (e.g., rightmost column has no right neighbor).  

---

## Summary of Rules  
- **g1**: Flip self only if clicked on **1** (untested for **0**).  
- **g2**: Always flip self.  
- **g3**: Flip self and right neighbor if clicked on **1**; flip self only if clicked on **0**.  

**Unresolved Case**: The behavior of **g1** when clicked on **0** is not determined by the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P05

#### Glyph g1
**Evidence:**
- Clicking g1 when it was **1** (step 2: H) flipped the clicked cell to **0** with no neighbor changes.
- Clicking g1 when it was **0** (step 5: F) flipped the clicked cell to **1** and the **down neighbor** (I) from **1 → 0**.
- Clicking g1 when it was **0** (step 4: B) showed **no change**, contradicting the pattern. This may indicate an untested case or a boundary condition.

**Rule:**
- **When clicked is 1**: Flip the clicked cell (self).
- **When clicked is 0**: Flip the clicked cell and the **down neighbor** (if it exists).

**Application:**
- Identify the clicked cell's value.
- If **1**, flip the cell.
- If **0**, flip the cell and its **down neighbor** (clip at boundaries).

---

#### Glyph g2
**Evidence:**
- Clicking g2 when it was **0** (step 1: C) flipped it to **1**.
- Clicking g2 when it was **0** (step 3: C) showed **no change**, conflicting with the prior pattern.

**Rule:**
- **When clicked is 0**: Flip the clicked cell (self).
- **When clicked is 1**: Unclear (no evidence provided).

**Application:**
- If the clicked cell is **0**, flip it.
- If the clicked cell is **1**, no rule is confirmed (unresolved case).

---

#### Glyph g3
**Evidence:**
- Clicking g3 when it was **1** (step 6: D) flipped it to **0** and the **right neighbor** (E) from **1 → 0**.

**Rule:**
- **When clicked is 1**: Flip the clicked cell and the **right neighbor** (if it exists).

**Application:**
- Identify the clicked cell's value.
- If **1**, flip the cell and its **right neighbor** (clip at boundaries).

---

### Summary
- **g1**: Flip self on **1**, self + down neighbor on **0** (step 4 may be an exception).
- **g2**: Flip self on **0** (step 3 contradiction unresolved).
- **g3**: Flip self + right neighbor on **1**.

**Unresolved Cases:**
- g2's behavior when clicked is **1**.
- g1's behavior in step 4 (no change on 0-click).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance P05

#### Glyph g1
**Evidence:**
- Clicking **F** (g1, value 0) in step 3 flipped **F** (self) and **I** (down neighbor) from 0 to 1.  
- The clicked cell was 0, and the down neighbor (I) was 0. The effect was:  
  - **Self**: 0 → 1 (flip).  
  - **Down neighbor**: 0 → 1 (flip).  

**Rule:**  
When a **g1** cell is clicked and its original value is **0**, it flips **self** and the **down neighbor** (if within bounds). The neighbor’s final value is the inverse of its original value.  

**Application:**  
- Identify the clicked g1 cell.  
- If the clicked cell is **0**, flip it to **1**.  
- Flip the **down neighbor** (row +1, same column) to the inverse of its original value.  

**Uncertainty:**  
No observations exist for g1 clicked on **1**. The rule for this case is untested.

---

#### Glyph g2
**Evidence:**
- Clicking **G** (g2, value 1) in step 1 flipped **G** from 1 → 0.  
- Clicking **A** (g2, value 1) in step 2 flipped **A** from 1 → 0.  

**Rule:**  
When a **g2** cell is clicked and its original value is **1**, it flips **self** only. No neighbors are affected.  

**Application:**  
- Identify the clicked g2 cell.  
- If the clicked cell is **1**, flip it to **0**.  
- Leave all neighbors unchanged.  

**Uncertainty:**  
No observations exist for g2 clicked on **0**. The rule for this case is untested.

---

#### Glyph g3
**Evidence:**
- Clicking **I** (g3, value 1) in step 4 flipped **I** from 1 → 0.  

**Rule:**  
When a **g3** cell is clicked and its original value is **1**, it flips **self** only. No neighbors are affected.  

**Application:**  
- Identify the clicked g3 cell.  
- If the clicked cell is **1**, flip it to **0**.  
- Leave all neighbors unchanged.  

**Uncertainty:**  
No observations exist for g3 clicked on **0**. The rule for this case is untested.

---

### Summary
- **g1**: Flips self and down neighbor when clicked on **0** (observed in step 3).  
- **g2**: Flips self when clicked on **1** (observed in steps 1 and 2).  
- **g3**: Flips self when clicked on **1** (observed in step 4).  
- **Unresolved Cases**: Rules for glyphs clicked on **0** (g2, g3) and g1 clicked on **1** are untested in this trajectory.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Effect**: When clicked, the clicked cell is flipped. If the clicked cell was originally **1**, the **down neighbor** is also flipped based on its original value.
  - **Neighbor Table**:
    - (1, 0) → 1 (flip 0 to 1)
    - (1, 1) → 0 (flip 1 to 0)
  - **Evidence**:
    - **Trajectory H11, Step 1**: Clicking **B (g1)** (original value 1) flipped **E (down neighbor)** from 0 to 1.
    - **Trajectory H11, Step 2**: Clicking **F (g1)** (original value 1) flipped **I (down neighbor)** from 1 to 0.

#### **Glyph g2**
- **Effect**: When clicked, the clicked cell is flipped. If the clicked cell was originally **1**, the **right neighbor** is also flipped based on its original value.
  - **Neighbor Table**:
    - (1, 0) → 1 (flip 0 to 1)
    - (1, 1) → 0 (flip 1 to 0)
  - **Evidence**:
    - **Trajectory H11, Step 3**: Clicking **G (g2)** (original value 1) flipped **H (right neighbor)** from 1 to 0.
    - **Trajectory H11, Step 5**: Clicking **G (g2)** (original value 0) only flipped the clicked cell (no neighbor changes).
    - **Note**: In **Trajectory H11, Step 7**, clicking **G (g2)** (original value 1) did **not** flip **H (right neighbor)** (1 → 1). This discrepancy may indicate an unobserved condition or a boundary effect not captured in the data.

#### **Glyph g3**
- **Effect**: When clicked, the clicked cell is flipped. If the clicked cell was originally **1**, the **right neighbor** is also flipped based on its original value.
  - **Neighbor Table**:
    - (1, 0) → 1 (flip 0 to 1)
    - (1, 1) → 0 (flip 1 to 0)
  - **Evidence**:
    - **Trajectory H11, Step 4**: Clicking **D (g3)** (original value 1) flipped **E (right neighbor)** from 1 to 0.
    - **Trajectory H11, Step 6**: Clicking **I (g3)** (original value 0) only flipped the clicked cell (no neighbor changes).

---

### **Application Procedure**
1. **Identify the glyph** of the clicked button.
2. **Flip the clicked cell** (0 ↔ 1).
3. **If the clicked cell was originally 1**, apply the glyph-specific neighbor rule:
   - **g1**: Flip the **down neighbor**.
   - **g2**: Flip the **right neighbor**.
   - **g3**: Flip the **right neighbor**.
4. **Use the original board state** for all updates; apply changes simultaneously.
5. **Clip at board boundaries** (e.g., no effect for edge cells with no neighbors).

---

### **Unresolved Cases**
- **g2**: In **Trajectory H11, Step 7**, clicking **G (g2)** (original value 1) did not flip **H (right neighbor)** despite the expected behavior. This could be due to an unobserved condition (e.g., neighbor value 1 → 1), a boundary effect, or an error in the recorded observation. Further data is needed to confirm the rule definitively.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Instance P05

## Glyph g1 Rules
- **Observed Condition**: Clicking a `g1` cell with value **1**.
- **Effect**: Flips the clicked cell and its **down** neighbor (if within bounds).
- **Evidence**: Step 3 of trajectory H12 (clicking B, which was 1, flipped B and E).
- **Unresolved**: No observations for clicking `g1` on 0. Cannot confirm behavior for 0.

---

## Glyph g2 Rules
- **Observed Condition**: Clicking a `g2` cell with value **1**.
- **Effect**: Flips only the clicked cell.
- **Evidence**: Steps 1 (clicking A) and 6 (clicking C) of trajectory H12.
- **Unresolved**: No observations for clicking `g2` on 0. Cannot confirm behavior for 0.

---

## Glyph g3 Rules
- **Observed Condition 1**: Clicking a `g3` cell with value **0**.
  - **Effect**: Flips only the clicked cell.
  - **Evidence**: Step 2 of trajectory H12 (clicking I).
- **Observed Condition 2**: Clicking a `g3` cell with value **1**.
  - **Effect**: Flips the clicked cell and its **right** neighbor (if within bounds).
  - **Evidence**: Step 4 (clicking D, right neighbor E) and Step 5 (clicking I, no right neighbor).
- **Boundary Handling**: If the right neighbor is out of bounds (e.g., column 3), only the clicked cell is flipped.

---

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.
2. **Check Clicked Value**:
   - For **g1**: If value is 1, flip the cell and its down neighbor.
   - For **g2**: If value is 1, flip the cell.
   - For **g3**: If value is 0, flip the cell; if value is 1, flip the cell and its right neighbor (if within bounds).
3. **Apply Simultaneously**: Use original values of all cells before applying changes.
4. **Boundary Clipping**: Ignore out-of-bound neighbors (e.g., right of column 3).

---

## Notes
- **Unresolved Cases**: Rules for `g1` and `g2` when clicked on 0 are unknown based on this trajectory.
- **No Chained Clicks**: Changes are applied in isolation; subsequent clicks are not triggered by this step.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (buttons B, F, H)**
- **Evidence**: 
  - Clicking **B (g1)** when it was **1** flipped **H** (row 3, column 2) from **0 → 1** (step 5).
  - Clicking **H (g1)** when it was **1** flipped **G** (row 3, column 1) from **0 → 1** (step 6).
- **Inferred Rule**: 
  - When **g1 is clicked on 1**, it flips the **cell to the left** (if in column 2 or 3) or the **cell below** (if in column 2). This inconsistency suggests the rule might depend on the clicked cell's position, but further data is needed to clarify.
- **Application**: 
  - If a **g1** button is clicked and its original value is **1**, flip the **cell to the left** (if valid) or the **cell below** (if valid), depending on the position. If uncertain, assume the **cell to the left** for column 2 and **cell below** for column 3.

#### **Glyph g2 (buttons A, C, G)**
- **Evidence**: 
  - Clicking **G (g2)** when it was **0** flipped **G** (step 1) but later flipped **A** (step 3) when it was **0**.
  - Clicking **G (g2)** when it was **1** flipped **A** (step 7).
- **Inferred Rule**: 
  - When **g2 is clicked on 0**, it flips the **clicked cell itself** (if neighbors are 0) or the **up neighbor** (if neighbor is 1). When **g2 is clicked on 1**, it flips the **up neighbor**.
- **Application**: 
  - If a **g2** button is clicked:
    - **Original value 0**: Flip the **clicked cell itself** (unless the up neighbor is 1, in which case flip the up neighbor).
    - **Original value 1**: Flip the **up neighbor** (if valid).

#### **Glyph g3 (buttons D, E, I)**
- **Evidence**: 
  - Clicking **D (g3)** when it was **1** flipped **D** itself (step 2).
- **Inferred Rule**: 
  - When **g3 is clicked on 1**, it flips the **clicked cell itself**.
- **Application**: 
  - If a **g3** button is clicked and its original value is **1**, flip the **clicked cell itself**.

#### **Unresolved Cases**
- **g1**: The rule for **g1** when clicked on **1** is ambiguous due to conflicting neighbor flips (left vs. below). More data is needed to confirm the exact stencil.
- **g2**: The rule for **g2** when clicked on **0** depends on the up neighbor's value, but this interaction is not fully tested in the provided trajectory.

#### **Usage**
- Apply the rules **simultaneously** using the **original board state** before the click.
- **Clip at boundaries** (e.g., no neighbor for edge cells).
- **Do not trigger chained clicks** (e.g., avoid applying rules to cells modified by the same click).

**Trajectory Support**: 
- **g1**: Trajectory H13, steps 5 and 6.
- **g2**: Trajectory H13, steps 1, 3, and 7.
- **g3**: Trajectory H13, step 2.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P05

#### **Glyph g1 Rules**  
**Evidence:**  
- **Step 2 (click H):** Clicked g1 (value 0) → only H flipped (0→1).  
- **Step 3 (click F):** Clicked g1 (value 1) → F (1→0) and down neighbor I (1→0).  
- **Step 4 (click B):** Clicked g1 (value 1) → B (1→0) and down neighbor E (0→1).  

**Rule:**  
- If clicked on **0**, only the clicked cell flips.  
- If clicked on **1**, the clicked cell and its **down neighbor** flip.  

#### **Glyph g2 Rules**  
**Evidence:**  
- **Step 5 (click G):** Clicked g2 (value 1) → only G flipped (1→0).  
- **Step 6 (click C):** Clicked g2 (value 0) → only C flipped (0→1).  

**Rule:**  
- Always flips **only the clicked cell**, regardless of its original value (0 or 1).  

#### **Glyph g3 Rules**  
**Evidence:**  
- **Step 1 (click E):** Clicked g3 (value 1) → E (1→0) and right neighbor F (0→1).  
- **Step 7 (click D):** Clicked g3 (value 1) → D (1→0) and right neighbor E (1→0).  

**Rule:**  
- If clicked on **1**, the clicked cell and its **right neighbor** flip.  
- **Unresolved:** No observations for g3 clicked on 0.  

---

### **Application Procedure**  
1. **Identify the clicked cell's glyph and original value (0 or 1).**  
2. **Apply the corresponding rule:**  
   - **g1:**  
     - If original value is 0 → flip only the clicked cell.  
     - If original value is 1 → flip the clicked cell and its **down neighbor**.  
   - **g2:** Always flip **only the clicked cell**.  
   - **g3:**  
     - If original value is 1 → flip the clicked cell and its **right neighbor**.  
     - If original value is 0 → **unknown** (no observed data).  

**Citations:**  
- g1: Trajectory H14, steps 2, 3, 4.  
- g2: Trajectory H14, steps 5, 6.  
- g3: Trajectory H14, steps 1, 7.  

**Unresolved Cases:**  
- g3's behavior when clicked on 0 is not determined by the provided data.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P05

## Glyph g1
**Evidence**:  
- Clicking **B** (g1) in state `011100011` (initial) caused **B** (from 1→0) and **E** (from 0→1).  
- Clicking **H** (g1) in state `001110011` caused **H** (from 1→0) with no other changes.  
- Clicking **B** (g1) in state `001110001` caused **B** (from 0→1) and **E** (from 1→0).  

**Rule**:  
When a **g1** cell is clicked:  
- The **clicked cell** is flipped (0↔1).  
- The **cell directly below** (down) is flipped **if within bounds**.  

**Application**:  
For any g1 cell, flipping it and the cell directly below (if valid) applies. For example:  
- Clicking **B** (row 1, col 2) affects **E** (row 2, col 2).  
- Clicking **H** (row 3, col 2) affects no cells below (boundary).  

---

## Glyph g3  
**Evidence**:  
- Clicking **I** (g3) in state `011100001` caused **I** (from 1→0) with no other changes.  

**Rule**:  
When a **g3** cell is clicked:  
- The **clicked cell** is flipped (0↔1).  
- **No other cells** are affected in this trajectory.  

**Uncertainty**:  
This is based on a single observation. The rule for g3 may involve additional neighbors, but no evidence exists to confirm or refute this.  

---

## Glyph g2  
**Observation**:  
No g2 cells were clicked in the trajectory. No changes to g2 cells (A, C, G) were observed.  

**Conclusion**:  
Insufficient data to determine the transition rule for **g2**.  

---

### Summary  
- **g1**: Flip clicked cell and directly below (if valid).  
- **g3**: Flip clicked cell only (tentative).  
- **g2**: No evidence.  

**Trajectory ID**: H15  
**Cited Observations**: Steps 1, 2, 3, 4.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance P05

This skill identifies the state-transition rules for the glyphs **g1**, **g2**, and **g3** based on the observed trajectory H16. Each rule specifies how clicking a cell affects itself and its neighbors, depending on the cell's original value (0 or 1). The rules are derived from the observed changes in the board state after each click.

---

#### **Glyph g1**
- **Observed behavior**: Clicking a **g1** cell with value **0** flips the clicked cell to **1**. No other cells change.
- **Evidence**: Trajectory H16, step 4 (clicking H, which is **g1** with value 0).
- **Rule**: When a **g1** cell is clicked:
  - If the cell is **0**, flip the clicked cell to **1**.
  - **Uncertainty**: No evidence exists for **g1** when clicked on **1**. The rule for **g1** on **1** remains undetermined.

---

#### **Glyph g2**
- **Observed behavior**:
  - When a **g2** cell is clicked on **0**, it flips to **1**. No other cells change.
  - When a **g2** cell is clicked on **1**, it flips to **0**, and its **right neighbor** is also flipped.
- **Evidence**:
  - Trajectory H16, step 2 (clicking **C**, **g2** with value 1): flipped **C** and **F** (right neighbor).
  - Trajectory H16, step 3 (clicking **A**, **g2** with value 0): only **A** flipped.
- **Rule**: When a **g2** cell is clicked:
  - If the cell is **0**, flip the clicked cell.
  - If the cell is **1**, flip the clicked cell and its **right neighbor**.
  - **Neighbor Table** for **g2** when clicked on **1**:
    - (1, 0) → 1 (flip neighbor from 0 to 1)
    - (1, 1) → 0 (flip neighbor from 1 to 0)

---

#### **Glyph g3**
- **Observed behavior**:
  - When a **g3** cell is clicked on **0**, it flips to **1**, and its **right neighbor** is flipped.
  - When a **g3** cell is clicked on **1**, it flips to **0**, and its **right neighbor** and the **right neighbor of the right neighbor** are also flipped.
- **Evidence**:
  - Trajectory H16, step 1 (clicking **E**, **g3** with value 0): flipped **E** and **F** (right neighbor).
  - Trajectory H16, step 5 (clicking **D**, **g3** with value 1): flipped **D**, **E**, and **F** (right neighbor and right of right neighbor).
- **Rule**: When a **g3** cell is clicked:
  - If the cell is **0**, flip the clicked cell and its **right neighbor**.
  - If the cell is **1**, flip the clicked cell, its **right neighbor**, and the **right neighbor of the right neighbor**.
  - **Neighbor Table** for **g3**:
    - **Clicked on 0**:
      - (0, 0) → 0 (no change)
      - (0, 1) → 0 (flip neighbor from 1 to 0)
    - **Clicked on 1**:
      - (1, 0) → 1 (flip neighbor from 0 to 1)
      - (1, 1) → 0 (flip neighbor from 1 to 0)

---

### Application Procedure
To predict the board after a click:
1. Identify the clicked cell's glyph and its original value (0 or 1).
2. Apply the corresponding rule for that glyph:
   - **g1**: Flip the clicked cell if it was 0.
   - **g2**: Flip the clicked cell and its right neighbor if it was 1; flip only the clicked cell if it was 0.
   - **g3**: Flip the clicked cell and its right neighbor if it was 0; flip the clicked cell, right neighbor, and right of right neighbor if it was 1.
3. Use the original board values to compute neighbor updates simultaneously (no chained effects).
4. Clip updates at board boundaries (e.g., no left neighbor for column 1).

---

### Notes on Uncertainty
- **g1** has no observed data for clicks on **1**; its rule for that case is unknown.
- **g3**'s rule for **1** is inferred from limited evidence (one example). Additional data would be needed to confirm the "right of right neighbor" behavior.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P05

#### Glyph g1
**Observed Effects:**
- **Step 1 (click B, 0 → 1):** Clicked cell (B) flips from 0 to 1. Neighbor E (directly below B) flips from 1 to 0.
- **Step 3 (click F, 0 → 1):** Clicked cell (F) flips from 0 to 1. Neighbor E (left of F) flips from 0 to 1, and neighbor I (below F) flips from 0 to 1.
- **Step 5 (click H, 0 → 0):** No change. H was 0, and no neighbors flipped.

**Inferred Rule:**  
When a **g1** cell is clicked and its value is **0**, it flips **itself** and the **cell directly below** (if within bounds). However, in **Step 3**, clicking F (row 2, column 3) also flipped the **left neighbor (E)**, which contradicts this rule. This inconsistency suggests the rule may involve **left and below** neighbors when applicable, but further data is needed to confirm. The **no change in Step 5** (H at row 3, column 2) aligns with the "below" rule, as there is no cell below H.

**Application:**  
- Click a g1 cell with value 0.  
- Flip the clicked cell and the cell **directly below** (if within bounds).  
- If the clicked cell is in the bottom row, only the cell itself is flipped.  
- **Uncertainty:** Step 3's effect on E (left neighbor) may indicate additional neighbors are affected, but this is unconfirmed.

---

#### Glyph g2
**Observed Effect:**
- **Step 2 (click A, 0 → 1):** Clicked cell (A) flips from 0 to 1. No neighbors change.

**Inferred Rule:**  
When a **g2** cell is clicked and its value is **0**, it flips **only itself**. No neighbors are affected.

**Application:**  
- Click a g2 cell with value 0.  
- Flip the clicked cell only.  
- No changes to neighbors.  

---

#### Glyph g3
**Observed Effect:**
- **Step 4 (click D, 0 → 1):** Clicked cell (D) flips from 0 to 1. No neighbors change.

**Inferred Rule:**  
When a **g3** cell is clicked and its value is **0**, it flips **only itself**. No neighbors are affected.

**Application:**  
- Click a g3 cell with value 0.  
- Flip the clicked cell only.  
- No changes to neighbors.  

---

### Summary
- **g1** flips itself and the cell below (if within bounds) when clicked 0. Uncertainty remains about additional neighbors (e.g., left in Step 3).  
- **g2** and **g3** flip only the clicked cell when clicked 0.  
- **Unresolved Cases:** g1's effect on left neighbors (Step 3) and the lack of change in Step 5 (H) require further validation.  

**Cited Trajectory IDs:** H17 (Steps 1, 2, 3, 4, 5).
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P05

## Glyph g1 Rules
**Evidence:**
- Clicking B (g1, value 0) flipped itself (B) and its down neighbor (E).  
  *Before:* B=0, E=0 → *After:* B=1, E=1.  
- Clicking F (g1, value 1) flipped itself (F) and its down-right neighbor (I).  
  *Before:* F=1, I=0 → *After:* F=0, I=1.  

**Application:**
- When clicking a g1 cell:  
  - If the clicked cell is **0**, flip itself and the **down** neighbor.  
  - If the clicked cell is **1**, flip itself and the **down-right** neighbor.  
  - Clip at board boundaries (no effect if neighbor is out of bounds).  

**Uncertainty:**  
No other g1 clicks observed to confirm consistency.

---

## Glyph g2 Rules
**Evidence:**
- Clicking G (g2, value 0) flipped itself (G).  
  *Before:* G=0 → *After:* G=1.  
- Clicking A (g2, value 0) flipped itself (A).  
  *Before:* A=0 → *After:* A=1.  
- Clicking G (g2, value 0) again did **not** flip itself.  
  *Before:* G=0 → *After:* G=0.  

**Application:**
- When clicking a g2 cell:  
  - If the clicked cell is **0**, flip itself **once** (but evidence is conflicting: sometimes flips, sometimes not).  
  - If the clicked cell is **1**, **no observed effect** (no data).  

**Uncertainty:**  
Inconsistent behavior for g2 when clicked with value 0. The step where G=0 was clicked twice (once flipped, once not) suggests either a data error or a conditional rule not observed.

---

## Glyph g3 Rules
**Evidence:**
- Clicking E (g3, value 1) flipped itself (E) and its **right** neighbor (F).  
  *Before:* E=1, F=0 → *After:* E=0, F=1.  
- Clicking I (g3, value 0) had **no effect** on itself or neighbors.  

**Application:**
- When clicking a g3 cell:  
  - If the clicked cell is **1**, flip itself and the **right** neighbor.  
  - If the clicked cell is **0**, no changes occur.  

**Uncertainty:**  
No data for g3 when clicked with value 1 beyond the first example.

---

## Summary
- **g1** has clear conditional rules based on its value.  
- **g2** shows inconsistent behavior for value 0; further data needed.  
- **g3** only acts when its value is 1, flipping itself and the right neighbor.  

**Trajectory IDs Cited:** H18 (steps 1, 2, 3, 5, 6, 7).
</trajectory_skill>

<trajectory_skill id="H19">


# Transition Rules for Glyphs in Instance P05

## Glyph g1
**Rule**: Clicking a `g1` cell flips the clicked cell and its **down neighbor** (if within bounds), **regardless of the clicked cell's original value (0 or 1)**.

**Supporting Evidence**:
- **Step 2 (click F)**: Clicking `g1` (F=0) flipped F and its down neighbor I (0→1).
- **Step 4 (click B)**: Clicking `g1` (B=1) flipped B and its down neighbor E (0→1).
- **Step 7 (click F)**: Clicking `g1` (F=1) flipped F and its down neighbor I (0→1).

**Application Procedure**:
- When a `g1` cell is clicked, flip the clicked cell and the cell directly below it (if it exists). If the clicked cell is in the bottom row, only the clicked cell is flipped.

**Unresolved Cases**:
- No evidence for `g1` clicked on 0 or 1 in edge cases (e.g., bottom row, left/right edges). However, the observed behavior suggests the down neighbor rule applies universally.

---

## Glyph g2
**Rule**: Clicking a `g2` cell **flips the clicked cell** **only if its original value is 0**. If the original value is 1, the effect is **unknown** (not observed in the provided trajectory).

**Supporting Evidence**:
- **Step 1 (click G)**: Clicking `g2` (G=0) flipped G (0→1). No neighbors changed.
- **Step 6 (click A)**: Clicking `g2` (A=0) flipped A (0→1). No neighbors changed.
- **Step 8 (click C)**: Clicking `g2` (C=0) flipped C (0→1). No neighbors changed.

**Application Procedure**:
- When a `g2` cell is clicked and its original value is 0, flip the clicked cell. If the original value is 1, the effect is unknown (no observations).

**Unresolved Cases**:
- No instances of `g2` being clicked on 1 in the trajectory. Cannot confirm whether it would flip the cell, affect neighbors, or have no effect.

---

## Glyph g3
**Rule**: Clicking a `g3` cell **flips the clicked cell** **only if its original value is 1**. If the original value is 0, the effect is **unknown** (not observed in the provided trajectory).

**Supporting Evidence**:
- **Step 3 (click I)**: Clicking `g3` (I=1) flipped I (1→0). No neighbors changed.

**Application Procedure**:
- When a `g3` cell is clicked and its original value is 1, flip the clicked cell. If the original value is 0, the effect is unknown.

**Unresolved Cases**:
- No instances of `g3` being clicked on 0 in the trajectory. Cannot confirm whether it would flip the cell, affect neighbors, or have no effect.

---

## Summary
- **g1**: Always flips the clicked cell and its down neighbor (if in bounds), regardless of the clicked cell's original value.
- **g2**: Flips the clicked cell **only if** it was originally 0 (no neighbors affected). Behavior for 1 is unknown.
- **g3**: Flips the clicked cell **only if** it was originally 1 (no neighbors affected). Behavior for 0 is unknown.

**Caveat**: Rules for `g2` and `g3` when clicked on 1 or 0, respectively, are not confirmed due to lack of observational data. Further testing would be required to validate these edge cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P05

---

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked and its original value is **1**, it **flips to 0**. No neighboring cells are affected.  
- **Evidence**:  
  - In trajectory **H20**, clicking **H** (glyph `g1`, value 1) changed it to **0** (from `101010010` to `101010000`). No other cells changed.  
- **Unresolved Cases**:  
  - The effect of clicking a `g1` cell with value **0** is **untested** in this trajectory.  

---

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked, it **flips its value** (0 ↔ 1). No neighboring cells are affected.  
- **Evidence**:  
  - In trajectory **H20**, clicking **G** (glyph `g2`, value 0) changed it to **1** (from `101010000` to `101010100`).  
  - Clicking **C** (glyph `g2`, value 1) changed it to **0** (from `101010100` to `100010100`).  
  - Re-clicking **G** (glyph `g2`, value 1) changed it to **0** (from `100010100` to `100010000`).  
- **Application**: Flip the clicked cell’s value regardless of its original state.  

---

#### **Glyph g3**
- **Rule**: **No observations** are available in trajectory **H20** to infer the behavior of `g3`.  
- **Unresolved Cases**:  
  - No `g3` cells were clicked in the provided trajectory. Their rules cannot be determined from this data.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** for that glyph:  
   - For `g1`: If the original value is **1**, flip it to **0**.  
   - For `g2`: Flip the value (0 ↔ 1).  
   - For `g3`: **No rule** is known (requires further data).  
4. **Update the board** simultaneously using the original values of all cells.  

**Note**: Rules for `g1` and `g2` are supported by trajectory **H20**. The behavior of `g3` remains undefined in this context.
</trajectory_skill>