<trajectory_skill id="H01">


# Skill for Instance P09

## Glyph g1
**Rule:**  
When a `g1` cell is clicked:  
- If the cell is **0**, it toggles to **1** and the cell **immediately to the right** (if within bounds) toggles.  
- If the cell is **1**, it toggles to **0** and no other cells change.  

**Evidence:**  
- **Step 1 (click I):** I was **0** → toggled to **1** (no right neighbor, so only I changed).  
- **Step 2 (click E):** E was **0** → toggled to **1**, and F (right neighbor) toggled from **1** to **0**.  
- **Step 4 (click E):** E was **1** → toggled to **0** (no other changes).  

**Application:**  
To apply this rule, check the clicked cell's value before the click. If **0**, flip it to **1** and flip the right neighbor (if valid). If **1**, flip it to **0** and leave others unchanged.  

---

## Glyph g3  
**Rule:**  
When a `g3` cell is clicked:  
- If the cell is **0**, it toggles the cell **two rows down and one column right** (if within bounds).  
- If the cell is **1**, it toggles to **0** and no other cells change.  

**Evidence:**  
- **Step 3 (click G):** G was **1** → toggled to **0** (no other changes).  
- **Step 5 (click B):** B was **0** → toggled cell I (two rows down, one column right) from **1** to **0**.  

**Application:**  
Check the clicked cell's value before the click. If **0**, flip the cell **two rows down and one column right** (if valid). If **1**, flip it to **0** and leave others unchanged.  

---

## Glyph g2  
**Rule:**  
No observations in the provided trajectory for `g2` cells. The transition rules for `g2` are **unknown** based on this data.  

**Evidence:**  
No clicks on `g2` cells in the trajectory (buttons A, C, F are `g2` but were never clicked).  

**Application:**  
Insufficient data to determine rules. Further observations required.  

---

**Notes:**  
- Rules apply independently of the goal and remaining clicks.  
- Changes are applied simultaneously using the original board state.  
- Boundary clipping ensures out-of-bounds cells are ignored.  
- No chained clicks are triggered (e.g., a change caused by one click does not automatically trigger another).
</trajectory_skill>

<trajectory_skill id="H02">


# Provisional Skill for Instance P09

## Glyph g1 Transition Rule
**Rule:** When a g1 cell is clicked:
- If the cell is **1**, flip **itself**, the **cell to the right**, and the **cell below**.
- If the cell is **0**, flip **itself** and the **cell to the right**.
**Evidence:**
- **Step 1 (click D, g1=1):** Flipped D (self), E (right), and G (below) from `111` to `000` in positions D-E-G.
- **Step 3 (click D, g1=0):** Flipped D (self) and E (right) from `00` to `11`.
- **Step 2 (click I, g1=1):** Flipped only I (self), as it is a corner with no right or below cells.

## Glyph g3 Transition Rule
**Rule:** When a g3 cell is clicked, flip **only itself**, regardless of its current value (0 or 1).
**Evidence:**
- **Step 4 (click B, g3=1):** Flipped only B (from 1 to 0).
- **Step 5 (click G, g3=0):** Flipped only G (from 0 to 1).

## Glyph g2 Transition Rule
**Unresolved:** No clicks on g2 cells were recorded in the provided trajectory. The evidence does not establish a rule for g2. Alternative explanations exist, but they cannot be validated with the current data.

## Application Procedure
1. **For g1:** 
   - On a click, check the cell's value before the click.
   - If **1**, flip the cell, its right neighbor, and its bottom neighbor (clip at board boundaries).
   - If **0**, flip the cell and its right neighbor.
2. **For g3:** 
   - On a click, flip the clicked cell only, regardless of its value.
3. **For g2:** 
   - No rule is supported by the evidence. Do not assume any behavior for g2 cells.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs in Instance P09

#### **Glyph g1**
**Rule**:  
- **If the clicked cell is 0**: Toggle only the clicked cell.  
- **If the clicked cell is 1**: Toggle the clicked cell and the cell to its **right** (same row, column +1).  

**Supporting Evidence**:  
1. **Click on I (g1, value 0)**:  
   - Before: I = 0.  
   - After: I = 1 (only I changed).  
2. **Click on D (g1, value 1)**:  
   - Before: D = 1, E = 0.  
   - After: D = 0, E = 0 (D and E toggled).  

**Application Procedure**:  
- When clicking a g1 cell, check its value.  
  - If 0: Toggle only the clicked cell.  
  - If 1: Toggle the clicked cell and the cell to its right (if within bounds).  

**Unresolved Cases**:  
- No observations for g1 when clicked on a **1** in the last column (no right neighbor).  

---

#### **Glyph g2**
**Rule**:  
- **If the clicked cell is 0**: Toggle only the clicked cell.  
- **If the clicked cell is 1**: Toggle the clicked cell, the cell **above** (same column, row -1), and the cell **to the left** (same row, column -1).  

**Supporting Evidence**:  
1. **Click on F (g2, value 1)**:  
   - Before: F = 1, C = 0, E = 0.  
   - After: F = 0, C = 1, E = 1 (F, C, and E toggled).  
2. **Click on A (g2, value 0)**:  
   - Before: A = 0.  
   - After: A = 1 (only A toggled).  

**Application Procedure**:  
- When clicking a g2 cell, check its value.  
  - If 0: Toggle only the clicked cell.  
  - If 1: Toggle the clicked cell, the cell above (if within bounds), and the cell to the left (if within bounds).  

