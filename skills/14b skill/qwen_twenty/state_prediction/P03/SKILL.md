<trajectory_skill id="H01">


# State-Transition Rules for Instance P03

## Glyph g1
**Evidence**: Clicking buttons with glyph g1 (B, H, I) in the trajectory only flips the clicked cell.  
- **Step 3**: Clicking I (g1, value 1) → I becomes 0.  
- **Step 5**: Clicking H (g1, value 1) → H becomes 0.  
**Rule**: Clicking a g1 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Glyph g2
**Evidence**: Clicking buttons with glyph g2 (A, C, F) only flips the clicked cell.  
- **Step 4**: Clicking C (g2, value 0) → C becomes 1.  
**Rule**: Clicking a g2 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Glyph g3
**Evidence**: Clicking buttons with glyph g3 (D, E, G) only flips the clicked cell.  
- **Step 1**: Clicking E (g3, value 1) → E becomes 0.  
- **Step 2**: Clicking G (g3, value 0) → G becomes 1.  
- **Step 7**: Clicking D (g3, value 1) → D becomes 0.  
**Rule**: Clicking a g3 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Application Procedure
For any button click:  
1. Identify the glyph of the clicked cell.  
2. Flip the value of the clicked cell (0 ↔ 1).  
3. No other cells are modified.  

**Uncertainty**: The observed data does not provide evidence of neighbor effects for any glyph. Rules involving neighbors remain untested.
</trajectory_skill>

<trajectory_skill id="H02">


# State-Transition Rules for Glyphs in Instance P03

## Glyph g1
**Evidence**:  
- Clicking **B** (g1) on 0 → flipped B from 0→1 (Trajectory H02, Step 2).  
- Clicking **I** (g1) on 0 → flipped I from 0→1 (Trajectory H02, Step 3).  
- Clicking **B** (g1) on 1 → flipped B from 1→0 (Trajectory H02, Step 6).  
- Clicking **I** (g1) on 1 → flipped I from 1→0 (Trajectory H02, Step 7).  

**Rule**:  
When a **g1** cell is clicked, it **flips its own value (0↔1)**. No neighbors are affected. This applies regardless of the original value (0 or 1).

---

## Glyph g2
**Evidence**:  
- Clicking **C** (g2) on 1 → flipped C from 1→0 and its **left neighbor B** from 1→0 (Trajectory H02, Step 4).  

**Rule**:  
When a **g2** cell is clicked **on a 1**, it **flips its own value (1→0)** and **flips its left neighbor**.  
- **Uncertainty**: No observations of g2 clicked on 0. The behavior for 0 is untested and could differ.

---

## Glyph g3
**Evidence**:  
- Clicking **G** (g3) on 0 → flipped G from 0→1 (Trajectory H02, Step 1).  
- Clicking **D** (g3) on 1 → flipped D from 1→0 (Trajectory H02, Step 5).  

**Rule**:  
When a **g3** cell is clicked, it **flips its own value (0↔1)**. No neighbors are affected. This applies regardless of the original value (0 or 1).

---

## Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3) and its **original value (0 or 1)**.  
2. **Apply the rule for the glyph**:  
   - **g1**: Flip the clicked cell.  
   - **g2**: If clicked on 1, flip the clicked cell and its **left neighbor**.  
   - **g3**: Flip the clicked cell.  
3. **Update the board simultaneously** using the original state before any changes.  
4. **Clip updates at board boundaries** (e.g., no neighbor for leftmost column).  

**Note**: The rule for **g2** on 0 is **untested** in this trajectory. If observed elsewhere, it may differ.
</trajectory_skill>

<trajectory_skill id="H03">


# State-Transition Rules for Glyphs g1, g2, and g3

## Glyph g1 (Observed in Button B, H, I)
- **Evidence**: Only one click on a g1 cell (button B) was recorded in the trajectory. The clicked cell (B) was originally `0` and flipped to `1` when clicked. No neighboring cells changed.
- **Rule**: When a g1 cell is clicked and its original value is `0`, it flips to `1`. The effect is limited to the clicked cell itself. No data exists for g1 cells with original value `1` in this trajectory, so the rule for `1` remains untested.
- **Application**: Clicking a g1 cell with original value `0` flips it to `1`. For g1 cells with original value `1`, the effect is unknown based on this data.

## Glyph g2 (Observed in Buttons A, C, F)
- **Evidence**: Clicks on g2 cells (A, C, F) occurred in the trajectory. 
  - Clicking F (original `0`) flipped it to `1`.
  - Clicking A (original `1`) flipped it to `0`.
  - No neighboring cells changed in any of these cases.
- **Rule**: When a g2 cell is clicked, it flips its value (0→1 or 1→0), regardless of its original state. The effect is limited to the clicked cell itself.
- **Application**: Clicking any g2 cell toggles its value. Neighboring cells are unaffected.

## Glyph g3 (Observed in Buttons D, E, G)
- **Evidence**: Clicks on g3 cells (D, E, G) occurred in the trajectory. 
  - Clicking D (original `1`) flipped it to `0`.
  - Clicking D again (original `0`) flipped it to `1`.
  - Clicking E (original `1`) flipped it to `0`.
  - Clicking G (original `0`) flipped it to `1`.
  - No neighboring cells changed in any of these cases.
