<trajectory_skill id="H01">


### Skill for Instance P09

---

#### **Glyph g1 Rules**

**Observations:**
- **Clicking g1 when it is 0:**  
  - **Step 1:** Clicking I (g1, value 0) flips only itself (I) from 0 → 1.  
  - **Step 2:** Clicking E (g1, value 0) flips itself (E) and its right neighbor (F) from 0 → 1 and 1 → 0, respectively.  
  - **Conclusion:** When the clicked cell is 0, **g1 flips itself and its right neighbor** (if the neighbor exists within bounds).  

- **Clicking g1 when it is 1:**  
  - **Step 4:** Clicking E (g1, value 1) flips only itself (E) from 1 → 0.  
  - **Step 6:** Clicking I (g1, value 1) flips only itself (I) from 1 → 0.  
  - **Conclusion:** When the clicked cell is 1, **g1 flips only itself**.  

**Application:**  
- For a g1 button:  
  - If the clicked cell is 0: Flip self and the right neighbor (if it exists).  
  - If the clicked cell is 1: Flip only the self.  

**Supporting Evidence:**  
- Trajectory H01: Steps 1, 2, 4, 6.  

---

#### **Glyph g3 Rules**

**Observations:**  
- **Clicking g3 when it is 1:**  
  - **Step 3:** Clicking G (g3, value 1) flips only itself (G) from 1 → 0.  
  - **Step 5:** Clicking B (g3, value 1) flips only itself (B) from 1 → 0.  
  - **Conclusion:** When the clicked cell is 1, **g3 flips only itself**.  

**Unresolved Case:**  
- No observations exist for clicking a g3 button when the clicked cell is 0. Thus, **the rule for g3 when the clicked cell is 0 cannot be determined** from this trajectory.  

**Application:**  
- For a g3 button:  
  - If the clicked cell is 1: Flip only the self.  
  - If the clicked cell is 0: **Unknown** (no data in this trajectory).  

**Supporting Evidence:**  
- Trajectory H01: Steps 3, 5.  

---

#### **Glyph g2 Rules**

**Observations:**  
- **No clicks on g2 buttons (A, C, F) in the provided trajectory.**  
- Initial state of all g2 buttons (A, C, F) is 1.  

**Conclusion:**  
- **No data is available** to determine the transition rules for g2 in this trajectory.  

**Application:**  
- For a g2 button: **Rules are unknown** based on the provided evidence.  

**Supporting Evidence:**  
- Trajectory H01: No clicks on g2 buttons.  

---

### Summary

- **g1:** Flips self and right neighbor (if exists) when clicked 0; flips self when clicked 1.  
- **g3:** Flips self when clicked 1; insufficient data for 0.  
- **g2:** No data to determine rules.  

**Uncertainty:**  
- g2 rules cannot be inferred from this trajectory.  
- g3 rules for 0-value clicks remain untested.
</trajectory_skill>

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

<trajectory_skill id="H03">


# Skill for Instance P09

## Glyph g1 (buttons D, E, I)
**Observations:**
- Clicking g1 when value=1 (e.g., step 2: button D) flips:
  - **Self** (1→0)
  - **Right neighbor** (E: 1→0)
  - **Down neighbor** (G: 1→0)
- Clicking g1 when value=0 (e.g., step 3: button I) flips:
  - **Self** (0→1)
  - No other cells change.

**Rule:**
- If clicked on **1**, flip **self**, **right**, and **down** neighbors (1→0).
- If clicked on **0**, flip **self** (0→1).
- **Neighbor Table** for g1:
  - (1,1) → 0
  - (0,0) → 1
  - Other combinations (e.g., (1,0)) are not observed.

**Application:**  
When a g1 cell is clicked, check its value. If 1, flip self, right, and down neighbors. If 0, flip self only.

---

## Glyph g2 (buttons A, C, F)
**Observations:**
- Clicking g2 when value=1 (e.g., step 1: button F) flips:
  - **Self** (1→0)
  - **Up neighbor** (C: 0→1)
  - **Left neighbor** (E: 0→1)
- Clicking g2 when value=0 (e.g., step 4: button A) flips:
  - **Self** (0→1)
  - No other cells change.

**Rule:**
- If clicked on **1**, flip **self**, **up**, and **left** neighbors (1→0).
- If clicked on **0**, flip **self** (0→1).
- **Neighbor Table** for g2:
  - (1,0) → 1
  - (0,0) → 1
  - Other combinations (e.g., (1,1)) are not observed.