**Unresolved Cases**:  
- No observations for g2 when clicked on a **1** in the first row or first column (no above or left neighbor).  

---

#### **Glyph g3**
**Rule**:  
- **If the clicked cell is 0**: Toggle only the clicked cell.  
- **If the clicked cell is 1**: **Unknown** (no observations in the trajectory).  

**Supporting Evidence**:  
- **Click on B (g3, value 0)**:  
  - Before: B = 0.  
  - After: B = 1 (only B toggled).  

**Application Procedure**:  
- When clicking a g3 cell, check its value.  
  - If 0: Toggle only the clicked cell.  
  - If 1: **No evidence** to determine behavior; assume no change unless observed.  

**Unresolved Cases**:  
- No observations for g3 when clicked on a **1**.  

---

### Summary of Rules  
- **g1**: Toggle self (if 0) or self + right (if 1).  
- **g2**: Toggle self (if 0) or self + above + left (if 1).  
- **g3**: Toggle self (if 0) or **unknown** (if 1).  

**Note**: Rules apply simultaneously using the original board state, and boundary clipping is enforced (e.g., no out-of-bounds toggles).
</trajectory_skill>

<trajectory_skill id="H04">


# State-Transition Skill for Instance P09

## Glyph g1
**Observed Rule**: When a `g1` cell is clicked and its value is **0**, it toggles itself, the cell to its **right**, and the cell **below** it. Changes are applied simultaneously using the original board state.  
**Evidence**:  
- Trajectory H04, step 4: Clicking `E` (g1, value 0) toggled `E`, `F`, and `H`.  
- Original state: `E=0`, `F=1`, `H=1` → After click: `E=1`, `F=0`, `H=0`.  

**Unresolved Cases**:  
- No observed examples of clicking a `g1` cell with value **1**. The effect for this case is **untested**.

---

## Glyph g2
**Observed Rule**: When a `g2` cell is clicked and its value is **0**, it toggles itself and the cell to its **left**. Changes are applied simultaneously using the original board state.  
**Evidence**:  
- Trajectory H04, step 1: Clicking `C` (g2, value 0) toggled `B` and `C`.  
- Original state: `B=0`, `C=0` → After click: `B=1`, `C=1`.  

**Unresolved Cases**:  
- No observed examples of clicking a `g2` cell with value **1**. The effect for this case is **untested**.

---

## Glyph g3
**Observed Rule**: When a `g3` cell is clicked, it toggles **itself** regardless of its current value (0 or 1). Changes are applied simultaneously using the original board state.  
**Evidence**:  
- Trajectory H04, step 2: Clicking `B` (g3, value 1) toggled `B` (from 1 to 0).  
- Trajectory H04, step 3: Clicking `H` (g3, value 0) toggled `H` (from 0 to 1).  

**Unresolved Cases**:  
- No evidence contradicts the rule, but no examples of chained or boundary interactions with `g3` cells.  

---

## Application Procedure
1. **Identify the clicked cell's glyph and its pre-click value** (0 or 1).  
2. **Apply the corresponding rule** for the glyph:  
   - **g1 (value 0)**: Toggle cell, right neighbor (if exists), and below neighbor (if exists).  
   - **g2 (value 0)**: Toggle cell and left neighbor (if exists).  
   - **g3**: Toggle cell (regardless of value).  
3. **Clip changes at board boundaries** (e.g., no action for out-of-board neighbors).  
4. **Update the board state** using the original values before the click.  

**Note**: Rules for `g1` and `g2` when the cell is **1** are **untested** and should be validated with additional observations.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance P09

#### **Glyph g1 (Buttons D, E, I)**
**Observations:**
- **Step 3:** Clicking D (1) on g1 flips D, E, and G from 1→0.
- **Step 4:** Clicking D (0) on g1 flips D, E, and G from 0→1.
- **Step 7:** Clicking D (1) on g1 flips D, E, and G from 1→0.

**Inferred Rule:**
When a cell with glyph **g1** is clicked, it **flips the clicked cell and its right and down neighbors** (i.e., the cell directly to the right and directly below). This effect is **independent of the clicked cell's state (0 or 1)**.

**Application Procedure:**
- Identify the clicked cell (e.g., D at (2,1)).
- Flip the clicked cell and its right neighbor (E at (2,2)) and down neighbor (G at (3,1)).
- Apply changes simultaneously using the original board state.
- Clip at board boundaries (e.g., no action if out of bounds).

**Uncertainty:**
- The rule appears consistent across observed clicks, but limited data prevents confirmation of edge cases (e.g., clicking g1 at the bottom-right corner).

---

#### **Glyph g2 (Buttons A, C, I)**
**Observations:**
- **Step 1:** Clicking C (0) on g2 changes B, C, D, E, F from 0→1 or 1→1 (ambiguous).
- **Step 6:** Clicking A (1) on g2 changes A, B, D, E from 1→0 or 0→0 (ambiguous).

**Inferred Rule:**
When a cell with glyph **g2** is clicked:
- **If the clicked cell is 0**, it may **set the clicked cell and its adjacent cells (left, right, down) to 1**.
- **If the clicked cell is 1**, it may **flip the clicked cell and its adjacent cells (left, right, down)**.

**Application Procedure:**
- Check the clicked cell's state (0 or 1).
- If **0**, set the clicked cell and its left, right, and down neighbors to 1.
- If **1**, flip the clicked cell and its left, right, and down neighbors.

**Uncertainty:**
- The rule is **not fully confirmed** due to conflicting interpretations of the first click on C (0). Alternative explanations (e.g., row/column toggling) are possible but lack supporting evidence.

