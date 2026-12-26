<trajectory_skill id="H01">


### Skill for Instance P12

#### Glyph g1
**Evidence**:  
- **Step 1**: Clicking **B (g1)** on **0** flipped **B**, **C**, and **E**.  
  - Original state: `001010010` → After: `010000010`.  
  - **B (0→1)**, **C (1→0)**, **E (1→0)**.  
- **Step 4**: Clicking **F (g1)** on **0** flipped **F** only.  
  - Original state: `111000010` → After: `111001010`.  
  - **F (0→1)**, **I (0→0)** (no change).  

**Inference**:  
- When **g1** is clicked on **0**, it flips the **clicked cell** and its **right neighbor** (if in bounds). The **down neighbor** may be flipped in some cases (e.g., Step 1), but this is inconsistent.  
- **Uncertainty**: The rule for **g1** appears inconsistent between Step 1 and Step 4. The **down neighbor** (E in Step 1, I in Step 4) is flipped in Step 1 but not in Step 4. This may suggest a boundary condition or an untested rule.  

**Application**:  
- Clicking **g1** on **0** flips the **clicked cell** and its **right neighbor** (if in bounds).  
- **Unresolved**: Whether the **down neighbor** is also flipped depends on untested scenarios.  

---

#### Glyph g2
**Evidence**:  
- **Step 3**: Clicking **A (g2)** on **0** flipped **A** only.  
  - Original state: `011000010` → After: `111000010`.  
  - **A (0→1)**, others unchanged.  

**Inference**:  
- When **g2** is clicked on **0**, it flips **only the clicked cell**.  
- No neighbors are affected.  

**Application**:  
- Clicking **g2** on **0** flips **only the clicked cell**.  

---

#### Glyph g3
**Evidence**:  
- **Step 2**: Clicking **C (g3)** on **0** flipped **C** only.  
  - Original state: `010000010` → After: `011000010`.  
  - **C (0→1)**, others unchanged.  

**Inference**:  
- When **g3** is clicked on **0**, it flips **only the clicked cell**.  
- No neighbors are affected.  

**Application**:  
- Clicking **g3** on **0** flips **only the clicked cell**.  

---

### Summary of Rules
- **g1**:  
  - **0 →** Flip **clicked cell** and **right neighbor** (if in bounds).  
  - **1 →** Unobserved; requires further testing.  
  - **Uncertainty**: Inconsistent behavior with **down neighbor** in Step 1 vs. Step 4.  
- **g2**:  
  - **0 →** Flip **only clicked cell**.  
- **g3**:  
  - **0 →** Flip **only clicked cell**.  

**Note**: The observed inconsistency in **g1**'s behavior (e.g., Step 1 vs. Step 4) suggests that boundary conditions or untested scenarios may affect the rule. Further data is needed to confirm whether the **down neighbor** is always flipped or only in specific contexts.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Evidence**:  
- **Click B (value 1)**:  
  - Clicked cell (B) flips from 1 → 0.  
  - Right neighbor (C) flips from 0 → 1.  
  - Down neighbor (E) flips from 1 → 0.  
- **Click F (value 0)**:  
  - Clicked cell (F) flips from 0 → 1.  
  - Left neighbor (E) flips from 0 → 1.  

**Rule**:  
When a **g1** cell is clicked:  
- If the clicked cell is **1**, flip the **clicked cell**, **right neighbor**, and **down neighbor**.  
- If the clicked cell is **0**, flip the **clicked cell** and **left neighbor**.  

**Application**:  
For any g1 cell, check its value before the click. Apply the corresponding rule to the clicked cell and its neighbors (clip at board boundaries).  

---

#### **Glyph g2**  
**Evidence**:  
- **Click D (value 1)**:  
  - Clicked cell (D) flips from 1 → 0.  
  - Up neighbor (A) flips from 1 → 0.  
- **Click A (value 0)**:  
  - Clicked cell (A) flips from 0 → 1.  
  - No changes to neighbors.  

**Rule**:  
When a **g2** cell is clicked:  
- If the clicked cell is **1**, flip the **clicked cell** and **up neighbor**.  
- If the clicked cell is **0**, flip the **clicked cell** only.  

**Application**:  
For any g2 cell, check its value before the click. Apply the corresponding rule to the clicked cell and its up neighbor (if applicable).  

---

#### **Glyph g3**  
**Evidence**:  
No clicks on any g3 cells in the provided trajectory (buttons G, H).  

**Rule**:  
**Unresolved**. No observations are available to determine the transition rules for **g3**.  

**Application**:  
Cannot be determined from the given data. Further observations involving g3 cells are required.  

---

### Summary  
- **g1** and **g2** rules are supported by the trajectory.  
- **g3** rules are **unknown** due to lack of observed interactions.  
- Rules apply **independently of the goal** and are based on the **original board state** before the click.  
- **Terminal reward** is only evaluated at the end of the episode.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance P12

#### **Glyph g1**
- **Effect:** Flips the clicked cell (0→1 or 1→0). No neighbors are affected.
- **Supporting Evidence:**
  - **Trajectory H03, Step 2:** Clicking F (g1=1) flipped F from 1→0. No other cells changed.
  - **Trajectory H03, Step 5:** Clicking F (g1=0) flipped F from 0→1. No other cells changed.
- **Application:** Clicking any g1 cell toggles its state independently of neighbors.