**Application:**  
When a g2 cell is clicked, check its value. If 1, flip self, up, and left neighbors. If 0, flip self only.

---

## Glyph g3 (buttons B, G, H)
**Observations:**
- Clicking g3 when value=0 (e.g., step 5: button B) flips:
  - **Self** (0→1)
  - No other cells change.
- No data exists for g3 when clicked on **1**.

**Rule:**
- If clicked on **0**, flip **self** (0→1).
- **When clicked on 1**, the effect is **unknown** based on the given trajectory.

**Application:**  
When a g3 cell is clicked, check its value. If 0, flip self. If 1, the effect is not determined by the provided data.

---

## Summary
- **g1** and **g2** have clear rules for both 0 and 1 clicks.
- **g3** only has a confirmed rule for 0-clicks; 1-click behavior is unresolved.
- All rules apply **simultaneously** using the original board state, **clipping at boundaries** (e.g., no neighbors beyond the grid).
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

<trajectory_skill id="H05">


### Skill for Instance P09

This skill derives the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the successful trajectory **H05**. Each rule specifies how clicking a cell with a given glyph affects the board, depending on the clicked cell's state (0 or 1) and its neighbors. The rules apply simultaneously using the original board state and do not trigger chained clicks.

---

#### **Glyph g1 (e.g., buttons D, E, F)**

**Rule:**
- **When clicked on 0**:
  - Flip the clicked cell to **1**.
  - Flip the **right neighbor** (if it exists) to **1** if it was **0**, or to **0** if it was **1**.
- **When clicked on 1**:
  - Flip the clicked cell to **0**.
  - Flip the **right neighbor** (if it exists) to **0** if it was **1**, otherwise leave it unchanged.

**Evidence:**
- **Step 3**: Clicking D (g1, state 1) flipped D and E (1→0).
- **Step 4**: Clicking D (g1, state 0) flipped D and E (0→1).
- **Step 7**: Clicking D (g1, state 1) flipped D (1→0) but left E unchanged (0→0), indicating the right neighbor (E) was 0.

---

#### **Glyph g2 (e.g., buttons A, C)**

**Rule:**
- **When clicked on 0**:
  - Flip the clicked cell to **1**.
  - Flip the **left neighbor**, **down neighbor**, and **right neighbor** (if they exist) to **1** if they were **0**, or to **0** if they were **1**.
- **When clicked on 1**:
  - Flip the clicked cell to **0**.
  - No neighbors are affected.

**Evidence:**
- **Step 1**: Clicking C (g2, state 0) flipped C and B, G, H (0→1).
- **Step 6**: Clicking A (g2, state 1) flipped A (1→0) with no neighbor changes.

---

#### **Glyph g3 (e.g., buttons B, G, H)**

**Rule:**
- **When clicked on 0**:
  - Flip the clicked cell to **1**.
  - Flip the **right neighbor** (if it exists) to **1** if it was **0**, or to **0** if it was **1**.
- **When clicked on 1**:
  - Flip the clicked cell to **0**.
  - No neighbors are affected.

**Evidence:**
- **Step 2**: Clicking G (g3, state 0) flipped G and H (0→1).
- **Step 5**: Clicking B (g3, state 1) flipped B (1→0) with no neighbor changes.

---

### Application Procedure

1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's state** (0 or 1) before the click.
3. **Apply the rule** for that glyph and state:
   - For **g1** and **g2**, flip the clicked cell and update neighbors based on the rule.
   - For **g3**, flip the clicked cell and update the right neighbor if applicable.
4. **Clip at board boundaries** (e.g., no effect for out-of-bounds neighbors).
5. **Apply changes simultaneously** using the original board state.

---

### Unresolved Cases

- **g1**: The rule assumes the right neighbor is always considered, but the trajectory lacks data to confirm behavior when the right neighbor is out of bounds (e.g., for column 3).
- **g2**: The effect on non-adjacent cells (e.g., G and H in Step 1) suggests a possible diagonal or cross-stencil pattern, but this is not fully confirmed by the data.

This skill is grounded in the observed transitions of trajectory **H05** and applies to any 3x3 board with the same glyph layout.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P09

#### Glyph g1
**Evidence**: Clicking button D (g1) when it was 0 flipped it to 1. No other cells changed.  
**Rule**: Clicking a g1 button toggles its own state (0 → 1 or 1 → 0). Neighbors remain unchanged.  
**Application**: When a g1 cell is clicked, its value flips. No neighbor updates are applied.