---

#### **Glyph g3 (Buttons B, G, H)**
**Observations:**
- **Step 2:** Clicking G (0) on g3 sets G to 1 (no other changes).
- **Step 5:** Clicking B (1) on g3 flips B to 0 and E to 1.

**Inferred Rule:**
When a cell with glyph **g3** is clicked:
- **If the clicked cell is 0**, it **sets the clicked cell to 1** (no other changes).
- **If the clicked cell is 1**, it **flips the clicked cell and its down-right diagonal neighbor** (e.g., B→E).

**Application Procedure:**
- Check the clicked cell's state (0 or 1).
- If **0**, set the clicked cell to 1.
- If **1**, flip the clicked cell and its down-right diagonal neighbor.

**Uncertainty:**
- The diagonal flip rule for g3 (1) is inferred from a single step and may not generalize. Other patterns (e.g., row/column effects) are untested.

---

### Summary
- **g1** has a consistent rule for flipping specific adjacent cells.
- **g2** and **g3** show state-dependent behavior, but their rules are **partially inferred** and require further validation.
- The skill applies to the observed transitions but **cannot guarantee** behavior in untested scenarios (e.g., edge clicks, repeated clicks).
</trajectory_skill>

<trajectory_skill id="H06">


# Provisional Skill for Instance P09

## Glyph g1
**Supporting Evidence**:
- **Trajectory H06, Step 2**: Clicking D (g1, 0) toggled D to 1 and G (directly below) to 0.  
  *Before*: D=0, G=1  
  *After*: D=1, G=0  

**Application Procedure**:
- When clicking a g1 cell **with value 0**, toggle the clicked cell to 1 and the cell **directly below** (if within bounds) to 0.  
- **Unresolved Case**: No observation exists for clicking a g1 cell with value 1. The effect of such a click remains unknown.

---

## Glyph g2
**Supporting Evidence**:
- **Trajectory H06, Step 1**: Clicking A (g2, 1) toggled A to 0.  
  *Before*: A=1  
  *After*: A=0  

**Application Procedure**:
- When clicking a g2 cell **with value 1**, toggle the clicked cell to 0.  
- **Unresolved Case**: No observation exists for clicking a g2 cell with value 0. The effect of such a click remains unknown.

---

## Glyph g3
**Supporting Evidence**:
- **Trajectory H06, Step 3**: Clicking H (g3, 1) toggled H to 0.  
  *Before*: H=1  
  *After*: H=0  
- **Trajectory H06, Step 4**: Clicking G (g3, 0) toggled G to 1.  
  *Before*: G=0  
  *After*: G=1  

**Application Procedure**:
- When clicking a g3 cell, toggle its value (0 ↔ 1).  
- **No neighbor changes** observed in any case.  
- **Unresolved Case**: No evidence of differing effects based on the clicked cell’s value (0 vs. 1). The rule appears consistent, but further testing is needed to confirm independence from initial state.

---

**Notes**:
- All transitions apply **simultaneously** using the original board state.  
- Changes are **clipped at boundaries** (e.g., no cell below row 3).  
- Rules are **glyph-specific** and **state-dependent** (0 vs. 1).  
- This skill is **provisional**; untested scenarios (e.g., g1 with value 1, g2 with value 0) require further validation.
</trajectory_skill>

<trajectory_skill id="H07">


# Provisional Skill for Instance P09

## Glyph g1 Rules  
**Evidence:** Trajectory H07, steps 1-3 and 5.  
- **Condition 0 (cell value is 0):** Clicking toggles the cell to 1.  
  - Example: Step 1 (click E, which was 0) → E becomes 1.  
- **Condition 1 (cell value is 1):** Clicking toggles the cell to 0 and the cell to the right (if within bounds).  
  - Example: Step 3 (click D, which was 1) → D becomes 0 and E becomes 0.  

**Application:**  
When clicking a `g1` cell:  
- If the cell is 0, toggle it to 1.  
- If the cell is 1, toggle it to 0 and the cell to the right (if it exists).  

---

## Glyph g2 Rules  
**Evidence:** Trajectory H07, steps 2 and 5.  
- **Condition 0 (cell value is 0):** Clicking toggles the cell to 1.  
  - Example: Step 2 (click A, which was 0) → A becomes 1.  
  - Example: Step 5 (click F, which was 0) → F becomes 1.  

**Uncertainty:**  
- No observed data for `g2` cells with value 1. The rule for clicking a 1 is unknown.  

**Application:**  
When clicking a `g2` cell:  
- If the cell is 0, toggle it to 1.  
- If the cell is 1 (untested), the rule is not determined from this trajectory.  

---

## Glyph g3 Rules  
**Evidence:** No observed clicks on `g3` cells in trajectory H07.  

**Uncertainty:**  
- No data to infer transition rules for `g3`.  

**Application:**  
- Rules for `g3` are not determined from this trajectory.  

---

## Summary  
- **g1** and **g2** have partial rules based on observed transitions.  
- **g3** remains untested and requires further data.  
- All transitions are applied simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H08">


# Skill for Instance P09

This skill describes the state transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory **H08**. Rules are inferred from observed changes in the board state before and after clicks.

---

## **g1: Toggle self, right, and below if cell is 1**
- **Observation**: Clicking a **g1** cell that is **1** toggles itself, the cell to its **right**, and the cell **below** it. If the cell is **0**, only the cell itself is toggled.
- **Evidence**:
  - **Step 1**: Clicking **D** (g1, value 1) toggled **D**, **E**, and **G** (from 1→0, 1→0, 1→0).
  - **Step 2**: Clicking **I** (g1, value 0) toggled **I** (from 0→1).
