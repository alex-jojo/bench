<trajectory_skill id="H01">


### Skill for Instance P08

#### Glyph g1
**Observed Evidence:**
- Clicking **E (g1)** when it was `1` flipped it to `0` (H01 step 2).
- Clicking **E (g1)** when it was `0` flipped it to `1` (H01 step 5).
- Clicking **B (g1)** when it was `0` flipped it to `1` (H01 step 6).

**Rule:**
- **Clicking any g1 button flips the clicked cell only**, regardless of its current value (0 or 1). No neighbors are affected.  
- **Stencil:** Self (no neighbors).  
- **Clicked Update:** Flip (0 → 1, 1 → 0).  

**Application:**  
When a g1 button is clicked, the cell's value is inverted. No other cells are modified.

---

#### Glyph g2
**Observed Evidence:**
- Clicking **G (g2)** when it was `1` flipped it to `0` (H01 step 1).  
- Clicking **C (g2)** when it was `0` flipped it to `1` and its **left neighbor (B)** from `0` to `1` (H01 step 3).  
- Clicking **D (g2)** when it was `1` flipped it to `0` (H01 step 4).  

**Rule:**
- **If the clicked g2 cell is `1`:** Flip the cell only.  
- **If the clicked g2 cell is `0`:** Flip the cell **and its left neighbor**.  
- **Stencil for `0`:** Self + left neighbor.  
- **Stencil for `1`:** Self.  

**Application:**  
When a g2 button is clicked:  
- If the cell is `0`, flip it and its left neighbor.  
- If the cell is `1`, flip it only.  
- At board boundaries (e.g., leftmost column), left neighbor is ignored.

---

#### Glyph g3
**Observed Evidence:**  
- **No clicks on g3 buttons (A, F, H)** in the provided trajectory.  

**Rule:**  
- **No evidence** is available to determine the transition rules for g3 in this trajectory.  
- **Uncertainty:** The rules for g3 cannot be inferred from the given data.  

**Application:**  
- Requires further observations involving g3 buttons to determine their behavior.

---

### Summary
- **g1:** Flips only the clicked cell (regardless of value).  
- **g2:** Flips self only if `1`; flips self and left neighbor if `0`.  
- **g3:** No observed behavior in this trajectory.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance P08

#### **Glyph g1 (Buttons B, E, I)**
- **Observed Evidence**:  
  - Clicking **I (g1)** on value **0** flipped it to **1** (Trajectory H02, Step 2).  
  - Clicking **I (g1)** on value **0** **did not** flip it (Trajectory H02, Step 5).  
- **Inferred Rule**:  
  When a **g1** cell is clicked:  
  - If the **clicked cell is 0**, it **flips to 1** **only if** its **up neighbor (F or H)** is **0** (observed in Step 2). However, this rule is **not confirmed** due to conflicting evidence (Step 5).  
  - **Unresolved**: Whether the flip depends on other neighbors or board boundaries.  
- **Application**:  
  Clicking a **g1** cell on **0** may flip it, but this is **not guaranteed** without verifying neighbor states.

---

#### **Glyph g2 (Buttons C, D, G)**
- **Observed Evidence**:  
  - Clicking **C (g2)** on value **1** flipped it to **0** (Trajectory H02, Step 1).  
  - Clicking **G (g2)** on value **1** flipped it to **0** (Trajectory H02, Step 3).  
  - Clicking **D (g2)** on value **1** **did not** flip it (Trajectory H02, Step 4).  
- **Inferred Rule**:  
  When a **g2** cell is clicked:  
  - If the **clicked cell is 1**, it **flips to 0** **only if** its **up neighbor (A or D)** is **1** (observed in Steps 1 and 3). However, this rule is **not confirmed** due to conflicting evidence (Step 4).  
  - **Unresolved**: Whether the flip depends on other neighbors or board boundaries.  
- **Application**:  
  Clicking a **g2** cell on **1** may flip it, but this is **not guaranteed** without verifying neighbor states.

---

#### **Glyph g3 (Buttons A, F, H)**
- **Observed Evidence**:  
  - Clicking **A (g3)** on value **1** **did not** flip it (Trajectory H02, Step 7).  
  - Clicking **H (g3)** on value **1** **did not** flip it (Trajectory H02, Step 6).  
- **Inferred Rule**:  
  When a **g3** cell is clicked:  
  - If the **clicked cell is 1**, it **does not flip**.  
  - **Unresolved**: Behavior when clicked on **0** (no observations).  
- **Application**:  
  Clicking a **g3** cell on **1** has **no effect**. Behavior for **0** is **unknown**.

---

### **Summary of Application**  
- **g1**: Clicking on **0** may flip it (uncertain).  
- **g2**: Clicking on **1** may flip it (uncertain).  
- **g3**: Clicking on **1** has no effect.  