#### Glyph g2
**Evidence**: Clicking button A (g2) when it was 1 flipped it to 0. No other cells changed.  
**Rule**: Clicking a g2 button toggles its own state. Neighbors remain unchanged.  
**Application**: When a g2 cell is clicked, its value flips. No neighbor updates are applied.

#### Glyph g3
**Evidence**: Clicking buttons G and H (both g3) toggled their states (0 → 1 and 1 → 0, respectively). No other cells changed.  
**Rule**: Clicking a g3 button toggles its own state. Neighbors remain unchanged.  
**Application**: When a g3 cell is clicked, its value flips. No neighbor updates are applied.

#### Summary
All three glyphs (g1, g2, g3) share the same transition rule: clicking a cell toggles its own value (0 ↔ 1) without affecting neighbors. This is supported by the trajectory H06, where every click only altered the clicked cell. No evidence of neighbor interactions or conditional rules (e.g., based on clicked cell value) was observed in this instance. The rules apply universally across glyphs and are independent of the goal or remaining clicks.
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

<trajectory_skill id="H08">


# Skill for Instance P09

## Glyph g1 (buttons D, E, F, I)
**Rule**: When a g1 cell is clicked:
- If the cell is **1**, it flips **itself** and the **cell directly below** (row+1, same column). If the cell below is out of bounds, only self is flipped.
- If the cell is **0**, it flips **only itself**.

**Evidence**:
- **Trajectory H08, Step 1**: Clicking D (g1, value 1) flipped D (from 1→0) and G (from 1→0) (cell below D).
- **Trajectory H08, Step 2**: Clicking I (g1, value 0) flipped I (from 0→1), with no other changes.

## Glyph g2 (buttons A, C)
**Rule**: When a g2 cell is clicked:
- If the cell is **1**, it flips **itself** and the **cell to the left** (same row, column-1). If no left neighbor exists, only self is flipped.
- If the cell is **0**, it flips **only itself**.

**Evidence**:
- **Trajectory H08, Step 4**: Clicking A (g2, value 1) flipped A (from 1→0), with no left neighbor.
- **Trajectory H08, Step 5**: Clicking C (g2, value 1) flipped C (from 1→0) and B (from 0→1) (left neighbor of C).

## Glyph g3 (buttons G, H)
**Rule**: When a g3 cell is clicked:
- It flips **only itself**, regardless of its original value (0 or 1).

**Evidence**:
- **Trajectory H08, Step 3**: Clicking G (g3, value 0) flipped G (from 0→1), with no other changes.
- **Uncertainty**: No observed data for g3 cells with value 1. This rule is provisional and requires further testing.

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the original value** (0 or 1) of the clicked cell.
3. Apply the corresponding rule:
   - **g1**: Flip self and cell below if original value is 1; flip self only if 0.
   - **g2**: Flip self and left neighbor (if exists) if original value is 1; flip self only if 0.
   - **g3**: Flip self only (provisional rule; untested for value 1).
4. **Clip changes at board boundaries** (e.g., no cell below a bottom-row cell).
5. **Apply all changes simultaneously** using the original board state before the click.

**Unresolved Cases**:
- The behavior of g3 when clicked on a cell with value 1 is untested. Further observations are needed to confirm or revise this rule.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P09

#### **Glyph g1**
- **Observed transitions**:  
  - When clicked cell is **0** (e.g., E in step 2, D in step 7):  
    - **E (0) → flips itself and the cell below (H)**.  
    - **D (0) → flips itself and the cell to the right (E)**.  
  - When clicked cell is **1** (e.g., E in step 3, D in step 5):  
    - **E (1) → flips only itself**.  
    - **D (1) → flips itself and the cell diagonally down-right (H)**.  

- **Inferred rule**:  
  For **g1**, the effect depends on the **clicked cell's state** and **position**:  
  - **If clicked cell is 0**:  
    - **Flips itself and the cell to the right** (if the clicked cell is on the left edge, e.g., D).  
    - **Flips itself and the cell below** (if the clicked cell is in the middle, e.g., E).  
  - **If clicked cell is 1**:  
    - **Flips itself and the cell diagonally down-right** (if possible, e.g., D in step 5).  
    - **Flips only itself** (if the cell diagonally down-right is out of bounds, e.g., E in step 3).  

- **Uncertainty**:  
  The inconsistency in neighbor selection (right vs. down) when clicked cell is 0 suggests position-dependent behavior, which contradicts the rule that "buttons with the same glyph share a transition rule." Further evidence is needed to resolve this ambiguity.

---