- **Application**: When clicking a **g1** cell, check its value. If **1**, apply the toggle to itself, the cell to the right (if exists), and the cell below (if exists). If **0**, toggle only itself.

---

## **g2: Toggle self and left if cell is 1**
- **Observation**: Clicking a **g2** cell that is **1** toggles itself and the cell to its **left**. No evidence for when the cell is **0**.
- **Evidence**:
  - **Step 5**: Clicking **C** (g2, value 1) toggled **C** (1→0) and **B** (0→1).
  - **Step 4**: Clicking **A** (g2, value 1) toggled only **A** (1→0). However, **A** has no cell to the left, so the rule may not apply to edge cells.
- **Application**: When clicking a **g2** cell, if it is **1**, toggle itself and the cell to the left (if exists). If **0**, the effect is **unknown** (no observed data).

---

## **g3: Toggle self if cell is 0**
- **Observation**: Clicking a **g3** cell that is **0** toggles only itself. No evidence for when the cell is **1**.
- **Evidence**:
  - **Step 3**: Clicking **G** (g3, value 0) toggled **G** (0→1).
- **Application**: When clicking a **g3** cell, if it is **0**, toggle only itself. If **1**, the effect is **unknown** (no observed data).

---

## **Unresolved Cases**
- **g2** and **g3** rules for **cell value 1** are **not determined** by the trajectory. Further data is needed to confirm their behavior.
- Rules apply **independently** of the goal or remaining clicks. Changes are applied **simultaneously** using the original board state, with **no chained effects**.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P09

---

#### **Glyph g1**
**Observations:**
- **Step 2:** Clicking **E** (g1, value 0) flipped **E** and **H** (directly below E).
- **Step 5:** Clicking **D** (g1, value 1) flipped **D** and **G** (directly below D).
- **Step 3:** Clicking **E** (g1, value 1) flipped **E** but **H** remained unchanged (inconsistent with prior pattern).

**Rule:**  
When clicking a **g1** cell:
- If the cell is **0**, flip the cell and the cell **directly below** it (if within bounds).
- If the cell is **1**, flip the cell and the cell **directly below** it (if within bounds).  
**Note:** Step 3 contradicts this rule (H should have flipped but did not). This inconsistency remains unresolved.

---

#### **Glyph g2**
**Observations:**
- **Step 6:** Clicking **F** (g2, value 0) flipped **F** and **E** (directly to the left of F).

**Rule:**  
When clicking a **g2** cell:
- If the cell is **0**, flip the cell and the cell **directly to the left** (if within bounds).

---

#### **Glyph g3**
**Observations:**
- **Step 1:** Clicking **B** (g3, value 0) flipped **B**.
- **Step 4:** Clicking **G** (g3, value 0) flipped **G**.

**Rule:**  
When clicking a **g3** cell:
- If the cell is **0**, flip the cell **itself** (no neighboring changes).

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value (0 or 1)** before the click.
3. **Apply the corresponding rule**:
   - **g1**: Flip the cell and the cell directly below (if within bounds).
   - **g2**: Flip the cell and the cell directly to the left (if within bounds).
   - **g3**: Flip the cell itself (no neighbors affected).
4. **Clip changes at board boundaries** (e.g., leftmost column has no left neighbor, bottom row has no below neighbor).
5. **Apply all changes simultaneously** using the original board state.

---

### Unresolved Cases
- **g1** (Step 3): Clicking a **g1** cell with value **1** did not flip the cell below (H). This contradicts the proposed rule. Further evidence is needed to confirm or refine the rule.
</trajectory_skill>

<trajectory_skill id="H10">


# Provisional Skill for Instance P09

## Glyph g1 Transition Rules
**Evidence**:  
- Clicking **D (g1)** on value **1** toggled D and E (cell to the right).  
- Clicking **I (g1)** on value **0** toggled I only.  
- Clicking **D (g1)** on value **0** toggled D only.  

**Rule**:  
When clicking a **g1** cell:  
- If the cell is **1**, toggle itself and the **cell to the right** (same row, column+1).  
- If the cell is **0**, toggle only the clicked cell.  

**Boundary Handling**:  
- If the cell to the right is out of bounds, only the clicked cell is toggled.  

---

## Glyph g2 Transition Rules  
**Evidence**:  
- Clicking **F (g2)** on value **0** toggled F, E (left), and C (above).  
- Clicking **F (g2)** on value **1** toggled F only.  

**Rule**:  
When clicking a **g2** cell:  
- If the cell is **0**, toggle itself, the **cell to the left** (same row, column-1), and the **cell above** (same column, row-1).  
- If the cell is **1**, toggle only the clicked cell.  

**Boundary Handling**:  
- If the left or above cell is out of bounds, only the applicable cells are toggled (e.g., no left cell for column 1).  

---

## Glyph g3 Transition Rules  
**Evidence**:  
- Clicking **B (g3)** on value **1** toggled B only.  

**Rule**:  
When clicking a **g3** cell:  
- If the cell is **1**, toggle only the clicked cell.  
- **Uncertainty**: No evidence for clicking a **g3** cell on value **0**.  