**Caveats**:  
- Rules are **not fully validated** due to limited data (e.g., g1 and g2 have conflicting observations).  
- **Unresolved**: Neighbor dependencies and behavior for unobserved states (e.g., g3 on 0).  
- **Use with caution**: Apply these rules while monitoring neighbor states and board boundaries.  

**Trajectory Cited**: H02 (Steps 1–8).
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Instance P08

## Glyph g1
**Rule:** Clicking a `g1` button flips the clicked cell (0→1 or 1→0).  
**Evidence:**  
- Trajectory H03, step 4: Clicked `I` (g1, value 0) → flipped to 1.  
- Trajectory H03, step 7: Clicked `I` (g1, value 1) → flipped to 0.  
**Application:** When a `g1` button is clicked, its value is inverted regardless of its original state.  

---

## Glyph g2
**Rule:** Clicking a `g2` button flips the clicked cell (0→1 or 1→0).  
**Evidence:**  
- Trajectory H03, step 2: Clicked `G` (g2, value 1) → flipped to 0.  
- Trajectory H03, step 5: Clicked `C` (g2, value 0) → flipped to 1.  
- Trajectory H03, step 6: Clicked `D` (g2, value 0) → flipped to 1.  
**Application:** When a `g2` button is clicked, its value is inverted regardless of its original state.  

---

## Glyph g3
**Rule:** Clicking a `g3` button flips the clicked cell **only if it is 1** (1→0). The effect when clicked on 0 is **not observed** in this trajectory.  
**Evidence:**  
- Trajectory H03, step 1: Clicked `F` (g3, value 1) → flipped to 0.  
- Trajectory H03, step 3: Clicked `A` (g3, value 1) → flipped to 0.  
**Uncertainty:** No observations exist for `g3` buttons clicked on 0. The rule for 0 is **unresolved**.  

---

## Summary of Applicability
- **g1** and **g2** rules are fully supported by observed transitions.  
- **g3** rule applies only to 1s in the observed data; behavior for 0s is unknown.  
- All changes occur **simultaneously** using the original board state. Neighboring cells are **not affected** in the observed steps for all glyphs.  

**Note:** This skill is based on the provided trajectory (H03). Unobserved cases (e.g., `g3` on 0) require further testing.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P08

#### **Glyph g1**
- **Observations**: Clicking button I (g1) in state `110100000` (I=0) results in `110100001` (I=1). Only the clicked cell changes.
- **Rule**: When a g1 cell is clicked, it flips its own value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: Trajectory H04, step 3 (click I). No neighbor changes observed.
- **Uncertainty**: No evidence of neighbor effects; rule applies only to self-flip.

#### **Glyph g2**
- **Observations**: Clicking C (g2) in state `111100011` (C=1) results in `110100011` (C=0). Clicking G (g2) in state `000100001` (G=0) results in `000100101` (G=1). Only the clicked cell changes in both cases.
- **Rule**: When a g2 cell is clicked, it flips its own value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: Trajectory H04, steps 1 (click C) and 5 (click G). No neighbor changes observed.
- **Uncertainty**: No evidence of neighbor effects; rule applies only to self-flip.

#### **Glyph g3**
- **Observations**: Clicking H (g3) in state `110100011` (H=1) results in `110100000` (H=0). Clicking A (g3) in state `000100001` (A=1) results in `000100001` (A=0). Only the clicked cell changes in both cases.
- **Rule**: When a g3 cell is clicked, it flips its own value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: Trajectory H04, steps 2 (click H) and 4 (click A). No neighbor changes observed.
- **Uncertainty**: No evidence of neighbor effects; rule applies only to self-flip.

---

### **Application Procedure**
- **Step 1**: Identify the glyph of the clicked button using the layout.
- **Step 2**: Flip the value of the clicked cell (0→1 or 1→0).
- **Step 3**: Apply the change to the board simultaneously, using the original state for all calculations.
- **Step 4**: Do not modify any other cells (no neighbor effects observed in this instance).

**Note**: The observed behavior for all glyphs is strictly self-flip. No neighbor interactions were detected in the provided trajectory. This skill is derived from the evidence in trajectory H04. Unresolved cases (e.g., neighbor effects) remain untested due to insufficient data.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Instance P08

## Glyph g1
**Observations:**
- Clicking button I (g1) when it was `1` flipped it to `0` (Trajectory H05, step 2).
- Clicking button I (g1) when it was `0` flipped it to `1` (Trajectory H05, step 4).

**Rule:**
When a `g1` button is clicked, the **clicked cell flips** (0→1 or 1→0). No neighboring cells are affected. This is consistent across observed transitions for g1.

**Application:**
Clicking any `g1` button toggles its own value, regardless of its initial state. Neighboring cells remain unchanged.

---

## Glyph g2
**Observations:**
- Clicking button C (g2) when it was `0` flipped it to `1` (Trajectory H05, step 1).
- Clicking button G (g2) when it was `1` flipped it to `0` (Trajectory H05, step 3).
- Clicking button C (g2) when it was `1` flipped it to `0` (Trajectory H05, step 5).