#### **Glyph g2**
- **Observed transition**:  
  - Clicking **F (g2, 0)** in step 6:  
    - **F (0) → flips itself and the left neighbor (E)**.  

- **Inferred rule**:  
  For **g2**, when the clicked cell is **0**, it **flips itself and the cell to the left**.  
  - No observations for g2 when clicked cell is **1**, so the rule for this state is **untested**.

---

#### **Glyph g3**
- **Observed transitions**:  
  - Clicking **B (g3, 0)** in step 1:  
    - **B (0) → flips only itself**.  
  - Clicking **G (g3, 0)** in step 4:  
    - **G (0) → flips only itself**.  

- **Inferred rule**:  
  For **g3**, when the clicked cell is **0**, it **flips only itself**.  
  - No observations for g3 when clicked cell is **1**, so the rule for this state is **untested**.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's state (0 or 1)** before the click.  
3. **Apply the corresponding rule**:  
   - **g1**:  
     - If clicked cell is **0**:  
       - Flip **itself** and **the cell to the right** (if on the left edge) or **the cell below** (if in the middle).  
     - If clicked cell is **1**:  
       - Flip **itself** and **the cell diagonally down-right** (if possible) or **only itself** (if out of bounds).  
   - **g2**:  
     - If clicked cell is **0**:  
       - Flip **itself** and **the cell to the left**.  
   - **g3**:  
     - If clicked cell is **0**:  
       - Flip **only itself**.  

4. **Clip at board boundaries** (no changes outside the grid).  
5. **Update all cells simultaneously** using the original board state.  

---

### **Unresolved Cases**
- **g1** rules for **clicked cell = 1** and **clicked cell = 0** show position-dependent behavior. This may require additional observations to confirm.  
- **g2** and **g3** rules for **clicked cell = 1** are **untested** and require further evidence.  

**Trajectory evidence**:  
- g1: Steps 2, 3, 5, 7 (H09).  
- g2: Step 6 (H09).  
- g3: Steps 1, 4 (H09).
</trajectory_skill>

<trajectory_skill id="H10">


# Skill for Instance P09

## Glyph g1
**Evidence:**  
- Clicking **E** (g1, original value 1) flipped only E (from 1 to 0).  
- Clicking **D** (g1, original value 1) flipped D and E (from 1 to 0).  
- Clicking **I** (g1, original value 0) flipped only I (from 0 to 1).  

**Rule:**  
When **g1** is clicked:  
- If the clicked cell is **1**, it flips the clicked cell and its **right neighbor** (if within bounds).  
- If the clicked cell is **0**, it flips only the clicked cell.  

**Application:**  
For a clicked cell with glyph **g1**:  
- If original value is **1**, flip the clicked cell and its right neighbor.  
- If original value is **0**, flip only the clicked cell.  