**Unresolved Case**:  
- The effect of clicking a **g3** cell on value **0** is untested and cannot be inferred from the provided trajectory.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value (0 or 1)** before the click.  
3. **Apply the corresponding rule** for the glyph and value:  
   - **g1**: Toggle self and right cell (if 1); toggle self only (if 0).  
   - **g2**: Toggle self, left, and above cells (if 0); toggle self only (if 1).  
   - **g3**: Toggle self only (if 1).  
4. **Clip changes at board boundaries** (e.g., ignore out-of-bounds cells).  
5. **Apply all changes simultaneously** using the original board state.  

**Trajectory Reference**:  
- Trajectory **H10** provides observations for g1 and g2.  
- No evidence for g3 on 0.
</trajectory_skill>

<trajectory_skill id="H11">


# Provisional Skill for Instance P09

## Glyph g1
**Supporting Evidence**:  
- Clicking **D** (g1, value 1) in the trajectory toggled **D**, **E**, and **G** from 1 → 0.  
- Clicking **I** (g1, value 1) toggled **I** from 1 → 0 (no other changes observed).  

**Rule**:  
When a **g1** cell is **1**, clicking it toggles the cell itself and its **up**, **right**, and **down** neighbors (if in bounds).  

**Application**:  
- Identify the cell's value before clicking.  
- If the cell is **1**, flip its value and its immediate neighbors (up, right, down).  
- **Unresolved**: No evidence for g1 behavior when the cell is **0**.  

---

## Glyph g2  
**Supporting Evidence**:  
- No clicks on **g2** cells (A, C, F) in the trajectory.  

**Rule**:  
**Unresolved**. No observed transitions for g2 in this trajectory.  

**Application**:  
- Cannot infer rules for g2 from this data. Further observations required.  

---

## Glyph g3  
**Supporting Evidence**:  
- Clicking **H** (g3, value 0) toggled **H** from 0 → 1.  
- Clicking **H** (g3, value 1) toggled **H** from 1 → 0.  

**Rule**:  
When a **g3** cell is clicked, it **toggles its own value** regardless of its initial state (0 or 1). No neighboring cells are affected.  

**Application**:  
- Clicking any **g3** cell flips its value (0 ↔ 1).  
- **Unresolved**: No evidence for neighbor effects when g3 is clicked (though none observed here).  

---

### Notes on Uncertainty  
- **g1** and **g3** rules are inferred from observed transitions, but **g2** remains untested.  
- The **g1** rule applies only when the cell is **1** (based on evidence). Behavior for **g1** on **0** is untested.  
- All changes are applied simultaneously using the **original board state** before the click.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P09

#### Glyph g1
**Rule:** Clicking a g1 cell toggles its value (0 → 1 or 1 → 0).  
**Evidence:**  
- In trajectory H12, clicking E (g1) on value 0 changed it to 1.  
- Clicking I (g1) on value 0 changed it to 1.  
**Application:** When a g1 cell is clicked, its value is flipped regardless of its initial state.  

#### Glyph g2
**Rule:** Clicking a g2 cell toggles its value and the value of the cell **immediately above** it (if within bounds).  
**Evidence:**  
- Clicking F (g2) on value 0 changed F to 1 and the cell above (C) from 0 to 1.  
- Clicking A (g2) on value 0 changed A to 1 (no cell above to affect).  
**Application:** When a g2 cell is clicked, toggle itself and the cell above (if it exists).  

#### Glyph g3
**Rule:** Clicking a g3 cell toggles its value (0 → 1 or 1 → 0).  
**Evidence:**  
- Clicking G (g3) on value 1 changed it to 0.  
- Clicking B (g3) on value 0 changed it to 1.  
**Application:** When a g3 cell is clicked, its value is flipped regardless of its initial state.  

---

### Unresolved Cases
- **g2 on value 1:** No observed steps where a g2 cell was clicked when it was 1. The rule for g2 when clicking a 1 is not confirmed.  
- **g1/g3 on value 1:** While the rules suggest toggling on any value, there are no observed cases of clicking g1 or g3 cells that were initially 1.  

This skill applies to all boards with the same glyph rules, assuming no boundary violations or chained effects.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance P09

#### **Glyph g1**
- **Observed Rule**: When a `g1` cell is clicked and its state is **0**, it toggles **itself** and the **cell to its right** (if within bounds).  
  - **Evidence**:  
    - Step 2: Clicking `E` (g1, 0) toggles `E` (0→1) and `F` (1→0).  
    - Step 7: Clicking `D` (g1, 0) toggles `D` (0→1) and `E` (1→0).  
  - **Unresolved Case**: Step 8 shows clicking `E` (g1, 0) toggles `E` (0→1) and `H` (1→0), which does **not** align with the "right neighbor" rule. This may indicate an exception, boundary condition, or observation error.  
  - **Application**: For a new board, clicking a `g1` cell with state 0 will toggle itself and the cell to its right (if in bounds). If the right neighbor is out of bounds, no change occurs (assumed based on clipping rules).  

---

#### **Glyph g2**
- **Observed Rule**: When a `g2` cell is clicked and its state is **1**, it toggles **itself**.  
  - **Evidence**:  
    - Step 4: Clicking `C` (g2, 1) toggles `C` (1→0).  
  - **Unresolved Case**: No observations exist for `g2` cells with state 0. The rule for `g2` when clicked as 0 is **unknown**.  
  - **Application**: For a new board, clicking a `g2` cell with state 1 will toggle itself. No effect is assumed for `g2` cells with state 0 (due to lack of data).  

---