- **Rule**: When a g3 cell is clicked, it flips its value (0→1 or 1→0), regardless of its original state. The effect is limited to the clicked cell itself.
- **Application**: Clicking any g3 cell toggles its value. Neighboring cells are unaffected.

## Summary of Rules
- **All glyphs (g1, g2, g3)**: Clicking a cell with any of these glyphs toggles its value (0→1 or 1→0), regardless of its original state.
- **No neighbor effects**: In all observed cases, only the clicked cell changed. No evidence of neighbor interactions exists in the provided trajectory.
- **Unresolved Cases**: For g1, the rule for original value `1` is untested. For all glyphs, the absence of neighbor effects in the data does not rule out potential interactions in other scenarios.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P03

#### **Glyph g1**
**Evidence:**
- Clicking **g1** on **0** flips only the clicked cell (e.g., step 2: B from 0→1).
- Clicking **g1** on **1** flips the clicked cell, the cell to the **right**, and the cell **below** (e.g., step 3: B from 1→0, C from 0→1, E from 1→0; step 6: H from 1→0, I from 1→0).

**Rule:**  
When a **g1** button is clicked:
- If the clicked cell is **0**, flip only the clicked cell.
- If the clicked cell is **1**, flip the clicked cell, the cell to the **right**, and the cell **below** (clipping at board boundaries).

#### **Glyph g2**
**Evidence:**
- Clicking **g2** on **0** flips only the clicked cell (e.g., step 1: A from 0→1).
- Clicking **g2** on **1** flips only the clicked cell (e.g., step 4: A from 1→0).

**Rule:**  
When a **g2** button is clicked:
- Flip only the clicked cell, regardless of its value (0 or 1).

#### **Glyph g3**
**Evidence:**
- Clicking **g3** on **0** flips only the clicked cell (e.g., step 5: E from 0→1).
- No observations of **g3** being clicked on **1**.

**Rule:**  
When a **g3** button is clicked:
- If the clicked cell is **0**, flip only the clicked cell.
- If the clicked cell is **1**, the effect is **uncertain** due to insufficient evidence. Assume it may flip the clicked cell, but this requires further testing.

---

### Application Procedure
1. **Identify the clicked cell's glyph and its pre-click value (0 or 1).**
2. **Apply the corresponding rule:**
   - **g1**: Flip the clicked cell and its right/below neighbors (if they exist) when the clicked cell is **1**.
   - **g2**: Flip only the clicked cell, regardless of its value.
   - **g3**: Flip only the clicked cell if it is **0**; behavior for **1** is uncertain.
3. **Update the board simultaneously using the original values.**
4. **Clip changes at board boundaries (e.g., no cell below row 3 or right of column 3).**

---

### Notes on Uncertainty
- **g3** lacks data for clicks on **1**. The rule for **g3** is only partially confirmed.
- All rules apply independently of the goal and remaining clicks.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked:
  - If the clicked cell is **0**, it flips to **1**. No neighbors are affected.
  - If the clicked cell is **1**, the rule is **not tested** in the provided trajectory.
- **Evidence**:
  - Step 7 (clicking H): H was **0** before the click and became **1**. No other cells changed. This confirms the rule for `g1` when clicked on **0**.
- **Uncertainty**: The rule for `g1` when clicked on **1** is **untested** in this instance.

---

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked:
  - If the clicked cell is **0**, it flips to **1**. No neighbors are affected.
  - If the clicked cell is **1**, it flips to **0**, and its **up** and **left** neighbors are also flipped.
- **Evidence**:
  - Step 3 (clicking F): F was **0** before the click and became **1**. No other cells changed. Confirms the rule for `g2` when clicked on **0**.
  - Step 6 (clicking F): F was **1** before the click and became **0**. Its **up** neighbor (C) and **left** neighbor (E) were also flipped from **1** to **0**. This supports the rule for `g2` when clicked on **1**.
- **Uncertainty**: Step 5 (clicking A) contradicts this rule, as A was **0** before the click but remained **0** after. This suggests either an error in the trajectory or an unobserved condition (e.g., boundary clipping).

---

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked:
  - If the clicked cell is **1**, it flips to **0**, and its **right** neighbor is also flipped.
- **Evidence**:
  - Step 2 (clicking D): D was **1** before the click and became **0**. Its **right** neighbor (E) was **1** and became **0**. This supports the rule.
  - Step 4 (clicking D): D was **1** before the click and became **0**. Its **right** neighbor (E) was **0** and became **1**. This confirms the rule, as the right neighbor flips regardless of its original value.
  - Step 1 (clicking G): G was **1** before the click and became **0**. Its **right** neighbor (H) was **0** and remained **0**. This contradicts the rule, suggesting a possible boundary clipping or an unobserved condition.
- **Uncertainty**: Step 1 shows inconsistency. The rule may only apply when the **right** neighbor exists within the board boundaries, but this is not explicitly confirmed.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1** on **0**: Flip the clicked cell.
   - For **g2** on **0**: Flip the clicked cell.
     - For **g2** on **1**: Flip the clicked cell and its **up** and **left** neighbors.
   - For **g3** on **1**: Flip the clicked cell and its **right** neighbor (if within bounds).
4. **Clip at board boundaries** (ignore out-of-bounds neighbors).
5. **Update the board state** using the original values of all cells before the click.

---