**Unresolved Cases:**  
- Inconsistent behavior for g1 when clicked on 1 (e.g., why clicking E did not flip F in H10's first step but clicking D did flip E). This may require more data to resolve.  

---

## Glyph g2  
**Evidence:**  
- Clicking **F** (g2, original value 0) flipped F, its **upper neighbor** (C), and **left neighbor** (E) from 0 to 1 (step 2 of H10).  
- Clicking **F** (g2, original value 0) again later flipped only F (step 7 of H10).  

**Rule:**  
When **g2** is clicked:  
- If the clicked cell is **0**, it flips the clicked cell, its **upper neighbor**, and **left neighbor** (if within bounds).  
- If the clicked cell is **1**, the rule is untested.  

**Application:**  
For a clicked cell with glyph **g2**:  
- If original value is **0**, flip the clicked cell, upper, and left neighbors.  
- If original value is **1**, the effect is unknown (no evidence).  

**Unresolved Cases:**  
- Inconsistent behavior when clicking g2 on 0 (e.g., why step 7 flipped only F while step 2 flipped C, E, and F). This may depend on neighbor values (e.g., flipping only if neighbors are 0).  

---

## Glyph g3  
**Evidence:**  
- Clicking **B** (g3, original value 0) had **no effect** on the board (step 6 of H10).  

**Rule:**  
When **g3** is clicked:  
- If the clicked cell is **0**, it may **not affect any cells** (e.g., no flips).  
- If the clicked cell is **1**, the rule is untested.  

**Application:**  
For a clicked cell with glyph **g3**:  
- If original value is **0**, do nothing.  
- If original value is **1**, the effect is unknown.  

**Unresolved Cases:**  
- No evidence for g3 when clicked on 1. The lack of change when clicking B (g3, 0) suggests it may have no effect, but this requires further testing.  

---

## Summary  
- **g1** flips itself and its right neighbor when clicked on 1, or itself when clicked on 0.  
- **g2** flips itself, upper, and left neighbors when clicked on 0 (but behavior may depend on neighbor values).  
- **g3** has no observed effect when clicked on 0, and no data for 1.  

**Unresolved:**  
- Inconsistent behavior for g1 and g2 requires further observations to confirm rules.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P09

#### Glyph g1
**Evidence**:  
- **Step 4**: Clicking button **D** (g1, original value 1) flipped **D**, **E**, and **G**.  
  - **D** (row 2, column 1) had right neighbor **E** (row 2, column 2) and down neighbor **G** (row 3, column 1).  
  - After the click, **D**, **E**, and **G** flipped from 1 → 0.  

- **Step 2**: Clicking button **I** (g1, original value 1) flipped only **I**.  
  - **I** (row 3, column 3) has no right or down neighbors (board boundaries).  

**Rule**:  
When a **g1** cell is clicked and its original value is **1**, it flips itself, its **right neighbor**, and its **down neighbor** (if they exist).  

**Application Procedure**:  
- Identify the clicked cell's position.  
- Flip the clicked cell.  
- Flip the right neighbor (if column < 3).  
- Flip the down neighbor (if row < 3).  

---

#### Glyph g3  
**Evidence**:  
- **Step 1**: Clicking **H** (g3, original value 0) flipped only **H** (0 → 1).  
- **Step 3**: Clicking **H** (g3, original value 1) flipped only **H** (1 → 0).  

**Rule**:  
When a **g3** cell is clicked, it flips itself **regardless of its original value** (0 or 1). No neighbors are affected.  

**Application Procedure**:  
- Flip the clicked cell.  

---

#### Glyph g2  
**Evidence**:  
- **No recorded actions** in the provided trajectory involve buttons with **g2** (A, C, F).  
- No changes to cells with **g2** are observed in the trajectory.  

**Rule**:  
**Insufficient data** to determine the transition rule for **g2** from the provided trajectory.  

**Application Procedure**:  
- Cannot be determined from the given observations.  

---

### Summary  
- **g1**: Flips the clicked cell, its right, and down neighbors (if they exist) when the clicked cell is **1**.  
- **g3**: Flips the clicked cell only, regardless of its original value.  
- **g2**: No evidence to infer the rule from the given trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P09

#### Glyph g1
**Rule**: When a cell with glyph **g1** is clicked and its original value is **0**, it **flips itself**. If the original value is **1**, the effect is **not observed** in the provided trajectory.  
**Evidence**:  
- **Step 1**: Clicking **E (g1, 0)** flipped **E** from 0 to 1. No neighbors changed.  
- **Step 7**: Clicking **I (g1, 0)** flipped **I** from 0 to 1. No neighbors changed.  
**Application**:  
- If a **g1** cell is **0**, flip it.  
- If a **g1** cell is **1**, no change is inferred from the data (unresolved case).  

---

#### Glyph g2
**Rule**: When a cell with glyph **g2** is clicked and its original value is **0**, it **flips itself** and its **up neighbor** (if it exists). If the original value is **1**, the effect is **not observed** in the provided trajectory.  
**Evidence**:  
- **Step 2**: Clicking **F (g2, 0)** flipped **F** (from 0 to 1) and its **up neighbor C** (from 0 to 1).  
- **Step 3**: Clicking **A (g2, 0)** flipped **A** (from 0 to 1). No up neighbor exists (top-left corner), so only **A** changed.  
**Application**:  
- If a **g2** cell is **0**, flip it and its **up neighbor** (if in bounds).  
- If a **g2** cell is **1**, no change is inferred from the data (unresolved case).  

---

#### Glyph g3
**Rule**: When a cell with glyph **g3** is clicked, it **flips itself** regardless of its original value (**0** or **1**).  
**Evidence**:  
- **Step 4**: Clicking **G (g3, 0)** flipped **G** (from 0 to 1). No neighbors changed.  
- **Step 5**: Clicking **B (g3, 0)** flipped **B** (from 0 to 1). No neighbors changed.  
- **Step 6**: Clicking **G (g3, 1)** flipped **G** (from 1 to 0). No neighbors changed.  
**Application**:  
- Always flip the **g3** cell itself, regardless of its original value.  

---

### Summary of Applicability and Uncertainties
- **g1** and **g2** have **unresolved cases** when clicked on **1** (no data).  
- **g3** has a **complete rule** for both **0** and **1**.  
- Rules apply **independently of board boundaries** and **do not trigger chained clicks**.  
- **Trajectory H12** confirms the rules for **g1**, **g2**, and **g3** as described.  

This skill can be applied to predict board states for new configurations with the same glyphs.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for Instance P09

## Glyph g1
**Evidence:**  
- Clicking **E** (g1, original value 0) flipped E and its right neighbor **F** (from 1→0).  
- Clicking **D** (g1, original value 0) flipped D and its right neighbor **E** (from 0→1).  

**Rule:**  
When a **g1** button is clicked with original value **0**, it flips the clicked cell and its **right neighbor** (if it exists).  

**Unresolved Cases:**  
- No observations for **g1** clicked with original value **1**.  

---

## Glyph g2
**Evidence:**  
- Clicking **C** (g2, original value 1) flipped C and its **left neighbor** **B** (from 0→1).  

**Rule:**  
When a **g2** button is clicked with original value **1**, it flips the clicked cell and its **left neighbor** (if it exists).  

**Unresolved Cases:**  
- No observations for **g2** clicked with original value **0**.  

---

## Glyph g3
**Evidence:**  
- Clicking **H** (g3, original value 1) flipped only H.  
- Clicking **B** (g3, original value 1) flipped only B.  
- Clicking **G** (g3, original value 0) flipped only G.  
- Clicking **H** (g3, original value 0) flipped only H.  

**Rule:**  
When a **g3** button is clicked, it **always flips the clicked cell** regardless of its original value.  

**Unresolved Cases:**  
- No evidence of neighbor effects for **g3**.  

---

## Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** for the glyph:  
   - **g1 (original 0):** Flip clicked cell and right neighbor.  
   - **g2 (original 1):** Flip clicked cell and left neighbor.  
   - **g3:** Flip clicked cell only.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).  