**Rule:**
When a `g2` button is clicked, the **clicked cell flips** (0→1 or 1→0). No neighboring cells are affected. This is consistent across observed transitions for g2.

**Application:**
Clicking any `g2` button toggles its own value, regardless of its initial state. Neighboring cells remain unchanged.

---

## Glyph g3
**Observations:**
- No `g3` buttons were clicked in the provided trajectory. Buttons A, F, and H are `g3`, but they were never clicked.

**Rule:**
Insufficient data to determine the transition rule for `g3`. The observed trajectory does not include any clicks on `g3` buttons, so their behavior cannot be inferred from this evidence.

**Application:**
The effect of clicking a `g3` button is unknown based on the provided data. Further observations involving `g3` are required to determine its rule.

---

### Summary
- **g1** and **g2** buttons toggle their own value when clicked, with no effect on neighbors.
- **g3** behavior is **undetermined** from this trajectory.
</trajectory_skill>

<trajectory_skill id="H06">


# Transition Rules for Glyphs in Instance P08

## **g1**
- **Observed Behavior**: When a g1 cell is clicked and its value is **1**, it **flips itself** and its **down neighbor** (if within bounds). 
- **Supporting Evidence**: 
  - **Step 3** (clicking E, value 1): E flipped from 1→0, and H (down neighbor) flipped from 0→1.
  - **Step 2** (clicking I, value 1): I flipped from 1→0 (no down neighbor exists, so only self-flip).
- **Uncertainty**: No data on g1 clicked when value is 0. Rules for 0 are untested.

---

## **g2**
- **Observed Behavior**: Clicking a g2 cell always **flips itself**, regardless of its current value (0 or 1). No neighbors are affected.
- **Supporting Evidence**: 
  - **Step 1** (clicking G, value 0): G flipped from 0→1.
  - **Step 5** (clicking G, value 1): G flipped from 1→0.
- **Uncertainty**: No neighbor interactions observed. Rules apply only to self-flip.

---

## **g3**
- **Observed Behavior**: When a g3 cell is clicked and its value is **1**, it **flips itself**. 
- **Supporting Evidence**: 
  - **Step 4** (clicking A, value 1): A flipped from 1→0.
- **Uncertainty**: No data on g3 clicked when value is 0. Rules for 0 are untested.

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** before the click.
3. **Apply the rule**:
   - **g1**: If value is 1, flip the cell and its down neighbor (if within bounds).
   - **g2**: Always flip the cell itself.
   - **g3**: If value is 1, flip the cell itself.
4. **Clip changes** at board boundaries (no effect beyond edges). Updates occur **simultaneously** using the original board state.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance P08

#### Glyph g1
**Evidence**:  
- **Click E (g1, value 1)**: Flips E to 0 (only self).  
- **Click B (g1, value 0)**: Flips B to 1 and E (down neighbor) from 0 to 1.  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- If the clicked cell is **0**, flip **the clicked cell and its down neighbor** (if within bounds).  

**Application**:  
- For any g1 cell, check its value before clicking.  
  - If **1**, flip it.  
  - If **0**, flip it and the cell directly below (e.g., B → E, C → F, G → H, etc.).  

---

#### Glyph g2  
**Evidence**:  
- **Click D (g2, value 1)**: Flips D to 0 (only self).  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- **Uncertainty**: No observed data for g2 clicked on **0**.  

**Application**:  
- For any g2 cell, if it is **1**, flip it.  
- If clicked on **0**, the effect is **untested** and **unknown**.  

---

#### Glyph g3  
**Evidence**:  
- **Click F (g3, value 1)**: Flips F to 0 (only self).  
- **Click A (g3, value 1)**: Flips A to 0 (only self).  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- **Uncertainty**: No observed data for g3 clicked on **0**.  

**Application**:  
- For any g3 cell, if it is **1**, flip it.  
- If clicked on **0**, the effect is **untested** and **unknown**.  

---

### Summary  
- **g1** has a clear rule for both 0 and 1.  
- **g2** and **g3** only have observed behavior for **1** (flip self). Their behavior for **0** remains **untested** and requires further data.  
- All changes occur **simultaneously** using the original board state.  
- **No chained clicks** or boundary clipping beyond the grid is triggered.  

**Trajectory H07** confirms the g1 rule and partial rules for g2/g3. Unresolved cases (g2/g3 on 0) are marked as untested.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P08

#### Glyph g1
- **Observations**: Clicking **E** (g1, value 0) in step 3 flipped only **E** from 0 to 1. No evidence for g1 clicked when value is 1.
- **Rule**: When a g1 cell is clicked and its value is **0**, it flips to **1**. No observed behavior when value is **1**.
- **Application**: If a g1 cell is clicked and is **0**, flip it to **1**. If it is **1**, the effect is **unknown** (no evidence provided).