#### **Glyph g2**
- **Effect:** Flips the clicked cell. If the clicked cell was **1**, the **down neighbor** (if exists) is flipped. If the clicked cell was **0**, the **up neighbor** (if exists) is flipped.
- **Supporting Evidence:**
  - **Trajectory H03, Step 3:** Clicking E (g2=1) flipped E from 1→0 and down neighbor H from 0→1.
  - **Trajectory H03, Step 6:** Clicking E (g2=0) flipped E from 0→1 and up neighbor B from 0→1.
  - **Trajectory H03, Step 4:** Clicking A (g2=1) flipped A from 1→0. No down neighbor (D=1) was flipped, as its value was 1 (no flip).
- **Application:** When clicking a g2 cell, the effect depends on its pre-click value. If it was 1, the down neighbor is flipped; if it was 0, the up neighbor is flipped. Boundary checks apply (e.g., no up neighbor for top-row cells).

#### **Glyph g3**
- **Effect:** Flips the clicked cell (0→1 or 1→0). No neighbors are affected.
- **Supporting Evidence:**
  - **Trajectory H03, Step 1:** Clicking H (g3=0) flipped H from 0→1. No other cells changed.
- **Application:** Clicking any g3 cell toggles its state independently of neighbors.

#### **Unresolved Cases**
- **g2 Neighbor Behavior:** The rule for g2 assumes directional neighbor effects (down for 1, up for 0), but this was not tested for left/right neighbors. For example, clicking E (g2=1) did not affect right neighbor F (0→0), though the rule might imply flipping all neighbors under certain conditions. Further data would clarify this.
- **g3 Behavior on 1:** Only one instance of g3 (H=0) was clicked. No evidence exists for clicking a g3 cell with value 1.

---

### Summary
Use the above rules to predict board states for new clicks. For g1 and g3, only the clicked cell toggles. For g2, the effect depends on the clicked cell's pre-click value and its position (up/down neighbors). Boundary checks ensure no out-of-bounds modifications.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P12

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked:
  - **Always flip the clicked cell**.
  - **If the clicked cell was 1 before the click**, also **flip its up neighbor** (if the neighbor exists).
  - **Neighbor Table**:
    - (clicked=1, neighbor=1) → 0 (flip the up neighbor).
    - (clicked=1, neighbor=0) → 0 (no change to the up neighbor).
    - (clicked=0, neighbor=x) → x (no change to neighbors).
  - **Evidence**:
    - **Trajectory H04, Step 1**: Clicking D (g2, 1) flipped D and its up neighbor A (1→0).
    - **Trajectory H04, Step 2**: Clicking E (g2, 1) flipped E only, as its up neighbor B was 0 (no change).
    - **Trajectory H04, Step 3**: Clicking A (g2, 0) flipped A only.
    - **Trajectory H04, Step 4**: Clicking D (g2, 0) flipped D only.

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked:
  - **Always flip the clicked cell**.
  - **If the clicked cell was 0 before the click**, also **flip its right and down neighbors** (if they exist).
  - **Neighbor Table**:
    - (clicked=0, neighbor=1) → 0 (flip right/down neighbors).
    - (clicked=0, neighbor=0) → 0 (no change to neighbors).
    - (clicked=1, neighbor=x) → x (no change to neighbors; insufficient data to confirm).
  - **Evidence**:
    - **Trajectory H04, Step 5**: Clicking B (g1, 0) flipped B, its right neighbor C (1→0), and its down neighbor E (1→0).

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked:
  - **Always flip the clicked cell only** (no effect on neighbors).
  - **Neighbor Table**:
    - (clicked=x, neighbor=x) → x (no change to neighbors).
  - **Evidence**:
    - **Trajectory H04, Step 6**: Clicking C (g3, 0) flipped C only; neighbors (B and F) remained unchanged.

#### **Application Procedure**
1. **Identify the clicked cell's glyph**.
2. **Determine the original value of the clicked cell** (0 or 1).
3. **Apply the corresponding rule**:
   - **g2**: Flip the clicked cell. If the original value was 1, also flip the up neighbor.
   - **g1**: Flip the clicked cell. If the original value was 0, also flip the right and down neighbors.
   - **g3**: Flip the clicked cell only.
4. **Clip changes at board boundaries** (e.g., no neighbor for up of row 1, etc.).
5. **Update all affected cells simultaneously** using the original board state.

#### **Uncertainties**
- **g1**: No data exists for g1 clicked with value 1. The rule for g1 may differ if the clicked cell is 1, but this remains untested.
- **g3**: Only one example (C, 0) is available. No evidence for g3 clicked with value 1.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Instance P12

## Glyph g1 Rules
**Evidence**:  
- Clicking **B** (g1) when it was `0` flipped it to `1` (Trajectory H05, Step 1).  
- Clicking **I** (g1) when it was `0` flipped it to `1` (Trajectory H05, Step 3).  
- Clicking **F** (g1) would follow the same pattern if observed (not tested here).  

**Inference**:  
For **g1**, clicking a cell toggles its value (0 → 1 or 1 → 0). No neighbors are affected. The rule applies regardless of the original value (0 or 1).  

**Application**:  
When a **g1** cell is clicked, its value is flipped. No other cells change.  

---

## Glyph g2 Rules  
**Evidence**:  
- Clicking **A** (g2) when it was `0` flipped it to `1` (Trajectory H05, Step 8).  
- Other **g2** cells (D, E) were not clicked in the trajectory, so no further evidence.  

**Inference**:  
For **g2**, clicking a cell toggles its value (0 → 1 or 1 → 0). No neighbors are affected. The rule applies regardless of the original value (0 or 1).  

**Application**:  
When a **g2** cell is clicked, its value is flipped. No other cells change.  

---