**Cited Trajectories:**  
- **H13** (steps 2, 4, 7, 8 for g1/g2/g3).  

**Uncertainty:**  
- Rules for **g1 (original 1)** and **g2 (original 0)** are not observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P09

## Glyph g1 Rules
**Evidence:**  
- Clicking **D** (g1, 0) flipped **D**, **E**, and **G** (right and down neighbors).  
- Clicking **I** (g1, 0) only flipped **I** (no right/down neighbors).  

**Rule:**  
When a **g1** cell is clicked and its value is **0**, it flips **itself**, its **right neighbor**, and its **down neighbor** (if they exist).  

**Unresolved:**  
No evidence for g1 when clicked on **1**.  

---

## Glyph g2 Rules  
**Evidence:**  
- Clicking **F** (g2, 1) flipped **F** and its **left neighbor E**.  

**Rule:**  
When a **g2** cell is clicked and its value is **1**, it flips **itself** and its **left neighbor** (if it exists).  

**Unresolved:**  
No evidence for g2 when clicked on **0**.  

---

## Glyph g3 Rules  
**Evidence:**  
- Clicking **H** (g3, 0) and **B** (g3, 0) only flipped **themselves**.  

**Rule:**  
When a **g3** cell is clicked and its value is **0**, it flips **only itself**.  

**Unresolved:**  
No evidence for g3 when clicked on **1**.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check its original value (0 or 1)**.  
3. **Apply the corresponding rule** for that glyph and value.  
   - For **g1 (0)**: Flip the cell, right, and down neighbors (if in bounds).  
   - For **g2 (1)**: Flip the cell and left neighbor (if in bounds).  
   - For **g3 (0)**: Flip only the cell.  
4. **Use original values** of all cells before applying changes.  

**Note:** Rules for **g1 (1)**, **g2 (0)**, and **g3 (1)** are **untested** and require further observation.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance P09

#### **Glyph g1**
- **Evidence**: No clicks on any g1 buttons (D, E, I) were recorded in the trajectory.  
- **Conclusion**: The transition rule for **g1** cannot be determined from the provided data. No observations are available to infer its behavior.

---

#### **Glyph g2**
- **Evidence**:
  1. **Step 2**: Clicking **C (g2)** (value 0) flipped **C** (0→1) and **B** (0→1).  
     - **Clicked cell**: Flipped (0→1).  
     - **Left neighbor (B)**: Flipped (0→1).  
  2. **Step 5**: Clicking **A (g2)** (value 1) flipped **A** (1→0). No neighbors changed (no left neighbor for A).  
  3. **Step 6**: Clicking **C (g2)** (value 1) flipped **C** (1→0) and **B** (0→1).  
     - **Clicked cell**: Flipped (1→0).  
     - **Left neighbor (B)**: Flipped (0→1).  