### **Unresolved Cases**
- **g1 on 1**: No observed examples.
- **g3 on 1 (step 1)**: Inconsistent behavior (no neighbor flip).
- **g2 on 0 (step 5)**: Contradicts the rule (no flip observed). May require further testing.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P03

#### Glyph g1
- **Observations**: Clicking a g1 cell (e.g., button I in step 3) flips only the clicked cell, regardless of its original value (0 or 1). No neighbors are affected.
- **Rule**: When a g1 cell is clicked, it flips itself. No other cells are modified.
- **Supporting Evidence**: 
  - Step 3: Clicking I (g1, value 0) flips it to 1. No other changes.
- **Application**: Clicking any g1 cell toggles its value (0 ↔ 1) and leaves all other cells unchanged.

#### Glyph g2
- **Observations**: 
  - Clicking a g2 cell with value **1** (e.g., button F in step 1) flips itself and its **up** and **left** neighbors. 
  - Clicking a g2 cell with value **0** (e.g., button A in step 4) flips only itself.
  - **Conflict**: Clicking F (g2, value 1) in step 5 had no effect, contradicting the rule. This may indicate an edge case (e.g., boundary conditions) or an unobserved rule variation.
- **Rule**: 
  - If the clicked g2 cell is **1**, flip itself and its **up** and **left** neighbors. 
  - If the clicked g2 cell is **0**, flip only itself.
- **Supporting Evidence**: 
  - Step 1: Clicking F (g2, 1) flips F (1→0), C (1→0), and E (0→1).
  - Step 4: Clicking A (g2, 0) flips A (0→1) with no other changes.
- **Application**: When clicking a g2 cell, check its value. If 1, flip itself and up/left neighbors (clipping at boundaries). If 0, flip only itself.

#### Glyph g3
- **Observations**: Clicking a g3 cell (e.g., button E in step 2) flips only the clicked cell, regardless of its original value (0 or 1). No neighbors are affected.
- **Rule**: When a g3 cell is clicked, it flips itself. No other cells are modified.
- **Supporting Evidence**: 
  - Step 2: Clicking E (g3, 1) flips it to 0. No other changes.
- **Application**: Clicking any g3 cell toggles its value (0 ↔ 1) and leaves all other cells unchanged.

---

### Unresolved Cases
- **g2 Inconsistency**: Step 5 (clicking F, g2, value 1) produced no changes, conflicting with the observed rule. This may require further data or clarification on boundary conditions or additional rules not captured by the current trajectory.
- **Neighbor Rules for g2**: The rule for g2 when clicked with value 1 assumes flipping up and left neighbors, but this needs verification in other scenarios. The current evidence is limited to one successful and one conflicting case.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for Instance P03

## Glyph g1
**Evidence**: Clicking g1 (buttons B, H, I) triggers specific neighbor updates based on the clicked cell's value:
- **When clicked cell is 1**: Flip the clicked cell and its **right** and **down** neighbors.  
  - Example: Clicking B (1) flipped B, C (right), and E (down).  
  - Example: Clicking H (1) flipped H and I (right).  
- **When clicked cell is 0**: Flip the clicked cell only.  
  - Example: Clicking H (0) flipped H to 1, with no neighbor changes.

**Application**:  
When a g1 button is clicked:  
1. Check the clicked cell's original value (0 or 1).  
2. If 1: Flip the clicked cell and its **right** and **down** neighbors (if within bounds).  
3. If 0: Flip the clicked cell only.  

**Uncertainty**: No evidence for other neighbor stencils (e.g., left/up) for g1.  

---

## Glyph g2
**Evidence**: Clicking g2 (buttons A, C, F) only flips the clicked cell itself, with no neighbor changes.  
- Example: Clicking A (1) flipped A to 0, with no other changes.  

**Application**:  
When a g2 button is clicked:  
1. Flip the clicked cell regardless of its original value.  
2. No neighbor updates are triggered.  

**Uncertainty**: Only one observed click (A) for g2. No data on neighbor interactions.  

---

## Glyph g3
**Evidence**: Clicking g3 (buttons D, E, G) sometimes flips the clicked cell when it is 1, but other times has no effect.  
- Example: Clicking E (1) flipped E to 0 (step 5), but clicking E (1) again had no effect (step 7).  
- Example: Clicking D (1) had no effect (step 6).  

**Application**:  
When a g3 button is clicked:  
1. If the clicked cell is **1**, flip it.  
2. If the clicked cell is **0**, no change.  

**Uncertainty**: Inconsistent results for g3 (steps 5, 6, 7). Likely missing data or boundary conditions.  

---

## Summary
- **g1**: Conditional flips for right/down neighbors based on clicked cell value.  
- **g2**: Always flips the clicked cell only.  
- **g3**: Flips the clicked cell if it is 1, but observed behavior is inconsistent.  

**Cited Trajectory**: H07 (steps 1–8).  
**Unresolved Cases**: g3's rule requires further observations.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, g3 in Instance P03

---

#### **Glyph g1**  
**Evidence from Trajectory H08:**  
- **Clicked on 0:**  
  - Example: Step 2 (clicking B, which was 0).  
  - **Effect:** Only the clicked cell (B) flips from 0 → 1. No neighbors changed.  