#### Glyph g2
- **Observations**: Clicking **C** (g2, value 0) in step 1 and **G** (g2, value 0) in step 5 flipped only themselves to **1**. No evidence for g2 clicked when value is 1.
- **Rule**: When a g2 cell is clicked and its value is **0**, it flips to **1**. No observed behavior when value is **1**.
- **Application**: If a g2 cell is clicked and is **0**, flip it to **1**. If it is **1**, the effect is **unknown** (no evidence provided).

#### Glyph g3
- **Observations**:
  - Clicking **F** (g3, value 0) in step 2 flipped only **F** to **1**.
  - Clicking **H** (g3, value 1) in step 4 flipped **H** and **I** (right neighbor) to **0**.
  - Clicking **A** (g3, value 1) in step 6 flipped **A** and **B** (right neighbor) to **0**.
- **Rule**: When a g3 cell is clicked:
  - If its value is **0**, flip it to **1**.
  - If its value is **1**, flip it to **0** and also flip its **right neighbor** (if within bounds) to **1 - original value**.
- **Application**: Clicking a g3 cell toggles its value. If it was **1**, also toggle its **right neighbor** (e.g., **B** for **A**, **I** for **H**). If the right neighbor is out of bounds, only the cell itself is flipped.

---

### Notes
- The rules for **g1** and **g2** are **incomplete** due to lack of evidence for when the clicked cell is **1**.
- The rule for **g3** is **fully supported** by the observed transitions, including boundary handling (e.g., no right neighbor for **I**).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P08

#### Glyph g1  
**Rule**: When clicked **0**, flip the clicked cell and the **cell below** (if it exists).  
**Evidence**:  
- In trajectory H09, clicking **B** (g1, value 0) flipped **B** and **E** (cell below).  
- No evidence for when clicked **1** (no such step in the trajectory).  

**Application**:  
- Click a g1 cell. If its value is **0**, flip itself and the cell directly below. If the cell below is out of bounds, only flip the clicked cell.  

---

#### Glyph g2  
**Rule**: When clicked **0**, flip the clicked cell only.  
**Evidence**:  
- In trajectory H09, clicking **G** (g2, value 0) flipped **G** only.  
- Clicking **C** (g2, value 0) also flipped **C** only.  
- No evidence for when clicked **1** (no such step in the trajectory).  

**Application**:  
- Click a g2 cell. If its value is **0**, flip it. If the value is **1**, the effect is **unknown** (no observed data).  

---

#### Glyph g3  
**Rule**: When clicked **0**, flip the clicked cell and the **cell to the right** (if it exists). When clicked **1**, flip the clicked cell only.  
**Evidence**:  
- Clicking **A** (g3, 0) flipped **A** and **B** (right neighbor).  
- Clicking **H** (g3, 0) flipped **H** and **I** (right neighbor).  
- Clicking **H** (g3, 1) flipped **H** only.  

**Application**:  
- Click a g3 cell. If its value is **0**, flip itself and the cell to the right (if within bounds). If its value is **1**, flip only the clicked cell.  

---

### Unresolved Cases  
- **g1 and g2** when clicked **1**: No observed transitions in the provided trajectory.  
- **g3** when clicked **1** is confirmed, but **g1** and **g2** require further data for complete rules.  

This skill applies to all boards with the same glyph rules, assuming the environment behaves consistently.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance P08

#### **Glyph g1**
- **Observed Rule (clicked as 0):**  
  When a `g1` cell is clicked and its original value is **0**, it **flips itself** and **flips its right neighbor if that neighbor is 0**.  
  - **Evidence:**  
    - **Trajectory H10 Step 1:** Clicking `E` (g1, value 0) flipped `E` (0→1) and `F` (0→1).  
    - **Trajectory H10 Step 2:** Clicking `B` (g1, value 0) flipped `B` (0→1) but left `C` (1) unchanged.  
  - **Uncertainty:**  
    - No observations for `g1` when clicked as 1. The rule for `g1` when clicked as 1 remains **untested**.

#### **Glyph g3**
- **Observed Rule (clicked as 0):**  
  When a `g3` cell is clicked and its original value is **0**, it **flips itself** and **flips its down-left neighbor if that neighbor is 0**.  
  - **Evidence:**  
    - **Trajectory H10 Step 3:** Clicking `F` (g3, value 0) flipped `F` (0→1) and `H` (0→1).  
  - **Uncertainty:**  
    - No observations for `g3` when clicked as 1. The rule for `g3` when clicked as 1 remains **untested**.

#### **Glyph g2**
- **Observed Rule (clicked as 1):**  
  When a `g2` cell is clicked and its original value is **1**, it **flips itself** and **does not affect any neighbors**.  
  - **Evidence:**  
    - **Trajectory H10 Step 4:** Clicking `G` (g2, value 1) flipped `G` (1→0) with no changes to neighbors.  
  - **Uncertainty:**  
    - No observations for `g2` when clicked as 0. The rule for `g2` when clicked as 0 remains **untested**.

---