- **Rule**:  
  When a **g2** cell is clicked:  
  - **Always flip the clicked cell**.  
  - **Flip the left neighbor** (if it exists) **regardless of the clicked cell's original value (0 or 1)**.  
  - **No other neighbors** are affected.  
  - **Boundary handling**: If the clicked cell is on the left edge (e.g., A), the left neighbor does not exist, so only the clicked cell is flipped.  

---

#### **Glyph g3**
- **Evidence**:
  1. **Step 1**: Clicking **G (g3)** (value 0) flipped **G** (0→1). No neighbors changed.  
  2. **Step 3**: Clicking **B (g3)** (value 1) flipped **B** (1→0). No neighbors changed.  
  3. **Step 4**: Clicking **H (g3)** (value 1) flipped **H** (1→0). No neighbors changed.  

- **Rule**:  
  When a **g3** cell is clicked:  
  - **Always flip the clicked cell**.  
  - **No neighbors** are affected.  
  - **Boundary handling**: No edge cases apply since no neighbors are modified.  

---

### Application Procedure
- **For g2**: Clicking a **g2** cell flips the cell and its **left neighbor** (if present).  
- **For g3**: Clicking a **g3** cell flips only the cell itself.  
- **For g1**: No rule is known; avoid assumptions.  

**Caveats**:  
- The **g2** rule is inferred from limited data (only two clicks on g2 with different values).  
- The **g1** rule remains **undetermined** due to lack of observations.  
- All changes occur **simultaneously** based on the original board state.  

**Trajectory ID**: H15 (used for all inferences).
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

<trajectory_skill id="H17">


### Skill for Instance P09

#### **Glyph g1: Flip Self and Right Neighbor**
- **Evidence**: 
  - Clicking D (g1) when it was 1 flipped D and E (right neighbor).
  - Clicking E (g1) when it was 0 flipped E and F (right neighbor).
  - Clicking D (g1) when it was 0 flipped D and E (right neighbor).
- **Rule**: 
  - When a cell with glyph **g1** is clicked, **flip the clicked cell and its right neighbor**, regardless of the clicked cell's original value (0 or 1).
- **Application**: 
  - For any g1 cell, flip the cell and its right neighbor simultaneously. If the right neighbor is out of bounds (e.g., column 3), only the clicked cell is flipped.

---

#### **Glyph g2: Conditional Neighbor Flips**
- **Evidence**: 
  - Clicking F (g2) when it was 0 flipped F (self), C (up neighbor), and E (left neighbor) **only if those neighbors were 0** (observed in step H17-2).
  - Clicking F (g2) when it was 0 again flipped only F (self) **if neighbors were 1** (observed in step H17-5).
  - Clicking C (g2) when it was 1 flipped C (self) and B (left neighbor) **only if B was 0** (observed in step H17-7).
- **Rule**: 
  - When a cell with glyph **g2** is clicked:
    - **Always flip the clicked cell**.
    - **If the clicked cell was 0**, also flip the **up and left neighbors** **only if they are 0**.
    - **If the clicked cell was 1**, also flip the **left neighbor** **only if it is 0**.
- **Application**: 
  - For any g2 cell, flip the cell. If the clicked cell was 0, check up and left neighbors: flip them if they are 0. If the clicked cell was 1, check left neighbor: flip it if it is 0. Boundary checks apply (e.g., no up neighbor for row 1).

---

#### **Glyph g3: Flip Self Only**
- **Evidence**: 
  - Clicking G (g3) when it was 0 flipped only G (self).
- **Rule**: 
  - When a cell with glyph **g3** is clicked, **flip the clicked cell** regardless of its original value (0 or 1).
- **Application**: 
  - For any g3 cell, flip the cell. No neighbor changes occur.

---

### **Unresolved Cases**
- **g2**: No observed data for g2 clicked on 1 with left neighbor 1. The rule assumes the left neighbor is flipped only if it is 0, but this is not tested.
- **g3**: Only one observed click (g3 on 0). No data for g3 clicked on 1. The rule assumes self-flip applies to both 0 and 1, but this is unverified.

### **Summary**
- **g1**: Always flip self and right neighbor.
- **g2**: Flip self; additional flips depend on clicked cell's value and neighbor values.
- **g3**: Always flip self.