- **Clicked on 1:**  
  - Example: Step 3 (clicking B, which was 1).  
  - **Effect:** The clicked cell (B) flips from 1 → 0. Neighbors to the **right (C)** and **down (E)** also flip.  
  - **Rule:** When a g1 cell is 1, it flips itself, its right neighbor, and its down neighbor.  

**Application Procedure:**  
1. Identify the clicked g1 cell's original value (0 or 1).  
2. If 0: Flip only the clicked cell.  
3. If 1: Flip the clicked cell, its right neighbor, and its down neighbor.  
4. Apply changes simultaneously using the original board state.  

---

#### **Glyph g3**  
**Evidence from Trajectory H08:**  
- **Clicked on 1:**  
  - Example: Steps 1 and 4 (clicking E, which was 1).  
  - **Effect:** Only the clicked cell (E) flips from 1 → 0. No neighbors changed.  
- **Clicked on 0:**  
  - **No observed data** in the trajectory.  

**Application Procedure:**  
1. Identify the clicked g3 cell's original value (0 or 1).  
2. If 1: Flip only the clicked cell.  
3. If 0: **Unknown**—no observations in this trajectory.  

---

#### **Glyph g2**  
**Evidence from Trajectory H08:**  
- **No clicks on g2 cells (A, C, F)** in the recorded trajectory.  
- **No observed data** for g2.  

**Application Procedure:**  
- **Rules for g2 are unknown** based on the provided trajectory.  

---

### **Unresolved Cases**  
- **g3 (0):** No examples of clicking a g3 cell that was 0.  
- **g2:** No examples of clicking any g2 cell.  

### **Citations**  
- Trajectory H08: Steps 1–5 show transitions for g1 (B, H) and g3 (E).  

This skill is grounded in the observed transitions for g1 and g3, but g2 remains undetermined due to lack of data.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill for Instance P03: State-Transition Rules for Glyphs

## Glyph g1 (Observed in Button H)
**Rule**: When clicked and the cell is `1`, flip the clicked cell and its **right neighbor**.  
**Evidence**:  
- Trajectory H09, Step 1: Clicking **H (g1)** (value `1`) flipped **H** (from `1` to `0`) and its **right neighbor I** (from `0` to `1`).  
**Unresolved Cases**:  
- No observations for g1 clicked when the cell is `0`. The rule does not apply to this scenario.

---

## Glyph g2 (Observed in Button C)
**Rule**: When clicked and the cell is `0`, flip the clicked cell.  
**Evidence**:  
- Trajectory H09, Step 3: Clicking **C (g2)** (value `0`) flipped **C** (from `0` to `1`).  
**Unresolved Cases**:  
- No observations for g2 clicked when the cell is `1`. The rule does not apply to this scenario.

---

## Glyph g3 (Observed in Buttons D, E, G)
**Rule**: When clicked, **always flip the clicked cell**, regardless of its original value.  
**Evidence**:  
- Trajectory H09, Steps 2, 4, and 5:  
  - Step 2: Clicking **D (g3)** (value `1`) flipped **D** (from `1` to `0`).  
  - Step 4: Clicking **G (g3)** (value `1`) flipped **G** (from `1` to `0`).  
  - Step 5: Clicking **D (g3)** (value `0`) flipped **D** (from `0` to `1`).  
**Unresolved Cases**:  
- No evidence of neighbor effects for g3. The rule explicitly excludes neighbor changes.

---

## Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** of the clicked cell (before the click).  
3. **Apply the rule**:  
   - **g1**: If the cell was `1`, flip it and its right neighbor.  
   - **g2**: If the cell was `0`, flip it.  
   - **g3**: Always flip the cell.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at board boundaries** (e.g., no neighbor exists beyond the grid).  

**Note**: Rules for g1 and g2 are based on single observations. Further testing is needed to confirm behavior for untested conditions (e.g., g1 clicked on `0`, g2 clicked on `1`).
</trajectory_skill>

<trajectory_skill id="H10">