#### **Glyph g3**
- **Observed Rule**: When a `g3` cell is clicked:  
  - If its state is **0**, it toggles **itself** and the **cell to its right** (if in bounds).  
  - If its state is **1**, it toggles **only itself**.  
  - **Evidence**:  
    - Step 1: Clicking `H` (g3, 1) toggles `H` (1→0).  
    - Step 5: Clicking `G` (g3, 0) toggles `G` (0→1) and `H` (0→1).  
    - Step 6: Clicking `H` (g3, 1) toggles `H` (1→0).  
  - **Application**: For a new board, clicking a `g3` cell with state 0 will toggle itself and the cell to its right (if in bounds). Clicking a `g3` cell with state 1 will toggle only itself.  

---

### Summary
- **g1**: Toggle self and right neighbor on 0; behavior on 1 is **unobserved**.  
- **g2**: Toggle self on 1; behavior on 0 is **unknown**.  
- **g3**: Toggle self and right neighbor on 0, toggle self on 1.  
- **Uncertainties**: Step 8's `g1` click (toggle self and below neighbor) contradicts the right-neighbor rule, suggesting potential exceptions or data anomalies. No data exists for `g2` on 0.  

This skill applies to the observed rules, with noted unresolved cases.
</trajectory_skill>

<trajectory_skill id="H14">


# Provisional Skill for Instance P09

## Glyph g1
**Observed Rule**:  
When a **g1** cell is clicked **while its value is 0**, it flips **itself**, its **right neighbor**, and its **down neighbor**. Changes are applied simultaneously based on the original board state.  

**Supporting Evidence**:  
- **Trajectory H14, Step 1**: Clicking **D (g1, 0)** flipped **D (0→1)**, **E (1→0)**, and **G (1→0)**.  
- **Trajectory H14, Step 3**: Clicking **I (g1, 0)** flipped **I (0→1)** (no right/down neighbors to flip due to board boundaries).  

**Application**:  
- Identify the clicked cell's value (0 or 1).  
- If **0**, flip the cell, its right neighbor (if in bounds), and its down neighbor (if in bounds).  

**Unresolved Cases**:  
- No observations for **g1** clicked on **1**.  

---

## Glyph g2  
**Observed Rule**:  
When a **g2** cell is clicked **while its value is 1**, it flips **itself** and its **left neighbor**.  

**Supporting Evidence**:  
- **Trajectory H14, Step 4**: Clicking **F (g2, 1)** flipped **F (1→0)** and **E (0→1)**.  

**Application**:  
- Identify the clicked cell's value (0 or 1).  
- If **1**, flip the cell and its left neighbor (if in bounds).  

**Unresolved Cases**:  
- No observations for **g2** clicked on **0**.  

---

## Glyph g3  
**Observed Rule**:  
When a **g3** cell is clicked **while its value is 0**, it flips **itself**.  

**Supporting Evidence**:  
- **Trajectory H14, Step 2**: Clicking **H (g3, 0)** flipped **H (0→1)**.  
- **Trajectory H14, Step 5**: Clicking **B (g3, 0)** flipped **B (0→1)**.  

**Application**:  
- Identify the clicked cell's value (0 or 1).  
- If **0**, flip the cell.  

**Unresolved Cases**:  
- No observations for **g3** clicked on **1**.  

---

## Notes on Uncertainty  
- Rules for **g2** (clicked on 0) and **g3** (clicked on 1) are **untested** and may differ.  
- The rules apply **only to the observed states** and may not generalize to all scenarios.  
- Changes are applied **simultaneously** using the **original board state** before any clicks.
</trajectory_skill>

<trajectory_skill id="H15">


# Provisional Skill for Instance P09

## Glyph g1
**Observations:** No clicks on g1 cells (D, E, I) occurred in the trajectory. The values of these cells remained unchanged (D=1, E=1, I=0) from the initial to terminal state.  
**Inference:** No evidence is available to determine the transition rule for g1 in this trajectory. The rule for g1 remains **untested** and **undetermined** based on the provided observations. Alternative explanations (e.g., no effect, toggling, or neighbor interactions) cannot be ruled out.

---

## Glyph g2
**Observations:**  
- **Step 2:** Clicked C (g2, value 0). Result: C toggled to 1, and B (left neighbor) toggled from 0 to 1.  
- **Step 6:** Clicked C (g2, value 1). Result: C toggled to 0, and B (left neighbor) toggled from 0 to 1.  
- **Step 5:** Clicked A (g2, value 1). Result: A toggled to 0 (no left neighbor to affect).  

**Rule:** When a **g2** cell is clicked, it toggles **itself** and the **cell immediately to its left** (if it exists). The cell's previous value (0 or 1) does not affect this rule.  
**Application:** For any g2 cell, apply the toggle to itself and its left neighbor simultaneously using the original board state. Clip at board boundaries (e.g., no change for leftmost column).

---

## Glyph g3
**Observations:**  
- **Step 1:** Clicked G (g3, value 0). Result: G toggled to 1 (no other changes).  
- **Step 3:** Clicked B (g3, value 1). Result: B toggled to 0 (no other changes).  
- **Step 4:** Clicked H (g3, value 1). Result: H toggled to 0 (no other changes).  

**Rule:** When a **g3** cell is clicked, it toggles **only itself** (0 ↔ 1). The cell's previous value (0 or 1) does not affect this rule.  
**Application:** For any g3 cell, apply the toggle to itself only. Neighboring cells remain unchanged.

---

## Summary
- **g2** and **g3** rules are **confirmed** by consistent behavior in the trajectory.  
- **g1** rules are **untested** and **undetermined** in this instance.  
- **Application:** Use the inferred rules for g2 and g3 in new boards, while g1 requires further data.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance P09