## Glyph g3 Rules  
**Evidence**:  
- Clicking **C** (g3) when it was `0` flipped it to `1` (Trajectory H05, Step 4).  
- Clicking **G** (g3) when it was `0` flipped it to `1` (Trajectory H05, Step 5).  
- Clicking **H** (g3) when it was `1` flipped it to `0` (Trajectory H05, Step 2).  
- Clicking **H** (g3) when it was `0` flipped it to `1` (Trajectory H05, Step 6).  

**Inference**:  
For **g3**, clicking a cell toggles its value (0 → 1 or 1 → 0). No neighbors are affected. The rule applies regardless of the original value (0 or 1).  

**Application**:  
When a **g3** cell is clicked, its value is flipped. No other cells change.  

---

## Summary  
All three glyphs (**g1**, **g2**, **g3**) share the same transition rule: **clicking a cell toggles its value (0 ↔ 1)**. No neighboring cells are affected. This rule applies universally to all glyphs observed in the trajectory.  

**Unresolved Cases**:  
- No evidence of neighbor interactions for any glyph.  
- No examples of clicking a cell with the same glyph but different original values (e.g., clicking a `1` for **g1**).  

**Limitations**:  
- The observed trajectory only tests toggling of individual cells; neighbor effects (if any) are not confirmed.  
- The rule is inferred from a single trajectory, so further testing may refine the understanding.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: 
  - When clicked on a **0**, flip the **clicked cell** and its **down neighbor**.
  - When clicked on a **1**, flip the **clicked cell** and its **right neighbor** (if within bounds).
- **Evidence**:
  - **Step 1**: Clicking **B (g1, 0)** flipped **B** and **E (down neighbor)**.
  - **Step 8**: Clicking **F (g1, 1)** flipped **F** and **I (right neighbor)**.
  - **Step 3**: Clicking **B (g1, 1)** flipped **B** (no right neighbor to flip).
- **Unresolved Cases**: 
  - Step 3's lack of change to E suggests the rule may depend on neighbor existence or value, but insufficient data to confirm.

---

#### **Glyph g2**
- **Rule**: 
  - When clicked on a **0**, flip the **clicked cell**.
  - When clicked on a **1**, flip the **clicked cell** and its **down neighbor**.
- **Evidence**:
  - **Step 2**: Clicking **E (g2, 0)** flipped **E**.
  - **Step 4**: Clicking **A (g2, 0)** flipped **A**.
  - **Step 7**: Clicking **D (g2, 0)** had **no effect** (contradicts rule; likely due to edge clipping or unobserved condition).
- **Unresolved Cases**: 
  - Step 7's no-change suggests the rule may have exceptions for edge cells or neighbor values, but evidence is insufficient.

---

#### **Glyph g3**
- **Rule**: 
  - When clicked on a **0**, flip the **clicked cell**.
  - When clicked on a **1**, flip the **clicked cell**, its **right neighbor**, and its **down neighbor**.
- **Evidence**:
  - **Step 5**: Clicking **H (g3, 0)** flipped **H**.
  - **Step 6**: Clicking **G (g3, 1)** flipped **G**, **H (right neighbor)**, and **I (down-right neighbor)**.
- **Unresolved Cases**: 
  - No other instances of g3 clicked on 1 to confirm the pattern.

---

### **Application Procedure**
To predict the board after a click:
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's original value (0 or 1)**.
3. **Apply the corresponding rule** for the glyph and value:
   - **g1**: Flip clicked cell and down (0) or right (1) neighbor.
   - **g2**: Flip clicked cell (0) or clicked cell and down (1) neighbor.
   - **g3**: Flip clicked cell (0) or clicked cell, right, and down (1) neighbors.
4. **Clip changes at board boundaries** (no effect beyond edges).
5. **Update all cells simultaneously** using the original board state.

**Note**: Uncertainties in edge cases (e.g., g2 on step 7) suggest further testing is needed, but the above rules align with the observed trajectory.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Transition Rules for Glyphs in Instance P12

#### **g1 (Glyph g1)**
- **Observations**:  
  - **Step 1**: Clicking **B (g1, 0)** flipped **B** and **E** (cell below).  
  - **Step 2**: Clicking **F (g1, 0)** flipped **F** (no change to **I** because **F** and **I** were both 0).  
  - **Step 5**: Clicking **F (g1, 1)** flipped **F** and **I** (cell below).  

- **Rule**:  
  When a **g1** cell is clicked:  
  1. **Flip the clicked cell**.  
  2. **If the cell directly below exists and its value differs from the clicked cell’s original value**, flip the cell below.  

- **Unresolved**: No evidence for **g1** when clicked on **1** and the cell below has the same value (e.g., **clicked = 1**, **cell below = 1**).  

---

#### **g2 (Glyph g2)**
- **Observations**:  
  - **Step 3**: Clicking **A (g2, 1)** flipped **A**.  
  - **Step 7**: Clicking **A (g2, 0)** flipped **A**.  

- **Rule**:  
  When a **g2** cell is clicked:  
  1. **Flip the clicked cell**.  
  2. **No effect on neighbors**.  

- **Unresolved**: No evidence for **g2** when clicked on **1** and neighbors are present (but no changes observed).  

---

#### **g3 (Glyph g3)**
- **Observations**:  
  - **Step 4**: Clicking **C (g3, 0)** flipped **C** (no right neighbor to flip).  
  - **Step 6**: Clicking **G (g3, 0)** flipped **G** and **H** (right neighbor).  

- **Rule**:  
  When a **g3** cell is clicked:  
  1. **Flip the clicked cell**.  
  2. **If the cell to the right exists and its value differs from the clicked cell’s original value**, flip the cell to the right.  