### **Application Procedure**
1. **For `g1` (when clicked as 0):**  
   - Flip the clicked cell.  
   - If the **right neighbor** exists and is 0, flip it.  
   - **Example:** Clicking `B` (g1, 0) flips `B` only. Clicking `E` (g1, 0) flips `E` and `F` (if `F` is 0).  

2. **For `g3` (when clicked as 0):**  
   - Flip the clicked cell.  
   - If the **down-left neighbor** exists and is 0, flip it.  
   - **Example:** Clicking `F` (g3, 0) flips `F` and `H` (if `H` is 0).  

3. **For `g2` (when clicked as 1):**  
   - Flip the clicked cell.  
   - No neighbor changes.  
   - **Example:** Clicking `G` (g2, 1) flips `G` only.  

---

### **Unresolved Cases**
- Rules for `g1` (clicked as 1), `g3` (clicked as 1), and `g2` (clicked as 0) are **not tested** in the provided trajectory.  
- The rules are **glyph-specific** and depend on the **original value of the clicked cell**.  
- **Boundary conditions** (e.g., edge cells without neighbors) are handled by clipping at board boundaries.  

This skill applies to any board configuration with the same glyphs and transition rules.
</trajectory_skill>

<trajectory_skill id="H11">


# State-Transition Rules for Glyphs g1, g2, g3 in Instance P08

## Glyph g1
**Observed behavior**:  
- When a **g1** cell is **0** (e.g., cell I in step 1 of trajectory H11), clicking it toggles the cell to **1**.  
- **No observations** for **g1** clicked on **1**.  

**Rule**:  
Clicking a **g1** cell toggles the cell itself **only** if it was **0** before the click. The effect on **1** is **untested** in this trajectory.

---

## Glyph g2
**Observed behavior**:  
- When a **g2** cell is **0** (e.g., cell D in step 4 of trajectory H11), clicking it toggles the cell to **1**.  
- **No observations** for **g2** clicked on **1**.  

**Rule**:  
Clicking a **g2** cell toggles the cell itself **only** if it was **0** before the click. The effect on **1** is **untested** in this trajectory.

---

## Glyph g3
**Observed behavior**:  
- When a **g3** cell is **0** (e.g., cells F and H in steps 3 and 5 of trajectory H11), clicking it toggles the cell to **1**.  
- When a **g3** cell is **1** (e.g., cell A in step 2 of trajectory H11), clicking it toggles the cell to **0**.  
- In all observed cases, **no neighbors** are affected.  

**Rule**:  
Clicking a **g3** cell toggles the cell itself **regardless of its original value** (0 or 1). **No neighbors** are affected.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph:  
   - **g1** and **g2**: Toggle the clicked cell **only if it was 0**.  
   - **g3**: Toggle the clicked cell **always**.  
4. **Ignore neighbors** for all glyphs in this instance (based on observed data).  

**Unresolved Cases**:  
- **g1** and **g2** rules for clicking on **1** are **untested** in this trajectory.  
- **No evidence** of neighbor effects for any glyph.  

**Supporting Evidence**:  
- Trajectory H11, steps 1–5.  
- Observed transitions for g1 (I), g2 (D), and g3 (A, F, H).
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Instance P08

## Glyph g1 Rules
**Evidence**:  
- **Step 2** (click B, g1=1): Clicked cell (B) flipped from 1→0, and down-left neighbor (D) flipped from 0→1.  
- **Step 6** (click E, g1=0): Clicked cell (E) flipped from 0→1, no neighbor changes.  

**Rule**:  
When clicking a **g1** cell:  
- If the cell is **1**, flip **self** and **down-left neighbor** (row+1, column-1).  
- If the cell is **0**, flip **self only**.  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. If value is 1: flip self and down-left neighbor (if within bounds).  
3. If value is 0: flip self only.  

---

## Glyph g2 Rules  
**Evidence**:  
- **Step 1** (click C, g2=0): Clicked cell (C) flipped from 0→1, no neighbor changes.  
- **Step 4** (click G, g2=1): Clicked cell (G) flipped from 1→0, no neighbor changes.  
- **Step 7** (click C, g2=1): Clicked cell (C) flipped from 1→0, no neighbor changes.  

**Rule**:  
When clicking a **g2** cell:  
- Always flip **self only**, regardless of its value.  

**Application**:  
1. Flip the clicked cell's value (0→1 or 1→0).  
2. No neighbor changes.  

---

## Glyph g3 Rules  
**Evidence**:  
- **Step 3** (click H, g3=1): Clicked cell (H) flipped from 1→0, and right neighbor (I) flipped from 1→0.  
- **Step 5** (click H, g3=0): Clicked cell (H) flipped from 0→1, no neighbor changes.  
- **Step 8** (click H, g3=0): Clicked cell (H) flipped from 0→1, no neighbor changes.  

