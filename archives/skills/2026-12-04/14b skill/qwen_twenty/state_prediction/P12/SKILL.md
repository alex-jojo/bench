<trajectory_skill id="H01">


### Provisional Skill for Instance P12

#### Glyph g1
**Observed Behavior:**  
- Clicking a **g1 cell with value 0** flips the clicked cell and its **right neighbor** (if exists). If the clicked cell is in **row 1**, it also flips the **cell below-right** (row 2, column +1).  
- **Evidence:**  
  - **Trajectory H01, Step 1:** Clicking B (g1, 0) flipped B (0→1), C (1→0), and E (1→0).  
  - **Trajectory H01, Step 4:** Clicking F (g1, 0) flipped F (0→1) only (no right or below-right neighbors due to board boundaries).  
- **Unresolved Cases:**  
  - No observations for clicking a **g1 cell with value 1**. The rule for 1s is unknown.  
- **Application Procedure:**  
  1. If the clicked g1 cell is **0**:  
     - Flip the cell itself.  
     - Flip the **right neighbor** (if column < 3).  
     - If in **row 1**, flip the **cell below-right** (row 2, column +1).  
  2. If the clicked g1 cell is **1**: **Rule not determined** (no evidence in this trajectory).  

---

#### Glyph g2
**Observed Behavior:**  
- Clicking a **g2 cell with value 0** flips it to **1**. No other cells change.  
- **Evidence:**  
  - **Trajectory H01, Step 3:** Clicking A (g2, 0) flipped A (0→1) only.  
- **Unresolved Cases:**  
  - No observations for clicking a **g2 cell with value 1**. The rule for 1s is unknown.  
- **Application Procedure:**  
  1. If the clicked g2 cell is **0**: Flip it to **1**.  
  2. If the clicked g2 cell is **1**: **Rule not determined** (no evidence in this trajectory).  

---

#### Glyph g3
**Observed Behavior:**  
- Clicking a **g3 cell with value 0** flips it to **1**. No other cells change.  
- **Evidence:**  
  - **Trajectory H01, Step 2:** Clicking C (g3, 0) flipped C (0→1) only.  
- **Unresolved Cases:**  
  - No observations for clicking a **g3 cell with value 1**. The rule for 1s is unknown.  
- **Application Procedure:**  
  1. If the clicked g3 cell is **0**: Flip it to **1**.  
  2. If the clicked g3 cell is **1**: **Rule not determined** (no evidence in this trajectory).  

---

### Notes on Uncertainty  
- All rules are inferred from **clicks on 0s**. No evidence exists for **clicks on 1s** for any glyph.  
- For **g1**, the rule depends on the **position** (row 1 vs. other rows) and **board boundaries**.  
- The rules apply **independently** of the goal and remaining clicks.  
- This skill is **provisional** and requires further testing to confirm behavior for **1s** and edge cases.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Instance P12

## Glyph g1 (Buttons B, F, I)
**Evidence:**  
- Clicking **B (1)** in step 3 (value 1) flipped **B** and **C** (right neighbor).  
- Clicking **F (0)** in step 4 (value 0) flipped **F** only.  

**Rule:**  
When clicking a **g1** cell:  
- If the cell is **1**, flip itself and the cell to the **right** (if within bounds).  
- If the cell is **0**, flip **only itself**.  

**Application:**  
For a click on a **g1** cell:  
1. Check its current value.  
2. If **1**, flip itself and the cell to the right (if valid).  
3. If **0**, flip only itself.  

---

## Glyph g2 (Buttons A, D, E)
**Evidence:**  
- Clicking **D (1)** in step 1 (value 1) flipped **D** and **A** (cell above).  
- Clicking **A (0)** in step 2 (value 0) caused **no changes**.  

**Rule:**  
When clicking a **g2** cell:  
- If the cell is **1**, flip itself and the cell **above** (if within bounds).  
- If the cell is **0**, **no changes** occur.  

**Application:**  
For a click on a **g2** cell:  
1. Check its current value.  
2. If **1**, flip itself and the cell above (if valid).  
3. If **0**, do nothing.  

---

## Glyph g3 (Buttons C, G, H)
**Evidence:**  
No clicks on **g3** cells in the provided trajectory.  

**Rule:**  
**Undetermined** from this data. No observations of g3 interactions.  

**Application:**  
No rule can be inferred for **g3** based on the given trajectory. Further data is required.  

---

### Notes  
- **Unresolved Cases:** g3's behavior is unknown.  
- **Boundary Handling:** Rules for g1 and g2 clip at board edges (e.g., no right neighbor for column 3, no above neighbor for row 1).  
- **Terminal Reward:** The trajectory’s final state (101011100) did not match the goal (101010000), so no reward was earned.
</trajectory_skill>

<trajectory_skill id="H03">


# Provisional Skill for Instance P12

## Glyph g1
**Evidence:**  
- Clicking F (g1) on value 1 in step 2 flipped F itself (from 1→0).  
- Clicking F (g1) on value 1 in step 5 flipped I (from 1→0).  
- Clicking F (g1) on value 0 (unobserved in this trajectory).  

**Inferred Rule:**  
When clicking a **g1** cell:  
- **If the cell is 1**, it flips **the cell below** (if within bounds) or itself if no cell below exists.  
- **If the cell is 0**, the effect is untested (no observed 0 clicks for g1 in this trajectory).  

**Uncertainty:**  
The rule for g1 when clicked on 1 appears inconsistent (flips itself in step 2, flips I in step 5). This may be due to position-dependent effects or unobserved conditions. Further data is needed to confirm.

---

## Glyph g2
**Evidence:**  
- Clicking E (g2) on value 0 in step 3 flipped E itself (0→1).  
- Clicking E (g2) on value 0 in step 6 flipped E, B, and D (0→1).  
- Clicking A (g2) on value 1 in step 4 flipped A itself (1→0).  