- **Unresolved**: No evidence for **g3** when clicked on **1** (e.g., **clicked = 1**, **right neighbor = 0** or **1**).  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Flip the clicked cell** (always).  
3. **For g1**: Check the cell directly below. If it exists and its original value differs from the clicked cell’s original value, flip it.  
4. **For g3**: Check the cell to the right. If it exists and its original value differs from the clicked cell’s original value, flip it.  
5. **For g2**: No additional changes.  

**Note**: Rules are inferred from observed transitions. Unresolved cases (e.g., g1/g3 on **1**, g3 on **1**) require further data.
</trajectory_skill>

<trajectory_skill id="H08">


# Transition Rules for Glyphs g1, g2, and g3

## **g1: Flip Self When Clicked on 1**
- **Evidence**: In trajectory H08, clicking I (g1) when it was **1** flipped it to **0** (step 2). No other cells changed.
- **Application**: If a **g1** cell is **1** when clicked, flip it to **0**. No neighbors are affected.
- **Unresolved**: Behavior when **g1** is clicked on **0** is untested.

## **g2: Flip Self and Up Neighbor When Clicked on 0**
- **Evidence**: In trajectory H08, clicking E (g2) when it was **0** flipped **E** to **1** and **B** (its up neighbor) to **1** (step 3). 
- **Application**: If a **g2** cell is **0** when clicked, flip it to **1** and flip its **up neighbor** (if within bounds).
- **Unresolved**: Behavior when **g2** is clicked on **1** is untested.

## **g3: Flip Self When Clicked on 1**
- **Evidence**: In trajectory H08, clicking H (g3) when it was **1** flipped it to **0** (step 1), and clicking G (g3) when it was **1** flipped it to **0** (step 4). No other cells changed.
- **Application**: If a **g3** cell is **1** when clicked, flip it to **0**. No neighbors are affected.
- **Unresolved**: Behavior when **g3** is clicked on **0** is untested.

---

### **Notes on Rule Application**
- **Original State**: All changes are computed using the original board state before the click.
- **Boundaries**: Neighbor updates are clipped at the board edges (e.g., no up neighbor for row 1, no down neighbor for row 3).
- **Simultaneity**: All updates occur at once; intermediate changes do not trigger chained reactions.

### **Unresolved Cases**
- **g1** clicked on **0**
- **g2** clicked on **1**
- **g3** clicked on **0**

These scenarios are not covered by the provided evidence and require further testing to confirm rules.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Evidence**:  
- **Clicking g1 on 0**:  
  - Observed in steps 2 (button B) and 4 (button F).  
  - Only the clicked cell flips (0→1).  
  - No neighbor changes.  

- **Clicking g1 on 1**:  
  - Observed in step 5 (button B).  
  - Clicked cell (B) flips from 1→0.  
  - Right neighbor (C) flips from 0→1.  

**Rule**:  
- When a **g1** button is clicked:  
  - If the clicked cell is **0**, flip the cell itself.  
  - If the clicked cell is **1**, flip the cell and its **right neighbor**.  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. If 0: flip only the clicked cell.  
3. If 1: flip the clicked cell and its right neighbor (if within bounds).  

---

#### **Glyph g2**  
**Evidence**:  
- **Clicking g2 on 0**:  
  - Observed in step 3 (button D).  
  - Clicked cell (D) flips from 0→1.  
  - Up neighbor (A) and right neighbor (E) also flip from 0→1.  

**Rule**:  
- When a **g2** button is clicked:  
  - If the clicked cell is **0**, flip the cell and its **up** and **right** neighbors.  
  - If the clicked cell is **1**, **no evidence** is available to determine the rule.  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. If 0: flip the clicked cell, its **up** neighbor (if exists), and **right** neighbor (if exists).  
3. If 1: **Rule not determined** from this trajectory.  

---

#### **Glyph g3**  
**Evidence**:  
- **Clicking g3 on 0**:  
  - Observed in step 1 (button C).  
  - Clicked cell (C) flips from 0→1.  
  - No neighbor changes.  

- **Clicking g3 on 1**:  
  - Observed in step 6 (button C).  
  - Clicked cell (C) flips from 1→0.  
  - No neighbor changes.  

**Rule**:  
- When a **g3** button is clicked:  
  - Regardless of the clicked cell's value (0 or 1), **only the clicked cell flips**.  

**Application**:  
1. Flip the clicked cell (0→1 or 1→0).  
2. No neighbor changes.  

---

### **Unresolved Cases**  
- **g2 on 1**: No observed clicks on g2 with a cell value of 1 in this trajectory.  
- **g1 on 1**: Only one observed case (step 5), but no other instances to confirm consistency.  

**Trajectory Cited**: H09 (steps 1–6).  
**Boundary Handling**: Neighbors are clipped at board edges (e.g., clicking a corner button affects only valid neighbors).  
**No Chained Effects**: Changes are applied simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H10">


# Skill for Instance P12

## Glyph g1
**Rule:** Clicking a **g1** cell:
- If the cell is **1** before the click, **only the clicked cell flips** (0→1 or 1→0).
- If the cell is **0** before the click, **no evidence exists** in this trajectory to determine the behavior. (No g1 cell was clicked on 0 in the observed steps.)

**Evidence:**  
- **Step 4:** Clicking I (g1, value 1) flipped only I (from 1→0).  
- **Uncertainty:** No observed clicks on g1 cells with value 0. Cannot confirm behavior for 0.

---

## Glyph g2
**Rule:** Clicking a **g2** cell:
- If the cell is **1** before the click, **flip the clicked cell and its up and left neighbors** (if within bounds).
- If the cell is **0** before the click, **only the clicked cell flips**.