**Rule**:  
When clicking a **g3** cell:  
- If the cell is **1**, flip **self** and **right neighbor** (row, column+1).  
- If the cell is **0**, flip **self only**.  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. If value is 1: flip self and right neighbor (if within bounds).  
3. If value is 0: flip self only.  

---

## Notes  
- **Boundary Clipping**: For edge cells, out-of-bounds neighbors (e.g., row 1, column 1's down-left neighbor) are ignored.  
- **Simultaneity**: All changes are applied based on the original board state before the click.  
- **Unresolved Cases**: No evidence of g1, g2, or g3 affecting other neighbors beyond the specified rules.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for Instance P08

## Glyph g1
**Evidence:**  
- Clicking **E** (g1, 0) → flipped to 1.  
- Clicking **I** (g1, 1) → flipped to 0.  
- Clicking **B** (g1, 0) → flipped to 1.  
- Clicking **E** (g1, 1) → flipped to 0.  

**Rule:**  
Clicking a **g1** cell **flips its own state** (0→1 or 1→0), **regardless of its original value**. No neighboring cells are affected.  

**Application:**  
When a **g1** cell is clicked, invert its value. No other cells change.

---

## Glyph g2
**Evidence:**  
- Clicking **C** (g2, 0) → flipped to 1.  
- Clicking **G** (g2, 1) → flipped to 0.  
- Clicking **G** (g2, 0) → flipped to 1.  
- Clicking **C** (g2, 1) → flipped to 0.  

**Rule:**  
Clicking a **g2** cell **flips its own state** (0→1 or 1→0), **regardless of its original value**. No neighboring cells are affected.  

**Application:**  
When a **g2** cell is clicked, invert its value. No other cells change.

---

## Glyph g3
**Evidence:**  
- No clicks on **g3** cells (**A, F, H**) in the trajectory.  

**Rule:**  
**Undetermined.** The trajectory contains no observations of **g3** being clicked. No conclusions can be drawn about its behavior.  

**Application:**  
Insufficient data to define a rule for **g3**. Further observations are required.  

---

### Summary
- **g1** and **g2** flip their own state on click.  
- **g3** rule is **unknown** due to lack of observed clicks.  
- All changes are applied **simultaneously** using the **original board state**.  
- **No neighbor effects** are observed in the provided data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P08

#### Glyph g1
**Evidence**: 
- Clicking E (g1, value 1) toggled it to 0 (H14, step 1).
- Clicking B (g1, value 0) toggled it to 1 (H14, step 6).
- Clicking I (g1, value 1) toggled it to 0 (H14, step 5).

**Rule**: 
When a cell with glyph **g1** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected in the observed steps. This applies regardless of the clicked cell’s original value.

---

#### Glyph g2
**Evidence**: 
- Clicking G (g2, value 1) toggled it to 0 (H14, step 2).
- Clicking C (g2, value 1) toggled it to 0 (H14, step 3).

**Rule**: 
When a cell with glyph **g2** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbor changes are observed in the trajectory. This applies regardless of the original value.

---

#### Glyph g3
**Evidence**: 
- Clicking F (g3, value 0) toggled it to 1 (H14, step 4).
- Clicking A (g3, value 0) toggled it to 1 (H14, step 7).

**Rule**: 
When a cell with glyph **g3** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbor changes are observed in the trajectory. This applies regardless of the original value.

---

### Application Procedure
To predict the board after a click:
1. Identify the glyph of the clicked cell.
2. Toggle the clicked cell’s value (0 → 1 or 1 → 0).
3. Leave all other cells unchanged, even if they are neighbors of the clicked cell.

**Unresolved Cases**: 
- The rules do not involve neighbor changes in the observed trajectory. The problem statement mentions that neighbor effects may depend on the clicked cell’s original value (0 or 1), but no such effects were observed in the provided data. Thus, the possibility of neighbor changes remains untested.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P08

## Glyph g1
**Evidence:**  
- Clicked on E (value 0) in trajectory H15. The clicked cell (E) flipped from 0 to 1. No other cells changed.  
- Clicked on I (value 0) in trajectory H15. The clicked cell (I) flipped from 0 to 1. No other cells changed.  

**Rule:**  
When a cell with glyph g1 is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Application:**  
If a g1 cell is clicked and its value is 0, flip it to 1. If its value is 1, the effect is **untested** (no evidence in this trajectory).  

---

## Glyph g2
**Evidence:**  
- Clicked on C (value 0) in trajectory H15. The clicked cell (C) flipped from 0 to 1. No other cells changed.  

**Rule:**  
When a cell with glyph g2 is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Application:**  
If a g2 cell is clicked and its value is 0, flip it to 1. If its value is 1, the effect is **untested** (no evidence in this trajectory).  

---

## Glyph g3
**Evidence:**  
- Clicked on F (value 0) in trajectory H15. The clicked cell (F) flipped from 0 to 1. No other cells changed.  

**Rule:**  
When a cell with glyph g3 is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Application:**  
If a g3 cell is clicked and its value is 0, flip it to 1. If its value is 1, the effect is **untested** (no evidence in this trajectory).  

---

## Notes on Uncertainty  
- All observed clicks in the trajectory involved cells with value **0**. The behavior when clicking a **1** (e.g., flipping to 0 and potentially affecting neighbors) is **not determined** by this data.  
- The rules for glyphs g1, g2, and g3 are identical in the observed cases: clicking a 0 flips the cell to 1 with no neighbor changes.  
- The rules apply **independently of the goal** and remaining clicks, as specified.  

**Trajectory ID:** H15  
**Observations:** All clicks on 0s resulted in flipping only the clicked cell. No neighbor changes observed.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P08

## Glyph g1 Rules
**Observations:**  
- Clicking **g1** when the cell is **0** flips only the clicked cell.  
  *Example:* Clicking **I** (g1, value 0) in state `001011100` → `001011101`.  
- Clicking **g1** when the cell is **1** flips the clicked cell and its **down neighbor**.  
  *Example:* Clicking **E** (g1, value 1) in state `001011101` → `001001111` (E and H flipped).  

**Application:**  
When clicking a **g1** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, flip it and the cell directly **below** (if within bounds).  

---

## Glyph g2 Rules  
**Observations:**  
- Clicking **g2** when the cell is **0** flips only the clicked cell.  
  *Example:* Clicking **C** (g2, value 0) in state `100011110` → `001011110` (later steps show only C changed).  

**Unresolved Cases:**  
- No observed clicks on **g2** with value **1**. The effect of clicking a **g1** or **g2** cell with value **1** is **not confirmed** by the trajectory.  

**Application:**  
When clicking a **g2** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, **unknown** effect (no evidence).  

---

## Glyph g3 Rules  
**Observations:**  
- Clicking **g3** when the cell is **1** flips only the clicked cell.  
  *Examples:*  
  - Clicking **H** (g3, value 1) in state `100011110` → `100011100`.  
  - Clicking **A** (g3, value 1) in state `100011100` → `000011100`.  

**Unresolved Cases:**  
- No observed clicks on **g3** with value **0**. The effect of clicking a **g3** cell with value **0** is **not confirmed** by the trajectory.  

**Application:**  
When clicking a **g3** cell:  
- If the cell is **1**, flip it.  
- If the cell is **0**, **unknown** effect (no evidence).  

---

## Summary  
- **g1** has **confirmed** rules for both 0 and 1.  
- **g2** and **g3** have **confirmed** rules only for value 0.  
- **g2** and **g3** rules for value 1 are **untested** in this trajectory.  
- Always apply rules **simultaneously** using the **original board state**.  
- **Clip at board boundaries** (e.g., no out-of-bounds neighbors).  

**Trajectory Evidence:** H16 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P08

## Glyph g1
**Evidence**:  
- **Trajectory H17, Step 4**: Clicking **B** (glyph g1) when its value was **0** caused **B**, **E**, and **H** to flip from **0→1**.  
- **Observation**: The clicked cell (B) and all cells directly below it in the same column (E, H) changed.  

**Rule**:  
When **g1** is clicked on a **0**, the **clicked cell** and **all cells below it in the same column** flip (0→1 or 1→0).  

**Application**:  
- Identify the clicked cell's column.  
- Flip the clicked cell and every cell below it in the column.  
- **Uncertainty**: No evidence for when **g1** is clicked on **1**.  

---

## Glyph g2
**Evidence**:  
- **Trajectory H17, Steps 1 and 3**: Clicking **D** (glyph g2) toggled its value from **1→0** (Step 1) and **0→1** (Step 3).  
- **Observation**: Only the clicked cell changed; no neighbors were affected.  

**Rule**:  
When **g2** is clicked, the **clicked cell** flips (0→1 or 1→0). Neighbors are unaffected.  

**Application**:  
- Flip the clicked cell alone.  
- **Uncertainty**: No evidence for interactions with other glyphs or edge cases.  

---

## Glyph g3
**Evidence**:  
- **Trajectory H17, Step 2**: Clicking **A** (glyph g3) when its value was **0** caused **A** to flip from **0→1**.  
- **Observation**: Only the clicked cell changed; no neighbors were affected.  

**Rule**:  
When **g3** is clicked on a **0**, the **clicked cell** flips (0→1).  

**Application**:  
- Flip the clicked cell only.  
- **Uncertainty**: No evidence for when **g3** is clicked on **1**.  

---

### Notes on Unresolved Cases
- **g1** and **g3** rules are only confirmed for **0**-valued clicks. Their behavior on **1**-valued clicks is untested in this trajectory.  
- **g2** has consistent behavior across all observed clicks.  
- All changes are applied simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H18">


# Transition Rules for Glyphs in Instance P08

## Glyph g1
**Evidence**:  
- Clicking **E** (g1, value 0) flipped E (self) and **H** (down neighbor).  
- Clicking **I** (g1, value 0) flipped only I (no down neighbor exists).  
- Clicking **B** (g1, value 1) flipped only B.  

**Rule**:  
When a **g1** cell is clicked:  
- If the cell is **0**, flip **itself** and its **down neighbor** (if within bounds).  
- If the cell is **1**, flip **only itself**.  

**Application**:  
Identify the clicked cell's value. If 0, flip the cell and its down neighbor (if valid). If 1, flip only the cell.  

---

## Glyph g2
**Evidence**:  
- Clicking **D** (g2, value 1) flipped only D.  
- Clicking **A** (g2, value 0) flipped only A.  

**Rule**:  
When a **g2** cell is clicked, **always flip only itself**, regardless of its original value.  

**Application**:  
Clicking any **g2** cell toggles its value (0→1 or 1→0) without affecting neighbors.  

---

## Glyph g3
**Evidence**:  
- Clicking **F** (g3, value 1) flipped only F (right neighbor out of bounds).  
- Clicking **H** (g3, value 1) flipped H (self) and **I** (right neighbor).  

**Rule**:  
When a **g3** cell is clicked and its value is **1**, flip **itself** and its **right neighbor** (if within bounds).  

**Unresolved Case**:  
No observations exist for **g3** clicked on **0**. The rule for this scenario remains undetermined.  

**Application**:  
If a **g3** cell is **1**, flip itself and its right neighbor (if valid). If the cell is **0**, the effect is unknown based on this trajectory.  

---

**Summary**:  
- **g1** and **g3** rules depend on the clicked cell's value.  
- **g2** toggles only itself.  
- **g3**'s behavior for **0** requires further data.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: State-Transition Rules for Glyphs in Instance P08

#### **Glyph g1**  
**Evidence**: No clicks on g1 (buttons B, E, I) were recorded in the trajectory.  
**Supported Rule**: No observations are available to determine the transition rule for g1.  
**Unresolved Cases**: The rule for g1 remains unknown based on this trajectory. Further data is required to infer its behavior.

---

#### **Glyph g2**  
**Evidence**: One observed click on **C** (g2, original value 1) flipped it to 0. No other clicks on g2 were recorded.  
**Supported Rule**: When a g2 cell is clicked and its original value is 1, it flips to 0.  
**Unresolved Cases**: The effect of clicking a g2 cell with original value 0 is unknown. No data exists for this scenario in the provided trajectory.

---

#### **Glyph g3**  
**Evidence**: Four observed clicks on g3 (buttons A, F, A again):  
- Clicking **F** (original value 1) flipped it to 0.  
- Clicking **A** (original value 0) flipped it to 1.  
- Clicking **A** again (original value 1) flipped it to 0.  
**Supported Rule**: When a g3 cell is clicked, it flips its value (0 ↔ 1). No neighboring cells are affected.  
**Unresolved Cases**: None. The rule is fully supported by the observed transitions.

---

### **Application Procedure**  
- **For g3**: Flip the clicked cell’s value (0 ↔ 1). Apply this change simultaneously using the original board state.  
- **For g2**: If the clicked g2 cell is 1, flip it to 0. If it is 0, the effect is unknown.  
- **For g1**: No rule is defined. Avoid making assumptions about g1 transitions without additional data.  

**Trajectory Cited**: H19 (steps 1–4).  
**Uncertainty**: Rules for g1 and g2 (when clicked on 0) are unresolved.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for Instance P08

## Glyph g1
**Evidence:**  
- Clicking **I** (g1) in state `001101001` (value 1) flipped it to 0.  
- Clicking **I** again (g1) in state `001101010` (value 0) flipped it to 1.  
- Clicking **E** (g1) in state `101101111` (value 0) flipped it to 1.  
- Clicking **E** again (g1) in state `101111111` (value 1) flipped it to 0.  

**Rule:**  
Clicking a **g1** button flips its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g1** button is clicked, toggle its value.  

---

## Glyph g2
**Evidence:**  
- Clicking **G** (g2) in state `001101011` (value 0) flipped it to 1.  
- Clicking **C** (g2) in state `101111111` (value 1) flipped it to 0.  

**Rule:**  
Clicking a **g2** button flips its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g2** button is clicked, toggle its value.  

---

## Glyph g3
**Evidence:**  
- Clicking **H** (g3) in state `001101000` (value 0) flipped it to 1.  
- Clicking **A** (g3) in state `001101111` (value 0) flipped it to 1.  

**Rule:**  
Clicking a **g3** button flips its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g3** button is clicked, toggle its value.  

---

## Summary  
All three glyphs (**g1**, **g2**, **g3**) follow the same rule: clicking a button toggles its value. No neighbor interactions were observed in the provided trajectory. This skill applies universally to all glyphs in this instance.  

**Unresolved Cases:**  
- The problem statement mentions that neighbor interactions may depend on the clicked cell's value (0 vs. 1), but no such cases were observed in this trajectory. Further data would be needed to confirm or refute this possibility.
</trajectory_skill>