**Inferred Rule:**  
When clicking a **g2** cell:  
- **If the cell is 0**, it flips **the clicked cell and its immediate neighbors** (up, left, down, right).  
- **If the cell is 1**, it flips **the clicked cell itself**.  

**Uncertainty:**  
The step 3 and step 6 results for g2 on value 0 are contradictory. Step 3 flipped only E, while step 6 flipped E, B, and D. This may indicate position-dependent behavior (e.g., center vs. edge) or incomplete data. The rule for g2 on value 0 remains unresolved.

---

## Glyph g3
**Evidence:**  
- Clicking H (g3) on value 0 in step 1 flipped H itself (0→1).  
- No further g3 clicks observed in this trajectory.  

**Inferred Rule:**  
When clicking a **g3** cell:  
- **If the cell is 0**, it flips **the clicked cell itself**.  
- **If the cell is 1**, the effect is untested (no observed 1 clicks for g3 in this trajectory).  

**Uncertainty:**  
Only one g3 click (value 0) is observed. No evidence for g3 on value 1.

---

## Application Procedure
1. **Identify the clicked cell's glyph and its value (0 or 1) before the click.**  
2. **Apply the glyph-specific rule for that value:**  
   - **g1:**  
     - Value 1: Flip the cell below (if within bounds), else flip itself.  
     - Value 0: Unobserved.  
   - **g2:**  
     - Value 0: Flip the clicked cell and its immediate neighbors.  
     - Value 1: Flip the clicked cell itself.  
   - **g3:**  
     - Value 0: Flip the clicked cell itself.  
     - Value 1: Unobserved.  
3. **Clip changes at board boundaries and apply all flips simultaneously using the original board state.**  

**Note:** Rules for g1 and g2 on untested values (0 for g1, 1 for g2) and g3 on value 1 remain unresolved. Further observations are needed to confirm these rules.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill for Instance P12

## Glyph g1
**Evidence**:  
- In trajectory H04, clicking button **B** (g1) when it was **1** (before: `110100110`) caused **E** to toggle from **0 → 1** (after: `111100110`).  
- **B** is at (1,2), and **E** is directly below at (2,2).  

**Rule**:  
When a **g1** cell is **1**, clicking it toggles the **cell directly below** (if within bounds).  

**Application**:  
- Clicking a **g1** cell with value **1** will toggle the cell directly below it.  
- Unresolved: No evidence for **g1** when the cell is **0**.  

---

## Glyph g2
**Evidence**:  
- **Step 1**: Clicking **D** (g2, 1) toggled **D** (1 → 0) and **A** (1 → 0).  
- **Step 4**: Clicking **D** (g2, 0) toggled **D** (0 → 1) and **E** (0 → 1).  
- **Step 2**: Clicking **E** (g2, 1) toggled **E** (1 → 0) but **no other cells** changed.  
- **Step 3**: Clicking **A** (g2, 0) toggled **A** (0 → 1) but **no other cells** changed.  

**Rule**:  
When a **g2** cell is **1**, clicking it toggles **itself** and the **cell above** (if within bounds).  
When a **g2** cell is **0**, clicking it toggles **itself** and the **cell to the right** (if within bounds).  

**Application**:  
- Clicking a **g2** cell:  
  - If **1**, toggle **itself** and the **cell above**.  
  - If **0**, toggle **itself** and the **cell to the right**.  
- **Unresolved**: The rule for **g2** when the cell is **1** and the **cell above** is out of bounds (e.g., row 1) is not tested.  

---

## Glyph g3
**Evidence**:  
- Only one click on **C** (g3) in trajectory H04:  
  - Before: `111100110` (C = 1).  
  - After: `111100110` (no change).  

**Rule**:  
**No evidence** is available to determine the behavior of **g3** from the given trajectory.  

**Application**:  
- **Unresolved**: The transition rule for **g3** cannot be inferred from the provided data.  

---

### Summary  
- **g1**: Toggles the cell below when **1**.  
- **g2**: Toggles **itself** and the **cell above** (if 1), or **itself** and the **cell to the right** (if 0).  
- **g3**: Rule not determined by the given trajectory.  

**Uncertainty**: The rules for **g3** and edge cases for **g2** (e.g., out-of-bounds neighbors) are unresolved.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Instance P12

## Glyph g1 (Buttons B, F, I)
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1).  
**Evidence:**  
- **Trajectory H05, Step 1:** Clicking B (g1, 0) → toggled to 1.  
- **Trajectory H05, Step 3:** Clicking I (g1, 0) → toggled to 1.  
**Unresolved Case:** No evidence confirms whether clicking a g1 cell with value 1 toggles it to 0. This remains untested.  

## Glyph g3 (Buttons C, G, H)
**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1).  
**Evidence:**  
- **Trajectory H05, Step 2:** Clicking H (g3, 1) → toggled to 0.  
- **Trajectory H05, Step 4:** Clicking C (g3, 0) → toggled to 1.  
- **Trajectory H05, Step 7:** Clicking G (g3, 1) → toggled to 0.  
**Unresolved Case:** None. All observed transitions align with the toggle rule.  

## Glyph g2 (Buttons A, D, E)
**Rule:** Clicking a g2 cell toggles its value (0 ↔ 1).  
**Evidence:**  
- **Trajectory H05, Step 8:** Clicking A (g2, 0) → toggled to 1.  
**Unresolved Case:** No evidence confirms whether clicking a g2 cell with value 1 toggles it to 0. This remains untested.  