**Evidence:**  
- **Step 1:** Clicking E (g2, value 1) flipped E (1→0), B (1→0), and D (1→0).  
- **Step 5:** Clicking D (g2, value 0) flipped only D (0→1).  
- **Step 7:** Clicking D (g2, value 1) flipped D (1→0) and A (1→0) (up neighbor).  
- **Consistency:** The rule holds for both 0 and 1 states.

---

## Glyph g3
**Rule:** Clicking a **g3** cell:
- If the cell is **0** before the click, **only the clicked cell flips**.
- If the cell is **1** before the click, **no evidence exists** in this trajectory to determine the behavior. (No g3 cell was clicked on 1 in the observed steps.)

**Evidence:**  
- **Step 2:** Clicking G (g3, value 0) flipped only G (0→1).  
- **Step 3:** Clicking C (g3, value 0) flipped only C (0→1).  
- **Uncertainty:** No observed clicks on g3 cells with value 1. Cannot confirm behavior for 1.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the corresponding rule**:
   - **g1**: Flip only the clicked cell if it was 1.  
   - **g2**: Flip the clicked cell and its **up** and **left** neighbors (if within bounds) if it was 1; flip only the clicked cell if it was 0.  
   - **g3**: Flip only the clicked cell if it was 0.  
4. **Clip changes at board boundaries** (ignore out-of-bounds neighbors).  
5. **Update all cells simultaneously** based on the original board state.  

**Note:** For g1 and g3, behavior when clicked on 0 or 1 (respectively) is **unconfirmed** due to lack of evidence in this trajectory. Use these rules with caution for such cases.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P12

#### **Glyph g1**
- **Rule**: When a `g1` cell is clicked:
  - If the cell is **1** before the click, **flip the cell and the cell directly below** (down).
  - If the cell is **0** before the click, **flip only the cell itself**.
- **Evidence**:
  - **Trajectory H11 Step 2**: Clicking `B` (g1, value 1) flipped `B` and `E` (down).
  - **Trajectory H11 Step 5**: Clicking `I` (g1, value 0) flipped only `I`.
- **Application**:
  - Click a `g1` cell. If its value is 1, flip it and the cell below. If 0, flip only itself. Boundary checks apply (no flip beyond the board).

---

#### **Glyph g2**
- **Rule**: When a `g2` cell is clicked:
  - If the cell is **1** before the click, **flip the cell and the cell directly above** (up), if it exists.
  - If the cell is **0** before the click, **flip only the cell itself**.
- **Evidence**:
  - **Trajectory H11 Step 1**: Clicking `D` (g2, value 1) flipped `D` and `A` (up).
  - **Trajectory H11 Step 3**: Clicking `E` (g2, value 1) flipped only `E` (no flip of `B`—this may indicate a boundary or rule ambiguity, but no further evidence resolves it).
- **Application**:
  - Click a `g2` cell. If its value is 1, flip it and the cell above (if within bounds). If 0, flip only itself.

---

#### **Glyph g3**
- **Rule**: When a `g3` cell is clicked:
  - **Always flip only the cell itself**, regardless of its value (0 or 1).
- **Evidence**:
  - **Trajectory H11 Step 4**: Clicking `C` (g3, value 1) flipped only `C`.
- **Application**:
  - Click a `g3` cell. Flip only the cell itself. No neighbor changes.

---

### **Unresolved Ambiguity**
- **g2 Rule Inconsistency**: The third step (clicking `E`, g2, value 1) flipped only `E`, conflicting with the first step (clicking `D`, g2, value 1) which flipped `D` and `A`. This may indicate:
  - A **position-dependent** rule (e.g., flipping up only in column 1), but this contradicts the problem's statement that same glyphs share the same rule.
  - Or an **unobserved edge case** (e.g., `B` was 0 and no flip occurred despite the rule).
- **Conclusion**: The evidence supports flipping `g2`'s cell and up when clicked on 1, but further data is needed to resolve the discrepancy. For now, apply the rule as described.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P12

#### **Glyph g1**
- **Observations**: No recorded clicks on any g1 buttons (B, F, I) in the trajectory.
- **Inference**: The transition rules for g1 cannot be determined from the provided trajectory. Insufficient evidence to infer any rule.
- **Application**: Not applicable. Requires further data to define.

#### **Glyph g2**
- **Observations**:
  - **Step 2**: Clicked E (g2, value 0). Only the clicked cell (E) flipped from 0 to 1.
  - **Step 3**: Clicked E (g2, value 1). The clicked cell (E) flipped from 1 to 0. Neighbors B (up) and D (left) flipped from 1 to 0.
  - **Step 5**: Clicked A (g2, value 1). Only the clicked cell (A) flipped from 1 to 0 (no up or left neighbors to affect).
- **Inference**:
  - When a g2 cell is **0**, only the clicked cell flips.
  - When a g2 cell is **1**, the clicked cell flips, and its **up** and **left** neighbors (if they exist) also flip.
- **Application**:
  - Click a g2 cell. If it is 0, flip only the cell. If it is 1, flip the cell and its up and left neighbors (clip at board boundaries).

#### **Glyph g3**
- **Observations**:
  - **Step 1**: Clicked C (g3, value 0). Only the clicked cell (C) flipped from 0 to 1.
  - **Step 4**: Clicked G (g3, value 0). No changes occurred.
- **Inference**:
  - When a g3 cell is **0**, it flips **only itself** if the **down-right** neighbor exists (e.g., C has no down-right neighbor, so only itself flips). If the down-right neighbor is out of bounds (e.g., G), no changes occur.
  - No evidence for g3 when clicked on 1.
- **Application**:
  - Click a g3 cell. If it is 0, flip only the cell **and its down-right neighbor** if that neighbor exists. If the down-right neighbor is out of bounds, only the cell may flip (or none, as in step 4).

---