#### Glyph g1  
**Rule:** Clicking a cell with glyph **g1** toggles the cell itself and its **right** and **down** neighbors. Changes are applied simultaneously based on the original board state.  
- **Evidence:**  
  - Step 2: Clicking **E (g1, 0)** toggled **E**, **F**, and **H**.  
  - Step 4: Clicking **E (g1, 1)** toggled **E**, **F**, and **D** (suggesting the rule may depend on position or other factors, but this is the most consistent pattern observed).  
- **Application:** When clicking a **g1** cell, flip the cell and its right/down neighbors (if within bounds).  

#### Glyph g2  
**Rule:** Clicking a cell with glyph **g2** toggles **only itself** (0→1 or 1→0).  
- **Evidence:**  
  - Step 1: Clicking **A (g2, 1)** flipped **A** to 0.  
  - Step 5: Clicking **C (g2, 0)** flipped **C** to 1.  
- **Application:** Toggle the clicked **g2** cell alone.  

#### Glyph g3  
**Rule:** Clicking a cell with glyph **g3** toggles **only itself** (0→1 or 1→0).  
- **Evidence:**  
  - Step 6: Clicking **G (g3, 1)** flipped **G** to 0.  
  - Step 7: Clicking **H (g3, 0)** flipped **H** to 1.  
- **Application:** Toggle the clicked **g3** cell alone.  

#### Unresolved Cases  
- **g1 behavior:** The rule for **g1** may depend on position or value, as observed inconsistencies exist (e.g., step 2 vs. step 4). Further data is needed to confirm.  
- **Boundary conditions:** No evidence of edge cases (e.g., clicking a corner cell with **g1**) was observed in the trajectory.  

**Summary:** For **g2** and **g3**, clicking toggles the cell alone. For **g1**, clicking toggles the cell and its right/down neighbors (if within bounds). Apply rules simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P09

## Glyph g1: Toggle self and right neighbor
**Evidence:**  
- **Step 1:** Clicking D (g1) at value 1 toggled D (1→0) and E (1→0).  
- **Step 3:** Clicking D (g1) at value 0 toggled D (0→1) and E (1→0).  
- **Step 4:** Clicking E (g1) at value 1 toggled E (1→0) and F (1→0).  

**Application:**  
When a g1 cell is clicked, it toggles itself and its immediate right neighbor. This applies regardless of the cell's pre-click value (0 or 1). The rule is consistent across all observed transitions for g1.

---

## Glyph g2: Toggle self and adjacent cell based on pre-click value  
**Evidence:**  
- **Step 2:** Clicking F (g2) at value 0 toggled F (0→1) and C (0→1) (cell above).  
- **Step 7:** Clicking C (g2) at value 1 toggled C (1→0) and B (0→1) (cell to the left).  
- **Step 5:** Clicking F (g2) at value 1 had **no effect**, contradicting the above pattern.  

**Application:**  
For g2, clicking a cell toggles itself and:  
- **If the cell was 0**, the **cell above** (e.g., F→C).  
- **If the cell was 1**, the **cell to the left** (e.g., C→B).  

**Uncertainty:**  
Step 5 (clicking F at value 1) did not change the board, which contradicts the proposed rule. This suggests either an error in the observation or a more complex condition not captured by the current data. The rule is **provisional** and requires further validation.

---

## Glyph g3: Toggle self and right neighbor  
**Evidence:**  
- **Step 8:** Clicking G (g3) at value 0 toggled G (0→1) and H (0→1) (cell to the right).  

**Application:**  
When a g3 cell is clicked, it toggles itself and its immediate right neighbor. This rule is supported by the single observed transition for g3.

---

## Unresolved Cases  
- **g2's behavior when value is 1** (e.g., Step 5) is inconsistent with the proposed rule.  
- **g2's interaction with boundary cells** (e.g., leftmost or topmost cells) is untested.  

**Note:** These rules apply to all boards and goals, as per the task context. The skill is grounded in the observed trajectory H17 and does not assume behavior beyond the provided data.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance P09

#### Glyph g1
**Evidence**:  
- Clicking **D (g1)** (value 0) in step 3 flipped **D** to 1 and **E** (right neighbor) to 0.  
- No other instances of g1 clicks observed.  

**Rule**:  
When a **g1** cell is clicked and its value is **0**, it flips **itself** and its **right neighbor** (if within bounds).  
- **Application**:  
  - For a g1 cell at position (r, c):  
    - If value is **0**, flip (r, c) and (r, c+1).  
    - If value is **1**, no evidence exists to confirm behavior (untested).  

---

#### Glyph g2
**Evidence**:  
- Clicking **C (g2)** (value 0) in step 2 flipped **C** to 1 (no other cells changed).  
- Clicking **F (g2)** (value 0) in step 7 flipped **F** to 1 and **E** (left neighbor) to 1.  

**Rule**:  
When a **g2** cell is clicked and its value is **0**, it flips **itself** and its **left neighbor** (if within bounds).  
- **Application**:  
  - For a g2 cell at position (r, c):  
    - If value is **0**, flip (r, c) and (r, c-1).  
    - If value is **1**, no evidence exists to confirm behavior (untested).  

**Unresolved Case**:  
- Step 2 (clicking C) and step 7 (clicking F) show inconsistent neighbor flips. This may indicate position-specific rules or data ambiguity.  

---