## Application Procedure
1. **Identify the glyph of the clicked cell** (from the instance's tile definitions).  
2. **Check the cell's current value** (0 or 1).  
3. **Toggle the value** (0 → 1 or 1 → 0) for the clicked cell.  
4. **Apply changes simultaneously** to the board using the original state before the click.  
5. **Ignore neighboring cells** for all glyphs in this instance (no evidence of secondary effects).  

**Uncertainty Notes:**  
- The toggle rule for g2 is inferred from a single example. Further testing is required to confirm behavior when a g2 cell is 1.  
- The rules for g1 and g3 are supported by multiple observations, but their behavior on 1s (for g1) and 1s (for g2) remains untested.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance P12

#### Glyph g1 (g1)
**Observations:**
- **Step 1:** Clicking B (g1) on 0 → B becomes 1, E (cell below) becomes 0.
- **Step 3:** Clicking B (g1) on 1 → B becomes 0, C (cell to the right) becomes 1.
- **Step 8:** Clicking F (g1) on 1 → F becomes 0 (no right neighbor to flip).

**Rule:**  
When a **g1** cell is clicked:
- If the cell is **0**, flip it to **1** and the cell **directly below** (if within bounds).
- If the cell is **1**, flip it to **0** and the cell **directly to the right** (if within bounds).

**Application:**  
Identify the cell's value before the click. Apply the corresponding flip to the cell and its neighbor (below for 0, right for 1). Clip at board boundaries.

---

#### Glyph g2 (g2)
**Observations:**
- **Step 2:** Clicking E (g2) on 0 → E becomes 1.
- **Step 4:** Clicking A (g2) on 0 → A becomes 1.
- **Step 7:** Clicking D (g2) on 1 → A, C, D flip (values 1→0).

**Rule:**  
When a **g2** cell is clicked:
- If the cell is **0**, flip it to **1** (no other changes).
- If the cell is **1**, **flips itself and other cells** (pattern unclear from limited data). The observed effect in Step 7 (flipping A, C, D) suggests a positional dependency, but **no consistent rule** can be inferred from this single example.

**Application:**  
For **0**, flip the cell to **1**. For **1**, **unknown**; further observations are required to confirm the rule.

---

#### Glyph g3 (g3)
**Observations:**
- **Step 5:** Clicking H (g3) on 0 → H becomes 1.
- **Step 6:** Clicking G (g3) on 1 → G becomes 0.

**Rule:**  
When a **g3** cell is clicked, **flip its value to the opposite** (0→1 or 1→0), regardless of its initial state.

**Application:**  
Invert the cell's value. No other cells are affected.

---

### Unresolved Cases
- **g2 (1 case):** The rule for **g2** when clicked on **1** remains **uncertain** due to insufficient data. The observed effect in Step 7 (flipping A, C, D) does not align with clear positional or directional patterns. Further trajectories are needed to confirm this behavior.  
- **g2 (0 case):** Confirmed to flip itself to **1**.  
- **g1 and g3:** Rules are **fully supported** by multiple examples.  

### Skill Summary
- **g1:** Flip self and neighbor (below for 0, right for 1).  
- **g2:** Flip self to 1 on 0; uncertain effect on 1.  
- **g3:** Invert self value.  

**Terminal reward achieved in trajectory H06** by applying these rules. Use with caution for g2's 1 case until additional data is available.
</trajectory_skill>

<trajectory_skill id="H07">


# Provisional Skill for Instance P12

## Glyph g1
**Rule**: Clicking a g1 cell flips the cell itself and the cell directly below it (if within board boundaries).  
**Evidence**:  
- **Trajectory H07, Step 1**: Clicking B (g1, value 0) flipped B and E (directly below).  
- **Trajectory H07, Step 2**: Clicking F (g1, value 0) flipped F and I (directly below).  
- **Trajectory H07, Step 5**: Clicking F (g1, value 1) flipped F and I (directly below).  

**Application**: For any g1 cell, toggle its value and the cell directly below (if exists).  

---

## Glyph g2  
**Rule**: Clicking a g2 cell flips the cell itself and the cell directly below it (if within board boundaries).  
**Evidence**:  
- **Trajectory H07, Step 3**: Clicking A (g2, value 1) flipped A and D (directly below).  
- **Trajectory H07, Step 7**: Clicking A (g2, value 0) flipped A and D (directly below).  

**Application**: For any g2 cell, toggle its value and the cell directly below (if exists).  

---

## Glyph g3  
**Rule**: Clicking a g3 cell flips only the cell itself.  
**Evidence**:  
- **Trajectory H07, Step 4**: Clicking C (g3, value 0) flipped only C.  
- **Trajectory H07, Step 6**: Clicking G (g3, value 1) flipped only G.  

**Application**: For any g3 cell, toggle its value. No neighboring cells are affected.  

---

## Unresolved Cases  
- **g1/g2 on bottom row**: No observed clicks on g1/g2 in the bottom row (e.g., I), so behavior at board boundaries is inferred but not confirmed.  
- **g3 on edge cells**: Confirmed for left (G) and top (C) edges, but not tested for right or bottom edges.  

**Note**: The rules for g1 and g2 are identical based on current evidence. Further observations would be needed to confirm if they are distinct.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Instance P12

#### **Glyph g1**
**Observations:**
- **Step 2:** Clicking **I (g1)** when it was **1** changed **I** to **0**. No other cells changed.
- **No evidence** for g1 when it is **0**.

**Rule:**
- When a **g1 cell is 1**, clicking it **flips the cell to 0**. No neighboring cells are affected.
- **Unresolved:** Behavior when a g1 cell is **0** is **untested**.

---

#### **Glyph g2**
**Observations:**
- **Step 3:** Clicking **E (g2)** when it was **0** changed **E** and **B** to **1**. 
  - **B** is directly above **E** (row 1, column 2).
  - **E** is the clicked cell (row 2, column 2).

**Rule:**
- When a **g2 cell is 0**, clicking it **flips the cell to 1** and **the cell directly above it to 1**.
- **Unresolved:** Behavior when a g2 cell is **1** is **untested**.

---

#### **Glyph g3**
**Observations:**
- **Step 1:** Clicking **H (g3)** when it was **1** changed **H** to **0**. No other cells changed.
- **Step 4:** Clicking **G (g3)** when it was **1** changed **G** and **H** to **0**.

**Rule:**
- When a **g3 cell is 1**, clicking it **flips the cell to 0** and **the cell to the right (if within bounds)** to **0**.
  - **Step 4** supports this (G → H).
  - **Step 1** contradicts this (H → no change to I). This inconsistency suggests **position-dependent behavior** or **insufficient data**.
- **Unresolved:** Behavior when a g3 cell is **0** is **untested**. The discrepancy in Step 1 and Step 4 requires further validation.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's state (0 or 1)** before the click.
3. **Apply the corresponding rule**:
   - **g1 (1 → 0):** Flip the clicked cell only.
   - **g2 (0 → 1):** Flip the clicked cell and the cell directly above.
   - **g3 (1 → 0):** Flip the clicked cell and the cell to the right (if in bounds).
4. **Clip changes at board boundaries** and apply all updates **simultaneously** using the original board state.
5. **Do not trigger chained clicks** or consider future interactions.

---

### Notes
- The **g3 rule** has **inconsistent evidence** (Step 1 vs. Step 4). Further testing is required to resolve this ambiguity.
- **Untested conditions** (g1/0, g2/1, g3/0) remain **uncertain**. The current skill applies only to the observed cases.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P12

#### **Glyph g1 Transition Rule**
**Observations**:  
- **Step 2**: Clicking **B (g1, 0)** toggled **B** (0→1).  
- **Step 5**: Clicking **B (g1, 1)** toggled **B, C, E** (1→0, 0→1, 0→1).  

**Rule**:  
- If the clicked cell is **0**, toggle **itself**.  
- If the clicked cell is **1**, toggle **itself, the cell to the right, and the cell below**.  

**Application**:  
- For a g1 cell at position (row, col):  
  - When **0**: Flip the cell's value.  
  - When **1**: Flip the cell, (row, col+1), and (row+1, col).  
  - **Boundary**: If (row+1, col) or (row, col+1) is out of bounds, ignore those positions.  

**Uncertainty**:  
- Only one example of g1 toggling adjacent cells (step 5). No evidence for other cases (e.g., left, up, or diagonal).  

---

#### **Glyph g2 Transition Rule**  
**Observations**:  
- **Step 3**: Clicking **D (g2, 0)** toggled **A, B, D** (0→1, 0→1, 0→1).  

**Rule**:  
- If the clicked cell is **0**, toggle **itself, the cell above, and the cell to the upper right**.  

**Application**:  
- For a g2 cell at position (row, col):  
  - When **0**: Flip the cell, (row-1, col), and (row-1, col+1).  
  - **Boundary**: If (row-1, col) or (row-1, col+1) is out of bounds, ignore those positions.  

**Uncertainty**:  
- Only one example (step 3). No data for g2 toggling when the cell is **1** or at edges (e.g., top row).  

---

#### **Glyph g3 Transition Rule**  
**Observations**:  
- **Step 1**: Clicking **C (g3, 0)** toggled **C** (0→1).  
- **Step 6**: Clicking **C (g3, 1)** toggled **C** (1→0).  

**Rule**:  
- Always toggle **itself**, regardless of its value (0 or 1).  

**Application**:  
- For a g3 cell: Flip its value.  

**Uncertainty**:  
- No evidence for g3 affecting neighbors. Only tested on a single cell.  

---

### Summary  
- **g1**: Toggles itself or itself + right + below, depending on its initial value.  
- **g2**: Toggles itself + above + upper right (only tested on 0).  
- **g3**: Always toggles itself.  

**Unresolved Cases**:  
- g2's behavior when clicked on a **1** or at board edges.  
- g1's behavior when clicked on a **1** at the rightmost column or bottom row.  

**Supported by**: Trajectory H09 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance P12

This skill infers the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory **H10**. Each rule is derived from observed changes in the board state during clicks. Unresolved cases are noted where evidence is insufficient to confirm a rule.

---

#### **Glyph g1: Toggle the clicked cell**
- **Evidence**:  
  - Clicking **B** (g1, value 0) toggled **B** (from 0 to 1).  
  - Clicking **I** (g1, value 1) toggled **I** (from 1 to 0).  
- **Rule**: Regardless of the clicked cell's value (0 or 1), **g1 toggles only the clicked cell itself**.  
- **Unresolved**: No evidence of boundary effects or interactions with neighbors.  

---

#### **Glyph g2: Conditional Toggle (Cell, Above, Left)**
- **Evidence**:  
  - Clicking **E** (g2, value 1) toggled **B** (above), **D** (left), and **E** (itself).  
  - Clicking **D** (g2, value 1) toggled **A** (above) and **D** (itself).  
  - Clicking **D** (g2, value 0) toggled only **D** (itself).  
- **Rule**:  
  - If the clicked **g2 cell is 1**, toggle the **cell itself**, **the cell above (if it exists)**, and **the cell to the left (if it exists)**.  
  - If the clicked **g2 cell is 0**, toggle only the **cell itself**.  
- **Unresolved**: No evidence of toggling the cell to the right or below.  

---

#### **Glyph g3: Toggle the clicked cell**
- **Evidence**:  
  - Clicking **G** (g3, value 0) toggled **G** (from 0 to 1).  
  - Clicking **C** (g3, value 0) toggled **C** (from 0 to 1).  
  - Clicking **G** (g3, value 1) toggled **G** (from 1 to 0).  
- **Rule**: Regardless of the clicked cell's value (0 or 1), **g3 toggles only the clicked cell itself**.  
- **Unresolved**: No evidence of boundary effects or interactions with neighbors.  

---

### Application Procedure
To predict the board state after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the cell's value (0 or 1) **before** the click.  
3. Apply the corresponding rule:  
   - **g1** or **g3**: Toggle the clicked cell.  
   - **g2**: If the cell is 1, toggle the cell, its **above** neighbor (if any), and its **left** neighbor (if any). If the cell is 0, toggle only the cell.  
4. Apply changes **simultaneously** using the original board state.  

**Example**:  
Clicking **E** (g2, value 1) on a 3x3 board toggles **B**, **D**, and **E**.  
Clicking **A** (g2, value 1) toggles **A** (no above or left neighbors).  

---

### Notes
- The rules are consistent with all observed transitions in trajectory **H10**.  
- No evidence supports or contradicts interactions with right or bottom neighbors for **g2**.  
- **g1** and **g3** rules are fully supported by the data.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Transition Rules for Glyphs g1, g2, g3 in Instance P12

---

#### **Glyph g1**
**Evidence**:  
- **Trajectory H11, Step 2**: Clicking **B (g1)** when its value was **1** toggled **B** and the cell **below** it (**E**).  
- **Trajectory H11, Step 5**: Clicking **I (g1)** when its value was **0** toggled **I** only.  

**Rule**:  
When a **g1** cell is clicked:  
- If the clicked cell is **1**, toggle **itself** and the **cell directly below** (if it exists).  
- If the clicked cell is **0**, toggle **itself only**.  

**Application**:  
For a g1 cell at position (row, column), check its value:  
- If **1**, flip the cell and the cell below (row+1, same column).  
- If **0**, flip the cell only.  

**Uncertainty**:  
No evidence for g1 behavior when clicking a **0** in other contexts (e.g., middle of the board), but the rule is consistent with observed steps.

---

#### **Glyph g2**
**Evidence**:  
- **Trajectory H11, Step 1**: Clicking **D (g2)** when its value was **1** toggled **D** and the cell **above** it (**A**).  
- **Trajectory H11, Step 3**: Clicking **E (g2)** when its value was **1** toggled **E** only.  

**Rule**:  
When a **g2** cell is clicked:  
- If the clicked cell is **1**, toggle **itself** and the **cell above** (if it exists) **only if it is in column 1**.  
- Otherwise, toggle **itself only**.  

**Application**:  
For a g2 cell at position (row, column):  
- If **1** and in **column 1**, flip the cell and the cell above (row-1, same column).  
- Else, flip the cell only.  

**Uncertainty**:  
The rule is inferred from two steps where g2 cells were **1**, but no evidence exists for g2 behavior when clicking a **0** or for other columns. This rule is plausible but not definitively confirmed.

---

#### **Glyph g3**
**Evidence**:  
- **Trajectory H11, Step 4**: Clicking **C (g3)** when its value was **1** toggled **C** only.  

**Rule**:  
When a **g3** cell is clicked, toggle **itself only**, regardless of its value.  

**Application**:  
For any g3 cell, flipping **only itself** when clicked.  

**Uncertainty**:  
Only one observed step (value **1**). No evidence for g3 behavior when clicking a **0**. The rule is plausible but not fully validated.

---

### Summary of Supported Rules
- **g1**: Toggles itself and the cell below (if 1), or itself only (if 0).  
- **g2**: Toggles itself and the cell above (if in column 1 and value 1), or itself only otherwise.  
- **g3**: Toggles itself only.  

**Unresolved Cases**:  
- g2 behavior when clicking a **0** or in other columns.  
- g3 behavior when clicking a **0**.  

These rules apply to the observed steps in **Trajectory H11**. Future tasks should test edge cases (e.g., g2 in column 2, g3 with value 0).
</trajectory_skill>

<trajectory_skill id="H12">


# State-Transition Skill for Instance P12

## Glyph g2
**Evidence**:  
- **Step 2**: Clicked E (g2, value 0) → toggled only E (from 0 to 1).  
- **Step 3**: Clicked E (g2, value 1) → toggled E (from 1 to 0), B (from 1 to 0), and D (from 1 to 0).  
- **Step 5**: Clicked A (g2, value 1) → toggled only A (from 1 to 0).  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell is **0**, toggle **only itself**.  
- If the cell is **1**, toggle **itself**, the **cell above** (if exists), and the **cell to the left** (if exists).  
**Application**:  
For a click on cell (row, col):  
- Check its value before the click.  
- If 0: flip only the cell.  
- If 1: flip the cell, the cell above (row-1, col), and the cell to the left (row, col-1), clipping at board boundaries.  

---

## Glyph g3  
**Evidence**:  
- **Step 1**: Clicked C (g3, value 0) → toggled only C (from 0 to 1).  
- **Step 4**: Clicked G (g3, value 1) → toggled only G (from 1 to 0).  

**Rule**:  
When a **g3** cell is clicked:  
- Toggle **only itself**, regardless of its value (0 or 1).  
**Application**:  
For any **g3** cell, flipping it alone (no neighbor effects).  

---

## Glyph g1  
**Observation**:  
No clicks on **g1** cells (B, F, I) in the trajectory.  

**Conclusion**:  
**No evidence** is available to determine the transition rule for **g1** in this trajectory.  
**Unresolved Case**: The rule for **g1** remains undetermined.  

---

## Summary  
- **g2** and **g3** rules are inferred from observed transitions.  
- **g1** requires further observations to define its rule.  
- Rules apply simultaneously using original board states, clipping at boundaries.  
- **Trajectory H12** confirms g2's value-dependent neighbor toggling and g3's self-only toggling.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs in Instance P12

#### **Glyph g1**
- **Observations**: 
  - Clicking **I** (g1) when it was `1` changed it to `0` (Trajectory H13, Step 2).
  - Clicking **B** (g1) when it was `0` changed it to `1` (Trajectory H13, Step 5).
- **Rule**: Clicking a **g1** cell toggles its value (0 ↔ 1). The transition depends only on the cell's current state and does not affect neighboring cells.
- **Application**: When a g1 cell is clicked, its value flips. This rule applies regardless of the cell's position or neighboring states.

#### **Glyph g2**
- **Observations**: 
  - No clicks on **g2** cells (A, D, E) occurred in the provided trajectory (H13). No changes to g2 cells were observed.
- **Rule**: **Unkown**. The trajectory provides no evidence to infer the transition rule for g2. Further observations are required to determine its behavior.
- **Application**: Cannot be determined from this data. Clicking g2 cells may follow a different rule (e.g., toggling neighbors, flipping self, or other logic) that is not captured here.

#### **Glyph g3**
- **Observations**: 
  - Clicking **H** (g3) when it was `1` changed it to `0` (Trajectory H13, Step 1).
  - Clicking **G** (g3) when it was `0` changed it to `1` (Trajectory H13, Step 3).
  - Clicking **C** (g3) when it was `1` changed it to `0` (Trajectory H13, Step 4).
- **Rule**: Clicking a **g3** cell toggles its value (0 ↔ 1). The transition depends only on the cell's current state and does not affect neighboring cells.
- **Application**: When a g3 cell is clicked, its value flips. This rule applies regardless of the cell's position or neighboring states.

---

### **Unresolved Cases**
- **g2**: No observed transitions for g2 cells in this trajectory. The rule for g2 cannot be inferred from the given data.
- **Boundary Behavior**: The rules for g1 and g3 do not involve neighboring cells, so boundary clipping is irrelevant for these glyphs in this case. No evidence of chained clicks or boundary-specific exceptions exists in the trajectory.

### **Summary**
- **g1** and **g3** toggle their own value on click.
- **g2** requires additional data to determine its rule.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P12

#### **Glyph g1**  
**Observations**:  
- Clicking **F** (g1, 1) toggles **F** and **I** (cell below).  
- Clicking **I** (g1, 1) toggles only **I** (no cell below).  

**Rule**:  
When a **g1** cell is clicked and its value is **1**, it toggles **itself** and the **cell directly below** (if within bounds).  

**Application**:  
- For a cell at position (row, col), clicking it (if value is 1) toggles (row, col) and (row+1, col).  
- Example: Clicking **F** (row 2, col 3) toggles **F** and **I** (row 3, col 3).  

---

#### **Glyph g3**  
**Observations**:  
- Clicking **G** (g3, 1) toggles only **G** (no left neighbor).  
- Clicking **H** (g3, 1) toggles only **H** (no left neighbor change observed).  
- Clicking **C** (g3, 1) toggles **C** and **B** (left neighbor).  

**Rule**:  
When a **g3** cell is clicked and its value is **1**, it toggles **itself** and the **cell to the left** (if within bounds).  

**Application**:  
- For a cell at position (row, col), clicking it (if value is 1) toggles (row, col) and (row, col-1).  
- Example: Clicking **C** (row 1, col 3) toggles **C** and **B** (row 1, col 2).  

**Uncertainty**:  
The rule for **g3** is supported by the **C** click but **contradicted** by the **H** click (no left neighbor change). This may indicate a **position-dependent** rule (e.g., top-row vs. bottom-row behavior), but the evidence is insufficient to confirm this.  

---

#### **Glyph g2**  
**Observations**:  
- No clicks on **g2** cells in the provided trajectory.  

**Rule**:  
**Unknown**. No data from this trajectory to infer **g2** behavior.  

---

### Summary  
- **g1**: Toggle self and cell below (if exists) when clicked on a 1.  
- **g3**: Toggle self and left neighbor (if exists) when clicked on a 1. **Uncertainty**: Inconsistent behavior for bottom-row g3 cells.  
- **g2**: No observed behavior.  

**Application**: Use the above rules for g1 and g3. For g2, avoid assumptions without further data.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance P12

#### Glyph g1
**Evidence:**
- Clicking **B** (g1, value 0) toggled **B**, **C**, and **E**.
- Clicking **I** (g1, value 0) toggled **I** (no right or below cells to toggle).

**Rule:**  
When a **g1** cell is clicked and its value is **0**, it toggles **itself**, the **cell to the right**, and the **cell below** (if within bounds).  
**Application:**  
- For a 3×3 grid, clicking a g1 cell at position (r, c) with value 0 will toggle:  
  - (r, c) itself  
  - (r, c+1) if c < 3  
  - (r+1, c) if r < 3  

**Unresolved:**  
No evidence for g1 when clicked on 1.

---

#### Glyph g2
**Evidence:**
- Clicking **D** (g2, value 1) toggled **E** (cell to the right).  
- Clicking **A** (g2, value 1) toggled **A** (itself).  

**Rule:**  
There is **inconsistent evidence** for g2. Clicking a **g2** cell with value **1** toggles **the cell to the right** in one case (D), but toggles **itself** in another (A).  
**Application:**  
- If the rule is toggling the **cell to the right** (as in the first case), then clicking a g2 cell with value 1 toggles the cell to the right (if within bounds).  
- However, the second case contradicts this. This discrepancy suggests a **potential error in analysis** or **position-dependent behavior**, which is not supported by the problem's assertion that all same-glyph buttons share the same rule.  

**Unresolved:**  
The rule for g2 when clicked on 1 is **uncertain** due to conflicting observations.

---

#### Glyph g3
**Evidence:**
- Clicking **G** (g3, value 0) toggled **G**.  
- Clicking **H** (g3, value 1) toggled **H**.  
- Clicking **C** (g3, value 0) toggled **C**.  

**Rule:**  
When a **g3** cell is clicked, it **toggles itself**, regardless of its value (0 or 1).  
**Application:**  
- Clicking any g3 cell toggles its own value.  

**Unresolved:**  
No evidence for g3 when clicked on 1 (but all observed cases support toggling itself).  

---

### Summary
- **g1**: Toggle self, right, and below when clicked on 0 (confirmed by H15 steps 2 and 4).  
- **g3**: Toggle self always (confirmed by H15 steps 3, 6, and 7).  
- **g2**: Inconsistent behavior (H15 steps 1 and 5). The rule for g2 when clicked on 1 is **unresolved**; further observations are needed.  

**Note:** The observed behavior for g2 may indicate a position-dependent rule, which contradicts the problem's premise. This skill is provisional and should be validated with additional data.
</trajectory_skill>

<trajectory_skill id="H16">


# Transition Rules for Glyphs in Instance P12

## Glyph g1 (Buttons: B, F, I)
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicking I (g1, value 0) → I becomes 1.  
- **Step 4:** Clicking I (g1, value 1) → I becomes 0.  
**Application:** Toggle the clicked cell only, regardless of its value.  

## Glyph g2 (Buttons: A, D, E)
**Rule:**  
- If the clicked g2 cell is **0**, toggle it and the cell **directly above** (row-1, same column).  
- If the clicked g2 cell is **1**, toggle it and the cell **diagonally up-right** (row-1, column+1).  
**Evidence:**  
- **Step 2:** Clicking E (g2, value 1) → E becomes 0 and C (diagonally up-right) becomes 0.  
- **Step 5:** Clicking D (g2, value 0) → D becomes 1 and A (directly above) becomes 1.  
**Application:**  
1. Check the value of the clicked g2 cell.  
2. Toggle the cell itself.  
3. If the cell is 0, toggle the cell above (clip at boundaries).  
4. If the cell is 1, toggle the cell diagonally up-right (clip at boundaries).  

## Glyph g3 (Buttons: C, G, H)
**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Evidence:**  
- **Step 3:** Clicking C (g3, value 1) → C becomes 0.  
- **Step 7:** Clicking G (g3, value 0) → G becomes 1.  
**Application:** Toggle the clicked cell only, regardless of its value.  

---

### Unresolved Cases
- **g2 boundary behavior:** No evidence of clicks at edges (e.g., row 1 or column 3) to confirm clipping.  
- **g1/g3 consistency:** No evidence of chained interactions or overlapping rules.  
- **Glyph-specific exceptions:** No observations of g1 or g3 affecting neighbors, but single-trajectory data limits certainty.  

**Note:** These rules are inferred from the provided trajectory. Repeated testing on other boards is needed to confirm robustness.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P12: Glyph Transition Rules

## Glyph g1
**Observed Rule**:  
- When clicked on a **0**, toggles **itself** (no neighbors).  
- When clicked on a **1**, toggles **itself**, the **cell to the right**, and the **cell below**.  

**Evidence**:  
- **Step 1**: Clicking B (g1, value 0) changed only B (from 0 → 1).  
- **Step 4**: Clicking B (g1, value 1) changed B (1 → 0), C (0 → 1), and E (0 → 1).  

**Application**:  
- Identify the clicked cell's value before the click.  
- If 0: toggle only the cell.  
- If 1: toggle the cell, its right neighbor, and its downward neighbor (clip at board boundaries).  

---

## Glyph g2
**Observed Rule**:  
- When clicked on a **1**, toggles **itself** and the **cell above**.  

**Evidence**:  
- **Step 2**: Clicking D (g2, value 1) changed D (1 → 0) and A (1 → 0).  

**Unresolved Cases**:  
- No observations for g2 clicked on **0**. Cannot confirm behavior for 0.  

**Application**:  
- If the clicked cell is **1**, toggle itself and the cell above (if exists).  
- If the cell is **0**, rule is **unknown** (no data in this trajectory).  

---

## Glyph g3
**Observed Rule**:  
- When clicked on a **0**, toggles **itself** (no neighbors).  

**Evidence**:  
- **Step 3**: Clicking H (g3, value 0) changed only H (0 → 1).  

**Unresolved Cases**:  
- No observations for g3 clicked on **1**. Cannot confirm behavior for 1.  

**Application**:  
- If the clicked cell is **0**, toggle only itself.  
- If the cell is **1**, rule is **unknown** (no data in this trajectory).  

---

## Notes
- Rules apply **simultaneously** using the **original board state**.  
- Changes are **clipped at board boundaries** (e.g., no wrap-around).  
- **No chained clicks** are triggered (e.g., toggling a neighbor does not automatically trigger further clicks).  
- **Terminal reward** depends on matching the goal, but individual steps are evaluated independently.  

**Unresolved Cases**:  
- g2 and g3 behavior when clicked on **0** or **1** (respectively) is not tested in this trajectory. Alternative explanations are possible.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance P12

This skill infers the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory H18. Observations are grounded in the changes to the board after each click, with uncertainty noted where evidence is incomplete.

---

#### **Glyph g1**
**Evidence:**  
- **Click B (0 → 1):**  
  Initial state: `B=0` (g1). After clicking, `B=1`.  
- **Click F (1 → 0):**  
  Initial state: `F=1` (g1). After clicking, `F=0`.  

**Rule:**  
Clicking a **g1** cell toggles its state (0 → 1 or 1 → 0).  

**Application:**  
- When a **g1** cell is clicked, its value is flipped.  
- No neighboring cells are affected (based on observed changes in H18).  

---

#### **Glyph g2**
**Evidence:**  
- **Click A (0 → 1):**  
  Initial state: `A=0` (g2). After clicking, `A=1`.  
- **Click E (0 → 1):**  
  Initial state: `E=0` (g2). After clicking, `E=1`.  

**Rule:**  
Clicking a **g2** cell with value **0** toggles it to **1**.  
- **Unconfirmed:** The effect of clicking a **g2** cell with value **1** is not observed in H18.  

**Application:**  
- Click a **g2** cell with value **0** to flip it to **1**.  
- No evidence for behavior when the cell is **1**.  

---

#### **Glyph g3**
**Evidence:**  
- **Click G (0 → 1):**  
  Initial state: `G=0` (g3). After clicking, `G=1`.  
- **Click C (0 → 1):**  
  Initial state: `C=0` (g3). After clicking, `C=1`.  

**Rule:**  
Clicking a **g3** cell with value **0** toggles it to **1**.  
- **Unconfirmed:** The effect of clicking a **g3** cell with value **1** is not observed in H18.  

**Application:**  
- Click a **g3** cell with value **0** to flip it to **1**.  
- No evidence for behavior when the cell is **1**.  

---

### **Notes on Uncertainty**  
- All observed changes in H18 involved only the **clicked cell** itself, not neighboring cells. This contradicts the problem's mention of "neighboring cells" in the rules but aligns with the data.  
- The rules for **g2** and **g3** when clicked on **1** are **untested** in this trajectory.  
- The rule for **g1** is fully supported by two transitions (0 → 1 and 1 → 0).  

### **Usage**  
To apply this skill:  
1. Identify the glyph of the clicked cell.  
2. Check its current value (0 or 1).  
3. Apply the corresponding rule:  
   - **g1:** Toggle the cell's value.  
   - **g2/g3:** If the cell is **0**, toggle it to **1**.  
   - **g2/g3:** If the cell is **1**, the rule is **unconfirmed** (do not assume behavior).  

This skill is specific to the observed behavior in H18 and may require further testing for completeness.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P12

#### Glyph g1
**Observations**:  
- Clicking **F (g1)** when it was `1` toggled itself and the cell **below** (I).  
  - Before: `F=1, I=0` → After: `F=0, I=1`.

**Rule**:  
When a **g1** cell is clicked and its value is **1**, toggle **itself** and the **cell directly below** (if it exists).  

**Application**:  
- Identify the clicked cell's position.  
- If the cell's value is `1`, toggle it and the cell in the same column, one row below (clip at board boundaries).  
- No other cells are affected.  

**Evidence**:  
- Trajectory H19, Step 3: Clicking **F (g1)** changed `F` and `I`.  

---

#### Glyph g2
**Observations**:  
- Clicking **E (g2)** when it was `1` toggled itself and the **cell to the left** (D).  
  - Before: `E=1, D=1` → After: `E=0, D=0`.  
- Clicking **D (g2)** when it was `1` toggled itself and the **cell above** (A).  
  - Before: `D=1, A=1` → After: `D=0, A=0`.  
- Clicking **D (g2)** when it was `0` toggled itself and the **cell above** (A).  
  - Before: `D=0, A=0` → After: `D=1, A=1`.  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell's value is **1**, toggle **itself** and the **cell to the left** (if it exists).  
- If the cell's value is **0**, toggle **itself** and the **cell above** (if it exists).  

**Application**:  
- Identify the clicked cell's position and value.  
- If value is `1`, toggle itself and the cell to the left (clip at board boundaries).  
- If value is `0`, toggle itself and the cell above (clip at board boundaries).  

**Evidence**:  
- Trajectory H19, Steps 1, 2, 4: Clicking **E (g2)** and **D (g2)** with different values toggled distinct neighbors.  

---

#### Glyph g3
**Observations**:  
- Clicking **G (g3)** when it was `1` toggled **only itself**.  
  - Before: `G=1` → After: `G=0`.  

**Rule**:  
Insufficient evidence to determine a definitive rule.  
- Only one click on a **g3** cell was observed, and it toggled itself.  
- No information on how neighboring cells are affected or behavior when the cell is `0`.  

**Application**:  
- Cannot reliably predict transitions for **g3** without further observations.  

**Evidence**:  
- Trajectory H19, Step 5: Clicking **G (g3)** toggled itself.  

---

### Summary  
- **g1** and **g2** have clear rules based on observed transitions.  
- **g3** remains unresolved due to limited data.  
- Apply rules for **g1** and **g2** as described, and avoid assumptions for **g3**.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P12

#### Glyph g1
**Observed Behavior**:  
- When a **g1 cell is clicked and its value is 0**, it toggles **itself** and the **cell directly below**.  
  - Example: Clicking **B (g1, 0)** in the trajectory toggles **B** (0→1) and **E** (1→0).  
- No evidence for behavior when a g1 cell is 1.  

**Application Procedure**:  
- Clicking a g1 cell with value 0 toggles the cell itself and the cell directly below (if within bounds).  

**Supporting Evidence**:  
- Trajectory H20, Step 3: Clicking **B (g1, 0)** toggled B and E.  

---

#### Glyph g2
**Observed Behavior**:  
- When a **g2 cell is clicked and its value is 0**, it toggles **itself** and the **cell above** (if within bounds).  
  - Example: Clicking **D (g2, 0)** toggles **D** (0→1) and **A** (0→1).  
- When a **g2 cell is clicked and its value is 1**, it has **no effect**.  
  - Example: Clicking **A (g2, 1)** in the trajectory had no effect.  
- **Uncertainty**: Step 4 (clicking **E (g2, 0)**) only toggled E, not B (the cell above). This contradicts the rule. However, this may indicate a boundary condition or an unobserved variation.  

**Application Procedure**:  
- Clicking a g2 cell with value 0 toggles the cell itself and the cell above (if within bounds).  
- Clicking a g2 cell with value 1 has no effect.  

**Supporting Evidence**:  
- Trajectory H20, Step 1: Clicking **D (g2, 0)** toggled D and A.  
- Trajectory H20, Steps 2 and 5: Clicking **A (g2, 1)** had no effect.  

---

#### Glyph g3
**Observed Behavior**:  
- When a **g3 cell is clicked and its value is 0**, it toggles **itself** and the **diagonally opposite bottom-right cell** (if within bounds).  
  - Example: Clicking **C (g3, 0)** toggles **C** (0→1) and **I** (1→0).  

**Application Procedure**:  
- Clicking a g3 cell with value 0 toggles the cell itself and the diagonally opposite bottom-right cell (if within bounds).  

**Supporting Evidence**:  
- Trajectory H20, Step 6: Clicking **C (g3, 0)** toggled C and I.  

---

### Unresolved Cases
- **g2**: The rule for g2 is partially supported but inconsistent in Step 4 (clicking **E (g2, 0)**). This may indicate a boundary condition or an unobserved rule variant.  
- **g1 and g3**: No evidence for behavior when the clicked cell is 1.  

### Final Notes
The rules for g1 and g3 are well-supported by the trajectory. For g2, the observed behavior is partially consistent, but further testing is needed to resolve the discrepancy.
</trajectory_skill>