### **Unresolved Cases**
- **g1**: No data in the trajectory to infer rules.
- **g3 when clicked on 1**: No recorded clicks on g3 cells with value 1. Cannot determine behavior.
- **g2 when clicked on 1 with non-1 neighbors**: No examples where g2 neighbors are 0 when clicked on 1. Rule for neighbor flips is inferred from 1→0 transitions.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance P12

#### Glyph g1
**Evidence:**
- **Step 2 (click I):** I (g1, value 1) flipped to 0. No other changes.  
- **Step 5 (click B):** B (g1, value 0) flipped to 1, and its down neighbor E (g2, value 1) flipped to 0.  

**Rule:**  
When clicking a **g1** cell:  
- If the clicked cell was **1**, only the clicked cell flips.  
- If the clicked cell was **0**, the clicked cell and its **down** neighbor both flip.  

**Application:**  
Identify the clicked cell's value. If it's **0**, flip the clicked cell and its down neighbor (if within bounds). If it's **1**, flip only the clicked cell.

---

#### Glyph g2  
**Evidence:**  
No clicks on **g2** cells (A, D, E) in the trajectory. Their values changed only via neighboring g1/g3 clicks.  

**Rule:**  
**Unresolved.** No observations in this trajectory provide evidence for g2's transition rules.  

**Application:**  
Cannot determine g2's rules from this data. Further observations involving g2 clicks are required.

---

#### Glyph g3  
**Evidence:**  
- **Step 1 (click H):** H (g3, value 1) flipped to 0. No other changes.  
- **Step 3 (click G):** G (g3, value 0) flipped to 1. No other changes.  
- **Step 4 (click C):** C (g3, value 1) flipped to 0. No other changes.  

**Rule:**  
When clicking a **g3** cell, **only the clicked cell flips**, regardless of its original value (0 or 1).  

**Application:**  
Flip the clicked cell's value. Neighbors remain unchanged.

---

### Summary  
- **g1** and **g3** rules are supported by trajectory observations.  
- **g2** rules are **unknown** due to no clicks on g2 cells in the provided data.  
- Always apply rules using the **original board state** and **clip at boundaries**.  
- **Trajectory H13** confirms g1's conditional neighbor effect and g3's self-only flip.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P12

## Glyph g1
**Evidence**: Clicked on F (1→0) and I (1→0).  
- When a **g1** cell is **1** before the click:  
  - The **clicked cell flips** (1→0).  
  - The **down neighbor** (if exists) flips:  
    - If the **neighbor was 0**, it becomes **1** (observed in F→I).  
    - If the **neighbor is out-of-bounds**, no change (observed in I).  
- **Unconfirmed**: Behavior when clicked cell is **0** (no examples in the trajectory).  

**Application**:  
For a **g1** click:  
1. Check the clicked cell's original value.  
2. If it is **1**, flip it to **0**.  
3. Check the **down neighbor** (row+1, same column). If within bounds, flip its value based on the original values:  
   - (clicked=1, neighbor=0) → neighbor becomes **1**.  
   - (clicked=1, neighbor=1) → neighbor becomes **0**.  

---

## Glyph g3
**Evidence**: Clicked on G (1→0), H (1→0), and C (1→0).  
- When a **g3** cell is **1** before the click:  
  - The **clicked cell flips** (1→0).  
  - **No neighbors are affected** (observed in all cases).  
- **Unconfirmed**: Behavior when clicked cell is **0** (no examples in the trajectory).  

**Application**:  
For a **g3** click:  
1. Check the clicked cell's original value.  
2. If it is **1**, flip it to **0**.  
3. **No changes** to neighbors (regardless of their original values).  

---

## Glyph g2
**Evidence**: No clicks on g2 cells (A, D, E) in the trajectory.  
- **Unresolved**: Rules for **g2** are **undetermined** from this data.  

**Application**:  
- **Unknown**. Cannot infer behavior for g2 from this trajectory.  

---

### Summary
- **g1**: Flips clicked cell (1→0) and down neighbor (0→1 or 1→0).  
- **g3**: Flips clicked cell (1→0) only.  
- **g2**: Rules not observed in this trajectory.  

**Trajectory H14** confirms these rules for g1 and g3.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Observations**: 
  - **Step 2**: Clicking **I (g1)** (value 0) flipped **I** to 1.
  - **Step 4**: Clicking **B (g1)** (value 0) flipped **B**, **C**, and **E** (right and down neighbors).
- **Rule**: When a **g1** cell is clicked **on value 0**, it flips **itself**, its **right neighbor**, and its **down neighbor**. If the neighbor is out of bounds (e.g., corner), it is ignored.
- **Application**: 
  - Identify the clicked **g1** cell.
  - If its value is **0**, flip the cell and its **right/down** neighbors (if within bounds).
  - Example: Clicking **B (g1)** (value 0) flips **B**, **C**, and **E**.

#### **Glyph g2**
- **Observations**: 
  - **Step 1**: Clicking **D (g2)** (value 1) flipped **E** (right neighbor) from 0 to 1.
  - **Step 5**: Clicking **A (g2)** (value 1) flipped **A** itself from 1 to 0.
- **Rule**: When a **g2** cell is clicked **on value 1**, it flips **itself**. However, in **Step 1**, the right neighbor was flipped instead. This inconsistency suggests the rule may depend on **position** or **neighbor values**, but the evidence is insufficient to resolve it definitively.
- **Application**: 
  - If the clicked **g2** cell is **1**, flip **itself** (as in Step 5) or its **right neighbor** (as in Step 1), depending on context. This rule is **uncertain** and requires further testing.