This skill applies to any board with glyphs g1, g2, g3, using the same transition rules.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance P09

#### Glyph g1
**Evidence:**  
- Clicking D (g1, value 0) flipped D from 0 to 1 (step 3 of trajectory H18).  
- No other changes occurred in this step.  

**Rule:**  
Clicking a **g1** cell flips the **clicked cell itself** regardless of its original value (0 or 1). No neighbors are affected.  

**Application:**  
When a g1 cell is clicked, its value is toggled (0→1 or 1→0). Neighboring cells remain unchanged.  

---

#### Glyph g2
**Evidence:**  
- Clicking C (g2, value 0) flipped C from 0 to 1 (step 2 of trajectory H18).  
- Clicking A (g2, value 1) flipped A from 1 to 0 (step 4 of trajectory H18).  
- Clicking F (g2, value 0) flipped F from 0 to 1 (step 7 of trajectory H18).  

**Rule:**  
Clicking a **g2** cell flips the **clicked cell itself** regardless of its original value (0 or 1). No neighbors are affected.  

**Application:**  
When a g2 cell is clicked, its value is toggled (0→1 or 1→0). Neighboring cells remain unchanged.  

---

#### Glyph g3
**Evidence:**  
- Clicking H (g3, value 1) flipped H from 1 to 0 (step 1 of trajectory H18).  
- Clicking H (g3, value 0) flipped H from 0 to 1 (step 5 of trajectory H18).  
- Clicking G (g3, value 0) flipped G from 0 to 1 (step 6 of trajectory H18).  

**Rule:**  
Clicking a **g3** cell flips the **clicked cell itself** regardless of its original value (0 or 1). No neighbors are affected.  

**Application:**  
When a g3 cell is clicked, its value is toggled (0→1 or 1→0). Neighboring cells remain unchanged.  

---

### Notes on Uncertainty  
- **No evidence of neighbor effects:** All observed transitions in the trajectory only involved the clicked cell. The rules for neighbors (e.g., "down_right" or "self") are not supported by the data.  
- **Unresolved cases:** The rules for glyphs g1, g2, and g3 are inferred solely based on self-flipping behavior. Neighbor interactions (if any) remain untested in this trajectory.  

This skill applies to any 3x3 board with these glyphs, assuming the same transition rules.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P09

#### Glyph g1  
**Evidence:**  
- **Click on D (g1, 0):** Flips D (0→1), E (1→0), and G (1→0).  
- **Click on E (g1, 1):** Flips E (1→0) only.  
- **Click on D (g1, 1):** Flips D (1→0) and E (1→0).  

**Rule:**  
When a **g1** button is clicked:  
- **If the clicked cell is 0:** Flip the clicked cell, its **right neighbor**, and its **down neighbor**.  
- **If the clicked cell is 1:** Flip the clicked cell to 0. Additionally, for each neighbor:  
  - If the neighbor was **1**, flip it to 0.  
  - If the neighbor was **0**, leave it unchanged.  

**Application:**  
- Clicking g1 on 0 triggers a flip of the cell and its right/down neighbors.  
- Clicking g1 on 1 flips the cell to 0 and only affects neighbors that were originally 1.  

#### Glyph g3  
**Evidence:**  
- **Click on B (g3, 0):** Flips B (0→1) and its **down neighbor E (0→1)**.  
- **Click on B (g3, 1):** Flips B (1→0) only.  

**Rule:**  
When a **g3** button is clicked:  
- **If the clicked cell is 0:** Flip the clicked cell and its **down neighbor**.  
- **If the clicked cell is 1:** Flip the clicked cell to 0 only.  

**Application:**  
- Clicking g3 on 0 flips the cell and its down neighbor.  
- Clicking g3 on 1 flips the cell to 0 without affecting neighbors.  

#### Glyph g2  
**Evidence:**  
- **Click on C (g2, 1):** Flips C (1→0) only.  

**Rule:**  
When a **g2** button is clicked:  
- **If the clicked cell is 1:** Flip the clicked cell to 0.  
- **If the clicked cell is 0:** Unobserved in this trajectory.  

**Application:**  
- Clicking g2 on 1 flips the cell to 0.  
- No data available for g2 clicked on 0.  

---

### Summary  
- **g1** and **g3** rules are fully determined by the trajectory.  
- **g2** has limited evidence (only observed when clicked on 1).  
- Rules apply to all cells, respecting board boundaries (no out-of-bounds changes).  
- Changes are applied simultaneously using the original board state.  

**Trajectory IDs Cited:** H19 (all steps).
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