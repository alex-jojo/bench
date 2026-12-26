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

<trajectory_skill id="H06">


# Skill for Instance P10

## Glyph g1
**Rule**: Clicking a `g1` button flips the clicked cell only, regardless of its original value (0 or 1).  
**Evidence**:  
- Clicking `B` (g1, value 0) flipped it to 1.  
- Clicking `D` (g1, value 1) flipped it to 0.  
- Clicking `B` (g1, value 1) flipped it to 0.  

**Application**: When a `g1` cell is clicked, toggle its value (0→1 or 1→0). No neighbors are affected.

---

## Glyph g2
**Rule**: Clicking a `g2` button flips the clicked cell only, regardless of its original value (0 or 1).  
**Evidence**:  
- Clicking `F` (g2, value 1) flipped it to 0.  
- Clicking `E` (g2, value 0) flipped it to 1.  

**Application**: When a `g2` cell is clicked, toggle its value (0→1 or 1→0). No neighbors are affected.

---

## Glyph g3
**Rule**: Clicking a `g3` button **when it is 1** flips the clicked cell and its **left neighbor** (if it exists). When it is 0, the rule is **not observed** (no evidence in the trajectory).  
**Evidence**:  
- Clicking `C` (g3, value 1) flipped `C` (1→0) and its left neighbor `B` (1→0).  
- Clicking `A` (g3, value 1) flipped `A` (1→0) but had no left neighbor, so only `A` changed.  

**Application**:  
- If a `g3` cell is 1, clicking it toggles itself and its left neighbor (if it exists).  
- If a `g3` cell is 0, the effect is **unknown** (no evidence in the trajectory).  

**Uncertainty**: The rule for `g3` when clicked on 0 is not determined by the given observations.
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

<trajectory_skill id="H17">


### Skill for Instance P10

#### Glyph g1
**Observed Rule:**  
- When a **g1** cell is clicked and its original value is **0**, it **flips to 1** with **no effect on neighbors**.  
- **Unobserved Case:** The effect of clicking a **g1** cell with original value **1** is not tested in the trajectory.  

**Evidence:**  
- In trajectory **H17**, clicking **B (g1)** with value **0** flipped it to **1** (from `000101101` → `010101101`).  

---

#### Glyph g2
**Observed Rule:**  
- When a **g2** cell is clicked and its original value is **1**, it **flips to 0** and the **right neighbor** (if it exists) also **flips**.  
- **Unobserved Case:** The effect of clicking a **g2** cell with original value **0** is not tested in the trajectory.  

**Evidence:**  
- Clicking **F (g2)** (value **1**) in `011101101` flipped **F** to **0** (no neighbor change) → `011100101`.  
- Clicking **G (g2)** (value **1**) in `011100101` flipped **G** to **0** and **H** to **1** → `011100011`.  

---

#### Glyph g3
**Observed Rule:**  
- When a **g3** cell is clicked and its original value is **0**, it **flips to 1** with **no effect on neighbors**.  
- When a **g3** cell is clicked and its original value is **1**, it **flips to 0** and the **left neighbor** (if it exists) also **flips**.  

**Evidence:**  
- Clicking **C (g3)** (value **0**) in `010101101` flipped **C** to **1** (no neighbor change) → `011101101`.  
- Clicking **I (g3)** (value **1**) in `011100011` flipped **I** to **0** and **H** to **0** → `011100000`.  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** for the glyph and original value:  
   - **g1 (0):** Flip the clicked cell only.  
   - **g2 (1):** Flip the clicked cell and its **right neighbor** (if in bounds).  
   - **g3 (0):** Flip the clicked cell only.  
   - **g3 (1):** Flip the clicked cell and its **left neighbor** (if in bounds).  
4. **Clip changes at board boundaries** (e.g., no effect for out-of-bounds neighbors).  
5. **Update all cells simultaneously** based on the original board state.  

**Unresolved Cases:**  
- The rules for **g1 (1)** and **g2 (0)** are untested and cannot be inferred from the provided trajectory.
</trajectory_skill>