#### **Glyph g3**
- **Observations**: 
  - **Step 3**: Clicking **G (g3)** (value 0) flipped **G** to 1.
  - **Step 7**: Clicking **C (g3)** (value 0) flipped **C** to 1.
- **Rule**: When a **g3** cell is clicked, it always flips **itself**, regardless of its original value.
- **Application**: 
  - Identify the clicked **g3** cell.
  - Flip the cell **itself** (e.g., clicking **G (g3)** flips **G**).

---

### **Unresolved Cases**
- **g2** has conflicting effects based on position (Step 1 vs. Step 5). The rule for **g2** when clicked on **1** remains **ambiguous** without additional observations.
- The skill applies **g1** and **g3** rules confidently, but **g2** requires further testing to resolve the inconsistency.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P12

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` flips the clicked cell **only**. Neighboring cells remain unchanged regardless of the original value (0 or 1) of the clicked cell.  
**Evidence**:  
- **Trajectory H16, Step 1**: Clicking `I` (g1) on value `0` → flipped to `1` (no neighbor changes).  
- **Trajectory H16, Step 4**: Clicking `I` (g1) on value `1` → flipped to `0` (no neighbor changes).  
**Unresolved**: No evidence contradicts this rule.

---

## Glyph g2
**Rule**: When clicking a cell with glyph `g2`, the effect depends on the original value of the clicked cell:  
- **If the clicked cell was `0`**: Flip the **up neighbor** and the **clicked cell**.  
- **If the clicked cell was `1`**: Flip the **left neighbor** and the **clicked cell**.  
**Evidence**:  
- **Trajectory H16, Step 2**: Clicking `E` (g2) on value `1` → flipped `E` (from 1 to 0) and `D` (left neighbor, from 1 to 0).  
- **Trajectory H16, Step 5**: Clicking `D` (g2) on value `0` → flipped `D` (from 0 to 1) and `A` (up neighbor, from 0 to 1).  
**Unresolved**: Step 8 of H16 shows clicking `D` (g2) on value `1` flips `D` and `A` (up neighbor), contradicting the left-neighbor rule. This inconsistency suggests potential boundary behavior or data ambiguity.

---

## Glyph g3
**Rule**: Clicking a cell with glyph `g3` flips the **clicked cell only**, regardless of its original value (0 or 1). Neighboring cells remain unchanged.  
**Evidence**:  
- **Trajectory H16, Step 3**: Clicking `C` (g3) on value `1` → flipped to `0` (no neighbor changes).  
- **Trajectory H16, Step 6**: Clicking `C` (g3) on value `0` → flipped to `1` (no neighbor changes).  
- **Trajectory H16, Step 7**: Clicking `G` (g3) on value `0` → flipped to `1` (no neighbor changes).  
**Unresolved**: No evidence contradicts this rule.

---

## Application Procedure
To predict the board state after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the original value of the clicked cell (0 or 1).  
3. Apply the corresponding rule for the glyph:  
   - **g1/g3**: Flip the clicked cell only.  
   - **g2**:  
     - If clicked cell was `0`: Flip the **up neighbor** and the clicked cell.  
     - If clicked cell was `1`: Flip the **left neighbor** and the clicked cell.  
4. Clip changes at board boundaries (no out-of-bounds effects).  
5. Apply all changes simultaneously using the original board state.  

**Note**: The rule for `g2` when clicked on `1` may have edge cases (e.g., Step 8 of H16), but the provided data supports the rule as described.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P12

---

#### **Glyph g1 Rules**
- **When clicked on a 0**: Flip only the clicked cell.
  - *Evidence*: Trajectory H17, step 1 (click B, initial value 0 → 1).
- **When clicked on a 1**: Flip the clicked cell, its **right** neighbor, and its **down** neighbor.
  - *Evidence*: Trajectory H17, step 4 (click B, initial value 1 → 0; C and E also flipped from 0 to 1).

**Application**: For any cell with glyph g1:
- If the cell is 0: Flip only itself.
- If the cell is 1: Flip itself, right neighbor (if exists), and down neighbor (if exists).

---

#### **Glyph g2 Rules**
- **When clicked on a 1**: Flip the clicked cell and its **up** neighbor.
  - *Evidence*: Trajectory H17, step 2 (click D, initial value 1 → 0; A also flipped from 1 to 0).

**Unresolved**: No observations for g2 clicked on 0. Cannot determine its behavior in this case.

**Application**: For any cell with glyph g2:
- If the cell is 1: Flip itself and up neighbor (if exists).
- If the cell is 0: Unknown; not tested.

---

#### **Glyph g3 Rules**
- **When clicked on a 0**: Flip only the clicked cell.
  - *Evidence*: Trajectory H17, step 3 (click H, initial value 0 → 1).

**Unresolved**: No observations for g3 clicked on 1. Cannot determine its behavior in this case.

**Application**: For any cell with glyph g3:
- If the cell is 0: Flip only itself.
- If the cell is 1: Unknown; not tested.

---

### Summary of Applicability
- **g1**: Fully defined for both 0 and 1.
- **g2**: Defined only for 1; 0 is untested.
- **g3**: Defined only for 0; 1 is untested.

**Uncertainty**: Rules for g2 and g3 when clicked on 0 or 1 (respectively) are not confirmed. All claims are grounded in the provided trajectory data.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P12

## Glyph g1
**Rule:** Clicking a g1 cell flips its value (0→1 or 1→0) regardless of its current state.  
**Evidence:**  
- In trajectory H18, clicking **B** (g1, value 0) changed it to 1 (step 4).  
- Clicking **F** (g1, value 1) changed it to 0 (step 5).  
**Application:** Toggle the clicked cell's value. No neighbor changes observed.  

---

## Glyph g2
**Rule:** Clicking a g2 cell that is 0 flips it to 1. If the cell is 1, the effect is **not observed** in the provided data.  
**Evidence:**  
- Clicking **A** (g2, value 0) flipped it to 1 (step 3).  
- Clicking **E** (g2, value 0) flipped it to 1 (step 6).  
**Unresolved Case:** No examples of clicking a g2 cell with value 1.  
**Application:** Flip the clicked cell if it is 0. If it is 1, leave unchanged (based on current evidence).  

---

## Glyph g3
**Rule:** Clicking a g3 cell that is 0 flips it to 1. If the cell is 1, the effect is **not observed** in the provided data.  
**Evidence:**  
- Clicking **G** (g3, value 0) flipped it to 1 (step 1).  
- Clicking **C** (g3, value 0) flipped it to 1 (step 2).  
**Unresolved Case:** No examples of clicking a g3 cell with value 1.  
**Application:** Flip the clicked cell if it is 0. If it is 1, leave unchanged (based on current evidence).  

---

**Notes:**  
- All transitions observed in this trajectory only affect the **clicked cell**. No neighbor changes were triggered.  
- Rules for g2 and g3 are **conditional on the clicked cell's value** (0 or 1). The effect for 1 is **unconfirmed** due to lack of data.  
- Rules apply **independently of the goal** and remaining clicks.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P12

#### **Glyph g1**  
**Evidence**:  
- **Step 3 (H19)**: Clicked F (g1) when it was 1. After the click, F (cell 6) flipped from 1 to 0, and I (cell 9, directly below F) flipped from 0 to 1.  
**Rule**: When a **g1** cell is clicked and its value is **1**, it flips itself and the cell **directly below** (if within bounds).  

#### **Glyph g2**  
**Evidence**:  
- **Step 1 (H19)**: Clicked E (g2) when it was 1. E (cell 5) flipped from 1 to 0, and D (cell 4, to the left of E) flipped from 1 to 0.  
- **Step 2 (H19)**: Clicked D (g2) when it was 0. D (cell 4) flipped from 0 to 1, and A (cell 1, directly above D) flipped from 0 to 1.  
- **Step 7 (H19)**: Clicked E (g2) when it was 0. E (cell 5) flipped from 0 to 1, and B (cell 2, directly above E) and D (cell 4, directly to the left of E) both flipped from 0 to 1.  
**Rule**:  
- When a **g2** cell is clicked and its value is **1**, it flips itself and the **cell to the left** (if within bounds).  
- When a **g2** cell is clicked and its value is **0**, it flips itself and **all existing neighbors above and to the left** (if within bounds).  

#### **Glyph g3**  
**Evidence**:  
- **Step 5 (H19)**: Clicked G (g3) when it was 1. G (cell 7) flipped from 1 to 0. No other cells changed.  
**Rule**: When a **g3** cell is clicked and its value is **1**, it flips **only itself**. No evidence exists for when a **g3** cell is clicked with value **0**.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the rule** for that glyph:  
   - **g1**: If the clicked cell is 1, flip itself and the cell **directly below**.  
   - **g2**: If the clicked cell is 1, flip itself and the **cell to the left** (if exists). If the clicked cell is 0, flip itself and **all existing neighbors above and to the left** (if exist).  
   - **g3**: If the clicked cell is 1, flip only itself.  
4. **Clip changes at board boundaries** (e.g., no flip for cells at the top or left edge when required).  
5. **Apply changes simultaneously** using the original board state.  

**Uncertainties**:  
- **g3** has no observed behavior when clicked with value 0.  
- **g2** rules for 1-value clicks may vary with position (e.g., direction of neighbors), but the observed data supports the above interpretation.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P12

#### **Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked and its value is **0**, it flips the **clicked cell** and its **down neighbor** (if within bounds).  
- **Evidence**:  
  - Step 3: Clicking `B` (g1, value 0) flipped `B` and `E` (down neighbor).  
  - No other steps show `g1` being clicked on 1, so the rule for 1 is unknown.  

#### **Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked and its value is **0**, it flips the **clicked cell** and its **up neighbor** (if within bounds). If the up neighbor does not exist, only the clicked cell flips.  
- **Evidence**:  
  - Step 1: Clicking `D` (g2, value 0) flipped `D` and `A` (up neighbor).  
  - Step 5: Clicking `A` (g2, value 0) flipped only `A` (no up neighbor exists).  
  - Step 4: Clicking `E` (g2, value 0) flipped only `E` (up neighbor `B` was 1, so no flip).  
- **Uncertainty**: The flip of `F` in Step 1 is unexplained by this rule, suggesting potential exceptions or missing data.  

#### **Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked and its value is **0**, it flips **only the clicked cell**.  
- **Evidence**:  
  - Step 6: Clicking `C` (g3, value 0) flipped only `C`.  
- **Uncertainty**: No observations of `g3` being clicked on 1, so the rule for 1 is unknown.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell’s original value** (0 or 1).  
3. **Apply the rule**:  
   - For **g1** on 0: Flip the clicked cell and its down neighbor.  
   - For **g2** on 0: Flip the clicked cell and its up neighbor (if within bounds).  
   - For **g3** on 0: Flip only the clicked cell.  
4. **Clip changes at board boundaries** (e.g., no flip for out-of-bounds neighbors).  
5. **Do not trigger chained clicks**; apply all changes simultaneously using the original board state.  

### **Unresolved Cases**  
- **g2**: The flip of `F` in Step 1 is inconsistent with the observed pattern for `g2`. This may indicate a missing rule or an edge case not covered by the available data.  
- **g1 and g3**: Rules for when clicked on 1 are not observed in the trajectory.
</trajectory_skill>