#### Glyph g3
**Evidence**:  
- Clicking **H (g3)** (value 1) in step 1 flipped **H** to 0.  
- Clicking **H (g3)** (value 0) in step 5 flipped **H** to 1.  
- Clicking **G (g3)** (value 0) in step 6 flipped **G** to 1.  

**Rule**:  
When a **g3** cell is clicked, it flips its **own value** (0 ↔ 1) regardless of its current state.  
- **Application**:  
  - For a g3 cell at position (r, c):  
    - Flip (r, c) only.  
    - No other cells are affected.  

---

### Summary  
- **g1** and **g2** rules depend on the cell's value (0 or 1) and affect adjacent cells.  
- **g3** only flips itself.  
- **Unresolved**: g1 and g2 rules for value **1** are untested.  
- **Application**: Use the above rules for new boards, noting uncertainty for untested cases.  

**Trajectory ID**: H18  
**Supported Rules**: g1 (0→self+right), g2 (0→self+left), g3 (flip self).  
**Unresolved**: g1 and g2 behavior for value 1.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P09

#### Glyph g1 (Transition Rules)
**Evidence:**
- **Step 1:** Clicking D (g1, 0) toggles D (1→0) and E (1→0). 
- **Step 5:** Clicking D (g1, 1) toggles D (1→0) and E (1→0). 
- **Step 3:** Clicking E (g1, 0) toggles E (0→1) but F (0) remains unchanged. 

**Inferred Rule:**
When a **g1** cell is clicked:
- If the cell is **0**, it toggles itself and the cell to the **right**.
- If the cell is **1**, it toggles itself and the cell to the **right**.
- **Exception:** In Step 3, clicking E (g1, 0) only toggled E (0→1), not F (0→1). This contradicts the pattern, suggesting either an edge case (e.g., boundary clipping) or incomplete data.

**Application:**
- Clicking a g1 cell toggles itself and the cell to the right. If the right cell is out of bounds, only the clicked cell toggles.

---

#### Glyph g3 (Transition Rules)
**Evidence:**
- **Step 2:** Clicking B (g3, 0) toggles B (0→1) only.
- **Step 4:** Clicking B (g3, 1) toggles B (1→0) and A (1→0).

**Inferred Rule:**
When a **g3** cell is clicked:
- If the cell is **0**, it toggles **itself only**.
- If the cell is **1**, it toggles **itself and the cell to the left**.

**Application:**
- Clicking a g3 cell toggles itself and the cell to the left if the cell is 1; otherwise, only toggles itself.

---

#### Glyph g2 (Transition Rules)
**Evidence:**
- **Step 6:** Clicking C (g2, 1) toggles C (1→0) and B (0→1).

**Inferred Rule:**
When a **g2** cell is clicked:
- If the cell is **1**, it toggles **itself and the cell to the left**.
- **Unobserved Case:** No evidence for clicking a g2 cell with value 0.

**Application:**
- Clicking a g2 cell toggles itself and the cell to the left if the cell is 1. Behavior for value 0 is **untested**.

---

### Summary
- **g1:** Toggles itself and the cell to the right (except Step 3, which may involve boundary clipping or incomplete data).
- **g3:** Toggles itself and the left neighbor if value is 1; otherwise, toggles itself.
- **g2:** Toggles itself and the left neighbor if value is 1. No data for value 0.
- **Unresolved:** Step 3 for g1 and g2's value 0 behavior require further observations.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P09

#### Glyph g1
**Rule:**  
Clicking a g1 cell toggles its value (0 becomes 1, 1 becomes 0). No other cells are affected.  

**Supporting Evidence:**  
- **Trajectory H20, Step 1:** Clicking D (g1, 1) changed it to 0. No other cells changed.  
- **Observation:** Only one example exists, but the rule aligns with the observed behavior.  

**Application Procedure:**  
- When a g1 cell is clicked, toggle its value.  

---

#### Glyph g2  
**Rule:**  
- If the clicked g2 cell is **0**, toggle itself, its **left neighbor**, and **up neighbor** (if in bounds).  
- If the clicked g2 cell is **1**, toggle itself and its **left neighbor** (if in bounds).  

**Supporting Evidence:**  
- **Trajectory H20, Step 2:** Clicking F (g2, 0) toggled itself (F), left (E), and up (C).  
- **Trajectory H20, Step 4:** Clicking F (g2, 1) toggled itself (F) and left (E).  

**Application Procedure:**  
- When a g2 cell is clicked:  
  - If the cell is **0**, toggle itself, left, and up (if valid).  
  - If the cell is **1**, toggle itself and left (if valid).  

---

#### Glyph g3  
**Rule:**  
Clicking a g3 cell toggles its value (0 becomes 1, 1 becomes 0). No other cells are affected.  

**Supporting Evidence:**  
- **Trajectory H20, Step 3:** Clicking H (g3, 0) changed it to 1. No other cells changed.  
- **Observation:** Only one example exists, but the rule aligns with the observed behavior.  

**Application Procedure:**  
- When a g3 cell is clicked, toggle its value.  

---

### Unresolved Cases  
- **g1 and g3:** Only one example each exists. The rules are provisional and may not hold for all states (e.g., clicking a g1 cell when it is 0).  
- **g2:** The rule for g2 when it is 0 includes toggling "up" and "left" neighbors, but no other examples confirm this pattern.  

### Notes  
- Rules apply to the original board state before the click and are applied simultaneously.  
- Boundary clipping ensures out-of-bound cells are ignored.  
- Chained clicks (e.g., toggling a neighbor that triggers another rule) are not triggered.
</trajectory_skill>