# Skill for Instance P03

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` flips the clicked cell itself, regardless of its original value (0 or 1).  
**Evidence**:  
- **Trajectory H10, Step 1**: Clicking `I` (g1, value 0) flipped it to 1.  
- **Trajectory H10, Step 5**: Clicking `H` (g1, value 0) flipped it to 1.  
- **Trajectory H10, Step 6**: Clicking `B` (g1, value 0) flipped it to 1.  
- **Trajectory H10, Step 8**: Clicking `H` (g1, value 1) flipped it to 0.  
**Unresolved Cases**: No data on neighbor interactions for `g1`.  

---

## Glyph g2
**Rule**: When a cell with glyph `g2` is clicked **and its original value is 1**, it flips:  
1. The clicked cell itself.  
2. The left neighbor (if it exists).  
3. The cell directly above (if it exists).  
**Evidence**:  
- **Trajectory H10, Step 2**: Clicking `C` (g2, value 1) flipped `C` (to 0) and its left neighbor `B` (to 0).  
- **Trajectory H10, Step 7**: Clicking `F` (g2, value 1) flipped `F` (to 0), its left neighbor `E` (to 0), and the cell above it `C` (to 1).  
- **Trajectory H10, Step 4**: Clicking `A` (g2, value 1) flipped `A` (to 0) with no left or above neighbors to affect.  
**Unresolved Cases**: No data on `g2` clicked on 0.  

---

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked **and its original value is 0**, it flips itself.  
**Evidence**:  
- **Trajectory H10, Step 3**: Clicking `D` (g3, value 0) flipped it to 1.  
**Unresolved Cases**: No data on `g3` clicked on 1.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** for that glyph and value:  
   - **g1**: Flip the clicked cell only.  
   - **g2 (if original value is 1)**: Flip the clicked cell, left neighbor (if exists), and cell above (if exists).  
   - **g3 (if original value is 0)**: Flip the clicked cell only.  
4. **Clip changes at board boundaries** (no out-of-bounds updates).  
5. **Do not trigger chained clicks** (apply all changes simultaneously using the original board state).  

**Note**: Rules for `g2` (clicked on 0) and `g3` (clicked on 1) are **unresolved** and require further observations.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill for Instance P03

## Glyph g1
**Evidence:**  
- **Click on 0 (Step 2):** Clicking B (g1, value 0) flipped only the clicked cell (B).  
- **Click on 1 (Step 3):** Clicking B (g1, value 1) flipped the clicked cell (B) and its right neighbor (C).  

**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **0**, flip only the clicked cell.  
- If the cell is **1**, flip the clicked cell and its **right neighbor**.  

**Application:**  
Identify the clicked cell's value. If 0, flip only it. If 1, flip it and the right neighbor.  

---

## Glyph g2
**Evidence:**  
- **Click on 1 (Step 4):** Clicking C (g2, value 1) flipped the clicked cell (C) and its **left neighbor** (B).  

**Rule:**  
When a **g2** cell is clicked:  
- If the cell is **1**, flip the clicked cell and its **left neighbor**.  

**Unresolved:**  
No observations for clicking a **g2** cell with value **0**.  

**Application:**  
If the clicked cell is **1**, flip it and the left neighbor. For **0**, the rule is unknown.  

---

## Glyph g3
**Evidence:**  
- **Click on 0 (Step 1):** Clicking E (g3, value 0) flipped only the clicked cell (E).  

**Rule:**  
When a **g3** cell is clicked:  
- If the cell is **0**, flip only the clicked cell.  

**Unresolved:**  
No observations for clicking a **g3** cell with value **1**.  

**Application:**  
If the clicked cell is **0**, flip only it. For **1**, the rule is unknown.  

---

**Summary:**  
Rules for **g1** and **g2** are partially determined from observed transitions. **g3** has only one observed case. Unresolved cases (e.g., g2 on 0, g3 on 1) cannot be confirmed with the provided data. Apply known rules strictly, and avoid assumptions for untested scenarios.  

**Trajectory Evidence:**  
- **g1:** H11 Steps 2–3.  
- **g2:** H11 Step 4.  
- **g3:** H11 Step 1.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P03

#### Glyph g1
**Evidence**:  
- Clicking **B (g1)** when it was **0** flipped it to **1** (Step 3).  
- Clicking **I (g1)** when it was **1** flipped it to **0** (Step 2).  

**Rule**:  
Clicking a **g1** cell toggles its value **regardless of its original state (0 or 1)**. No neighbor effects observed.  

**Application**:  
When a **g1** cell is clicked, its value flips. This applies to all positions with **g1**.  

---

#### Glyph g2
**Evidence**:  
- Clicking **A (g2)** when it was **0** flipped it to **1** (Step 1).  
- Clicking **A (g2)** again when it was **0** (Step 4) **did not** flip it, but its right neighbor **B** was **1** in that state.  
- Clicking **F (g2)** when it was **0** flipped it to **1** (Step 6).  

**Rule**:  
When a **g2** cell is clicked **as 0**, it flips **only if its right neighbor is also 0**. If the right neighbor is **1**, the clicked cell remains unchanged.  
- No data for **g2** when clicked as **1** (no observed transitions).  

**Application**:  
- For a **g2** cell:  
  1. Check its original value (0 or 1).  
  2. If **0**, check its right neighbor.  
     - If right neighbor is **0**, toggle the clicked cell.  
     - If right neighbor is **1**, no change.  
  3. If **1**, **no effect** (untested, but no evidence of neighbor effects).  

---

#### Glyph g3
**Evidence**:  
- Clicking **D (g3)** when it was **1** had **no effect** (Step 5).  
- No other **g3** clicks observed in this trajectory.  

**Rule**:  
When a **g3** cell is clicked **as 1**, it has **no effect**.  
- **No data** for **g3** when clicked as **0**.  

**Application**:  
- For a **g3** cell:  
  1. If its original value is **1**, clicking it does **nothing**.  
  2. If its original value is **0**, **behavior is unknown** (no observations in this trajectory).  

---

### Summary  
- **g1** and **g2** have rules based on the clicked cell's original value and neighbor states.  
- **g3** only has evidence for clicks on **1**, which do nothing.  
- **Unresolved cases**:  
  - **g2** when clicked as **1**.  
  - **g3** when clicked as **0**.  
  - No neighbor effects for **g1** or **g3** (except **g2**'s right-neighbor condition).  

**Cited Trajectory IDs**: H12 (Steps 1–6).
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for Instance P03

## Glyph g1
**Evidence**:  
- Trajectory H13, step 4: Clicked B (g1, value 0). The cell flipped from 0 to 1. No other cells changed.  
- No other instances of g1 being clicked in the trajectory.  

**Rule**:  
Clicking a g1 button flips the cell itself. If the cell is 0, it becomes 1; if 1, it becomes 0. No neighbors are affected.  
**Application**:  
When a g1 button is clicked, toggle its value independently of neighbors.  

---

## Glyph g2
**Evidence**:  
- Trajectory H13, step 6: Clicked A (g2, value 1). The cell flipped from 1 to 0. No other cells changed.  
- No other instances of g2 being clicked in the trajectory.  

**Rule**:  
Clicking a g2 button flips the cell itself. If the cell is 0, it becomes 1; if 1, it becomes 0. No neighbors are affected.  
**Application**:  
When a g2 button is clicked, toggle its value independently of neighbors.  

---

## Glyph g3
**Evidence**:  
- Trajectory H13, steps 1, 2, and 5: Clicked D, E, and D (g3) with values 0, 1, and 1 respectively. Each click flipped the cell itself (0→1 or 1→0). No other cells changed.  
- Step 3: Clicked G (g3, value 0) flipped it to 1; no other changes (earlier misinterpretation corrected).  

**Rule**:  
Clicking a g3 button flips the cell itself. If the cell is 0, it becomes 1; if 1, it becomes 0. No neighbors are affected.  
**Application**:  
When a g3 button is clicked, toggle its value independently of neighbors.  

---

### Unresolved Cases  
- **g1 and g2**: Only one click each was observed. No data on how these glyphs behave when clicked on a 1 (for g1) or 0 (for g2).  
- **Neighbor effects**: No evidence of neighbor interactions for any glyph in the provided trajectory. Rules for all glyphs are inferred to affect only the clicked cell.  

### Summary  
For all glyphs (g1, g2, g3), clicking toggles the cell's value (0↔1) independently of neighbors. This rule is supported by all observed transitions in the trajectory.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P03

This skill identifies the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory `H14`. Observations are grounded in the recorded changes to the board state after each click.

---

## **Glyph g1**

### **Observed Behavior**
- **Clicked on 1**: Flips the clicked cell and its **down neighbor** (if it exists).
- **Clicked on 0**: Flips only the clicked cell.

### **Evidence**
- **Step 4**: Clicked `B` (g1, value 1). 
  - `B` (1 → 0) and `E` (0 → 1) flipped. 
  - `E` is the down neighbor of `B`.
- **Step 5**: Clicked `B` (g1, value 0). 
  - Only `B` (0 → 1) flipped.

### **Application**
When clicking a **g1** cell:
- If the cell was **1**, flip it and its **down neighbor**.
- If the cell was **0**, flip it only.

---

## **Glyph g2**

### **Observed Behavior**
- **Clicked on 1**: Flips the clicked cell, its **up neighbor**, and its **left neighbor** (if they exist).
- **Clicked on 0**: Only the clicked cell is flipped (no data to confirm).

### **Evidence**
- **Step 1**: Clicked `F` (g2, value 1). 
  - `F` (1 → 0), `C` (0 → 1), and `E` (1 → 0) flipped.
  - `C` is the up neighbor of `F`, `E` is the left neighbor.
- **Step 2**: Clicked `A` (g2, value 1). 
  - Only `A` (1 → 0) flipped (no up or left neighbors).

### **Application**
When clicking a **g2** cell:
- If the cell was **1**, flip it, its **up neighbor**, and its **left neighbor** (if in bounds).
- If the cell was **0**, flip it only (assumed based on symmetry; no evidence yet).

---

## **Glyph g3**

### **Observed Behavior**
- **No clicks on g3** in trajectory `H14`. 
- Changes to g3 cells (e.g., `E`) are caused by other glyphs (e.g., g2 or g1), not by clicking g3 itself.

### **Evidence**
- **No direct observations** of g3 being clicked. 
- Cannot infer rules for g3 from this trajectory.

### **Application**
- **Unknown**. Requires additional data from clicks on g3 cells.

---

## **Summary**
- **g1** and **g2** rules are fully inferred from the trajectory.
- **g3** rules are **unresolved** due to lack of direct observations.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P03

## Glyph g1
**Rule:** When a g1 cell is clicked and its original value is **1**, the **clicked cell flips** and its **down and right neighbors** also flip.  
**Evidence:**  
- Trajectory H15, Step 5: Clicking **B (g1)** (original value 1) flipped **B** (1→0), **E** (0→1), and **C** (1→0).  
- No data exists for g1 clicked on 0.  

**Application:**  
- If a g1 cell is **1**, flip the cell and its **down and right neighbors** (if within bounds).  
- If a g1 cell is **0**, the effect is **untested** and unknown.

---

## Glyph g2
**Rule:** When a g2 cell is clicked, the **clicked cell flips**. **No neighbors are affected**, regardless of the original value.  
**Evidence:**  
- Trajectory H15, Step 1: Clicking **A (g2)** (original 1) flipped **A** (1→0).  
- Step 3: Clicking **F (g2)** (original 0) flipped **F** (0→1).  
- Step 4: Clicking **C (g2)** (original 1) flipped **C** (1→0).  

**Application:**  
- Flip the **clicked cell only** (no neighbor changes).  

---

## Glyph g3
**Rule:** When a g3 cell is clicked, the **clicked cell flips**. **No neighbors are affected**, regardless of the original value.  
**Evidence:**  
- Trajectory H15, Step 2: Clicking **E (g3)** (original 1) flipped **E** (1→0).  

**Application:**  
- Flip the **clicked cell only** (no neighbor changes).  

---

## Notes
- **Unresolved Cases:**  
  - g1's behavior when clicked on 0 is **untested**.  
  - g2 and g3's rules are **confirmed** for both 0 and 1 based on observed flips.  
- **Boundary Handling:** Neighbors outside the grid (e.g., top row, leftmost column) are **ignored**.  
- **Simultaneous Updates:** All changes are applied using the **original board state** before the click.  

This skill can be used to predict board states after a single click on any board with these glyphs.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P03

## Glyph g1
**Observations**: No clicks on g1 buttons (B, H, I) are recorded in the trajectory.  
**Inference**: No evidence is available to determine the transition rule for g1. The rule remains **undetermined** based on the provided data.

---

## Glyph g2
**Observations**:  
- Clicked cell **C** (value 0) flips to 1.  
- No neighboring cells change.  

**Rule**:  
When a **g2** cell is clicked:  
- **If the cell is 0**, it flips to 1.  
- **If the cell is 1**, it flips to 0.  
- **No neighboring cells are affected**.  

**Supporting Evidence**:  
- Trajectory H16, Step 1: Clicking **C** (g2, 0 → 1) results in only **C** changing.  

---

## Glyph g3
**Observations**:  
- Clicked cell **G** (value 1) flips to 0.  
- Clicked cell **E** (value 1) flips to 0.  
- Clicked cell **D** (value 0) flips to 1.  
- No neighboring cells change.  

**Rule**:  
When a **g3** cell is clicked:  
- **Flip the clicked cell** (0 → 1 or 1 → 0).  
- **No neighboring cells are affected**.  

**Supporting Evidence**:  
- Trajectory H16, Steps 2–4: Clicking **G**, **E**, and **D** (all g3) results in only the clicked cell flipping.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Flip the clicked cell** (0 → 1 or 1 → 0) for **g2** or **g3**.  
4. **Ignore neighbors**; they remain unchanged.  
5. **For g1**, no rule is defined based on the provided data.  

**Unresolved Cases**:  
- The effect of clicking **g1** is not observed in the trajectory.  
- No evidence of neighbor interactions for **g2** or **g3** (all changes are isolated to the clicked cell).  

**Trajectory IDs Cited**: H16 (Steps 1–4).
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P03

## Glyph g1
**Evidence**: 
- In trajectory H17, clicking B (g1) with value 0 caused F (row 2, column 3) to flip from 0 to 1. No other changes occurred.

**Rule**: 
- When a **g1** cell is clicked and its value is **0**, it flips the **down-right** neighbor (if it exists). If the neighbor is out of bounds, no change occurs. This is inferred from the single observed step where clicking B (g1, 0) caused F (down-right) to flip.

**Application**: 
- Identify the clicked g1 cell's value. If it is 0, check the down-right neighbor (row +1, column +1). If within bounds, flip its value. Do not affect other cells.

---

## Glyph g3
**Evidence**: 
- Clicking E (g3, 1) in step 2: E flipped to 0. No other changes.
- Clicking G (g3, 1) in step 3: G flipped to 0. No other changes.
- Clicking D (g3, 1) in step 4: D flipped to 0. No other changes.

**Rule**: 
- When a **g3** cell is clicked and its value is **1**, it flips to **0**. No other cells are affected. This pattern is consistent across all observed steps.

**Application**: 
- Clicking a **g3** cell with value **1** flips it to **0**. All other cells remain unchanged, regardless of their values or positions.

---

## Glyph g2
**Evidence**: 
- Clicking C (g2, 1) in step 1: C flipped to 0. No other changes.
- Clicking F (g2, 1) in step 5: F flipped to 0, and C (row 1, column 3), D (row 2, column 1), and E (row 2, column 2) also flipped. 
- Clicking F (g2, 1) in step 7: No changes occurred.

**Rule**: 
- When a **g2** cell is clicked and its value is **1**, it flips to **0**. However, the effect on neighbors is **inconsistent**. In step 1, no neighbors changed, but in step 5, C, D, and E flipped. This suggests the rule may depend on **neighbor positions** or **other unobserved conditions**. The step 7 result (no change) further complicates the pattern.

**Application**: 
- Clicking a **g2** cell with value **1** flips it to **0**. For neighbors, the rule is **uncertain** due to conflicting observations. Only the clicked cell is guaranteed to change, but additional effects may occur depending on untested conditions.

---

## Summary of Uncertainties
- **g2** rules are **incomplete** due to conflicting observations. The step 5 effect (flipping C, D, E) and step 7 (no change) suggest a dependency on unobserved factors (e.g., board state or neighbor values).
- **g1** has **limited evidence** (only one step), so the rule may not generalize to all cases.
- **g3** rules are **well-supported** by consistent observations.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance P03

#### Glyph g1
**Rule**: Clicking a `g1` cell flips the clicked cell and its **right neighbor** (if within bounds).  
**Evidence**: In trajectory H18, clicking **H** (g1) on a `1` flipped **H** and **I** from `1` to `0`.  
**Application**: When a `g1` cell is clicked, flip the cell itself and its right neighbor. If the right neighbor is out of bounds (e.g., rightmost column), only the clicked cell is flipped.  

#### Glyph g2
**Rule**: Clicking a `g2` cell flips the clicked cell and its **left neighbor** (if within bounds).  
**Evidence**: In trajectory H18, clicking **C** (g2) on a `1` flipped **B** and **C** from `1` to `0`.  
**Application**: When a `g2` cell is clicked, flip the cell itself and its left neighbor. If the left neighbor is out of bounds (e.g., leftmost column), only the clicked cell is flipped.  

#### Glyph g3
**Rule**: Clicking a `g3` cell flips **only the clicked cell**.  
**Evidence**: In trajectory H18, clicking **D** (g3) on a `1` flipped **D** to `0`, and clicking **G** (g3) on a `0` flipped **G** to `1`.  
**Application**: When a `g3` cell is clicked, flip the cell itself. Neighboring cells remain unchanged.  

#### Unresolved Cases
- **g1 and g2**: The rules are inferred from single observations (clicked cells were `1`). The behavior for clicking a `0` is **not confirmed** and may differ.  
- **Boundary Conditions**: Rules for `g1` and `g2` assume neighbors exist. For edge cells, only the clicked cell is flipped.  

#### Summary
Use the above rules to predict board updates. Apply changes simultaneously using the original board state. No chained clicks or boundary clipping beyond neighbor checks.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P03

#### Glyph g1
**Evidence:**  
In trajectory H19, clicking **H** (glyph g1) changed its value from **1 → 0**. No other cells changed.  
- **Rule:** Clicking a **g1** button toggles its own value (0 ↔ 1).  
- **Application:** When a g1 button is clicked, flip its current value. No neighbors are affected.  

#### Glyph g2
**Evidence:**  
In trajectory H19, clicking **A** (glyph g2) changed its value from **0 → 1**. No other cells changed.  
- **Rule:** Clicking a **g2** button toggles its own value (0 ↔ 1).  
- **Application:** When a g2 button is clicked, flip its current value. No neighbors are affected.  

#### Glyph g3
**Evidence:**  
In trajectory H19, clicking **E** (glyph g3) changed its value from **1 → 0**, and clicking **D** (glyph g3) changed its value from **1 → 0**. No other cells changed.  
- **Rule:** Clicking a **g3** button toggles its own value (0 ↔ 1).  
- **Application:** When a g3 button is clicked, flip its current value. No neighbors are affected.  

#### Unresolved Cases
- **Neighbor effects:** The rules for g1, g2, and g3 only involve the clicked cell. No evidence of neighbor interactions in the provided trajectory.  
- **0-click behavior:** No examples of clicking a 0-valued cell for any glyph in the trajectory. The rules for 0-clicks remain untested.  

#### Application Procedure
To predict the board after a click:  
1. Identify the clicked cell's glyph and its current value (0 or 1).  
2. Toggle the clicked cell's value (0 ↔ 1).  
3. Leave all other cells unchanged.  

This skill applies to all boards with glyphs g1, g2, and g3, based on observed transitions in trajectory H19.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P03

This skill defines the state transition rules for glyphs **g1**, **g2**, and **g3** based on observations from trajectory **H20**. Each rule specifies how clicking a button affects the board, including the clicked cell and its neighbors.

---

#### **g1: Flip self and right/down neighbors if original value is 1**

**Supporting Evidence:**
- **Step 1 (click B):** Original value of B (g1) was **1**. After clicking:
  - B flipped from **1 → 0**.
  - Right neighbor (C) flipped from **1 → 0**.
  - Down neighbor (E) flipped from **0 → 1**.
- **Step 2 (click H):** Original value of H (g1) was **1**. After clicking:
  - H flipped from **1 → 0**.
  - Right neighbor (I) flipped from **0 → 1**.
- **Step 5 (click B):** Original value of B (g1) was **0**. After clicking:
  - B flipped from **0 → 1**.
  - No neighbor changes, consistent with **no effect when original value is 0**.

**Application Procedure:**
1. When clicking a **g1** button:
   - Flip the clicked cell.
   - If the original value of the clicked cell was **1**, also flip its **right** and **down** neighbors.
   - Ignore out-of-bound neighbors (e.g., bottom row has no down neighbor).

---

#### **g3: Flip self only**

**Supporting Evidence:**
- **Step 3 (click G):** Original value of G (g3) was **1**. After clicking:
  - G flipped from **1 → 0**.
  - No neighbor changes.
- **Step 4 (click D):** Original value of D (g3) was **0**. After clicking:
  - D flipped from **0 → 1**.
  - No neighbor changes.
- **Step 6 (click G):** Original value of G (g3) was **0**. After clicking:
  - G flipped from **0 → 1**.
  - No neighbor changes.

**Application Procedure:**
1. When clicking a **g3** button:
   - Flip the clicked cell.
   - No effect on neighbors, regardless of original value.

---

#### **g2: Flip self only (limited evidence)**

**Supporting Evidence:**
- **Step 8 (click A):** Original value of A (g2) was **0**. After clicking:
  - A flipped from **0 → 1**.
  - No neighbor changes.

**Application Procedure:**
1. When clicking a **g2** button:
   - Flip the clicked cell.
   - No effect on neighbors (based on limited evidence; further data may refine this rule).

---

### **Uncertainty Notes:**
- **g2** has insufficient data (only one click observed). The rule assumes no neighbor effects, but this may not hold for all cases.
- Rules for **g1** and **g3** are fully supported by multiple observations.
</trajectory_skill>