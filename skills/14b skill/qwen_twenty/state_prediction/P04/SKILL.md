<trajectory_skill id="H01">


### Skill for Instance P04

#### **g1 (Glyph g1)**
- **Observations**: Clicking **D** (g1) in the final step (value `1`) flips it to `0` with no neighboring changes. No other clicks on g1 were recorded.
- **Inferred Rule**: When **g1 is clicked on a cell with value 1**, it **flips itself** to `0`. No neighbors are affected.
- **Application**: Clicking a g1 cell with value `1` will flip it to `0`. If clicked on `0`, the rule is untested (no evidence).

#### **g2 (Glyph g2)**
- **Observations**: Clicking **H** (g2) in the first step (value `1`) flips it to `0` with no neighboring changes. No other clicks on g2 were recorded.
- **Inferred Rule**: When **g2 is clicked on a cell with value 1**, it **flips itself** to `0`. No neighbors are affected.
- **Application**: Clicking a g2 cell with value `1` will flip it to `0`. If clicked on `0`, the rule is untested (no evidence).

#### **g3 (Glyph g3)**
- **Observations**: 
  - Clicking **E** (g3) on value `1` flipped **E** to `0` and **D** (up neighbor) from `0` to `1`.
  - Clicking **C** (g3) on value `1` flipped **C** to `0` and **B** (left neighbor) from `0` to `1`.
- **Inferred Rule**: When **g3 is clicked on a cell with value 1**, it **flips itself** to `0` and **flips the up neighbor** (if exists) or **left neighbor** (if up neighbor does not exist) based on position. The neighbor's final value is determined by the rule: for (clicked=1, neighbor=0), the neighbor flips to `1`; for (clicked=1, neighbor=1), the neighbor flips to `0` (untested).
- **Application**: Click a g3 cell with value `1` to flip it to `0` and the relevant neighbor (up or left, depending on position). If the neighbor is `0`, it becomes `1`; if `1`, it becomes `0`.

#### **Unresolved Cases**
- No evidence exists for clicking g1 or g2 on `0`, or g3 on `0` or when neighbors are `1`. The rules for these scenarios remain untested and uncertain.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Instance P04

## Glyph g1
**Evidence**:  
- Clicking **D** (g1, value 1) in step 2 caused only **D** to flip from 1→0.  
- Clicking **G** (g1, value 1) in step 4 caused only **G** to flip from 1→0.  

**Rule**:  
When a **g1** cell is clicked and its value is **1**, it flips to **0**. No neighbors are affected.  
**Boundary Behavior**: Applies regardless of position (e.g., edge cells).  
**Uncertainty**: No evidence for **g1** clicked on **0**.

---

## Glyph g2
**Evidence**:  
- Clicking **H** (g2, value 0) in step 1 caused **H** (0→1) and its **right neighbor I** (1→0) to flip.  
- Clicking **B** (g2, value 0) in step 3 caused **B** (0→1) and its **right neighbor C** (0→1) to flip.  

**Rule**:  
When a **g2** cell is clicked and its value is **0**, it and its **right neighbor** flip.  
**Boundary Behavior**: If the clicked cell is in the rightmost column (e.g., **I**), only the clicked cell is flipped (no right neighbor).  
**Uncertainty**: No evidence for **g2** clicked on **1**.

---

## Glyph g3
**Evidence**:  
No **g3** cells were clicked in the recorded trajectory (H02).  

**Rule**:  
**Unknown**. No observed interactions with **g3** cells in this instance.  
**Uncertainty**: Requires further data to infer rules for **g3**.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell’s original value** (0 or 1).  
3. Apply the corresponding rule:  
   - **g1**: Flip the clicked cell if it was **1**.  
   - **g2**: Flip the clicked cell and its **right neighbor** if it was **0**.  
   - **g3**: **Unknown**—no rule defined.  
4. **Clip at board boundaries** (e.g., ignore nonexistent neighbors).  
5. **Update all cells simultaneously** using the original board state.  

**Note**: This skill is derived from trajectory H02. For **g3**, additional observations are required to define its rules.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Transition Rules for Glyphs in Instance P04

#### **Glyph g1**
**Observed Behavior:**
- When clicked on a **0**, the **clicked cell flips to 1**, and **no neighbors are affected**.
  - **Evidence**: Steps 4 (click D), 6 (click I), and 7 (click G) all involved clicking g1 buttons on 0, resulting in only the clicked cell flipping.
- **Unresolved Case**: Clicking a **1** (not observed in the trajectory). No data to infer behavior for this scenario.

**Application Procedure**:
- Clicking any g1 cell (D, G, I) on a **0** flips only the cell itself. Do not assume behavior for 1s unless further evidence is available.

---

#### **Glyph g2**
**Observed Behavior:**
- When clicked on a **1**, the **clicked cell flips to 0**, and the **right neighbor flips** (if it exists).
  - **Evidence**: Step 2 (click B): B was 1, flipped to 0, and right neighbor C (0 → 1).
- When clicked on a **0**, the **clicked cell flips to 1**, and **no neighbors are affected**.
  - **Evidence**: Step 3 (click F): F was 0, flipped to 1; no other changes.

**Application Procedure**:
- Clicking a g2 cell (B, F, H) on a **1** flips the cell and its **right neighbor** (if within bounds). Clicking on a **0** flips only the cell itself.

---

#### **Glyph g3**
**Observed Behavior:**
- When clicked on a **1**, the **clicked cell flips to 0**, and **no neighbors are affected**.
  - **Evidence**: Step 1 (click E): E was 1, flipped to 0; no other changes.
- When clicked on a **0**, the **clicked cell flips to 1**, and the **left neighbor flips** (if it exists).
  - **Evidence**: Step 5 (click E): E was 0, flipped to 1; left neighbor D (1 → 0).

**Application Procedure**:
- Clicking a g3 cell (A, C, E) on a **1** flips only the cell. On a **0**, flips the cell and its **left neighbor** (if within bounds).

---

### Notes on Uncertainty
- **g1**: No evidence exists for clicking a 1. Rules for this case are **unresolved**.
- **Boundary Handling**: Neighbor updates are clipped at board edges (e.g., leftmost cells have no left neighbor, rightmost have no right neighbor).
- **Independence**: Rules apply regardless of the goal or remaining clicks.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P04

#### **Glyph g1 Rules**
- **Observations**: Clicking g1 cells (positions D, G, I) in the trajectory:
  - **Original value 1** (e.g., D, I): Flips itself and the **right neighbor** if it exists.  
    - Example: Clicking D (1) flipped D (1→0) and E (1→0).  
    - Example: Clicking I (1) flipped I (1→0) (no right neighbor, so only itself).  
  - **Original value 0** (e.g., G): Flips only itself.  
    - Example: Clicking G (0) flipped G (0→1).  
- **Application**: When clicking a g1 cell:  
  - If the cell is **1**, flip it and its **right neighbor** (if within bounds).  
  - If the cell is **0**, flip it **only**.  

#### **Glyph g2 Rules**
- **Observations**: Clicking g2 cells (positions B, F) in the trajectory:
  - **Original value 1** (e.g., B): Flips itself and the **right neighbor** if it exists.  
    - Example: Clicking B (1) flipped B (1→0) and C (0→1).  
  - **Original value 0** (e.g., F): Flips only itself.  
    - Example: Clicking F (0) flipped F (0→1).  
- **Application**: When clicking a g2 cell:  
  - If the cell is **1**, flip it and its **right neighbor** (if within bounds).  
  - If the cell is **0**, flip it **only**.  

#### **Glyph g3 Rules**
- **Observations**: No clicks on g3 cells (positions A, C, E) in the trajectory.  
  - The only change involving a g3 cell (C) was caused by clicking a g2 cell (B), not by clicking a g3 cell.  
  - No data on the effect of clicking a g3 cell.  
- **Application**: **Insufficient data** to determine the rule for g3 in this trajectory.  
  - Further observations (e.g., clicking g3 cells) are required to infer its behavior.  

---

### Summary
- **g1** and **g2** follow a **self-flip + right-neighbor flip (if 1)** or **self-flip only (if 0)** rule.  
- **g3** rules remain **undetermined** based on this trajectory.  
- **Unresolved case**: g3's behavior is unknown due to lack of direct clicks on g3 cells in the provided data.
</trajectory_skill>

<trajectory_skill id="H05">


# State-Transition Rules for Glyphs g1, g2, and g3

## g1
### Supporting Evidence
- **Trajectory H05, Step 4**: Clicking **D (g1)** on a **0** flipped **D** from **0 → 1**. No other cells changed.  
  - Original state: `101010111`  
  - After clicking D: `101110111`  
  - Only D changed (from 0 to 1).  

### Rule
- When **g1** is clicked:  
  - **Always flip the clicked cell** (regardless of its original value).  
  - **No effect on neighbors** (based on observed behavior).  

### Application
- Clicking any **g1** cell toggles its value (0 ↔ 1).  
- **Uncertainty**: Only one observed case; behavior for g1 clicked on **1** is untested.

---

## g2
### Supporting Evidence
- **Trajectory H05, Steps 1, 2, 3, 5**: Clicking **F (g2)** on **0** or **1** toggled **F** alone.  
  - Example:  
    - Step 1: `110010111` → `110011111` (F: 0 → 1).  
    - Step 2: `110011111` → `101011111` (F: 1 → 0).  
    - No other cells changed in these steps.  

### Rule
- When **g2** is clicked:  
  - **Always flip the clicked cell** (regardless of its original value).  
  - **No effect on neighbors** (based on observed behavior).  

### Application
- Clicking any **g2** cell toggles its value (0 ↔ 1).  
- **Uncertainty**: No neighbor effects observed; behavior for g2 clicked on **1** (if any) is consistent with flipping itself.

---

## g3
### Supporting Evidence
- **Trajectory H05, Step 6**: Clicking **C (g3)** on **1** flipped **C** from **1 → 0** and **B** (left neighbor) from **0 → 1**.  
  - Original state: `101111111`  
  - After clicking C: `110111111`  
  - **C** (clicked cell): 1 → 0  
  - **B** (left neighbor): 0 → 1  

### Rule
- When **g3** is clicked:  
  - If the clicked cell was **1**, flip **itself** and its **left neighbor**.  
  - If the clicked cell was **0**, the rule is **untested** (no observed evidence).  

### Application
- Clicking a **g3** cell:  
  - If it was **1**, flip it and its **left neighbor**.  
  - If it was **0**, the effect is **unknown** (no evidence).  

### Uncertainty
- Only one observed case for g3. Behavior for g3 clicked on **0** is untested.  

---

## Summary of Rules
- **g1**: Flip clicked cell (no neighbors).  
- **g2**: Flip clicked cell (no neighbors).  
- **g3**: If clicked on **1**, flip itself and left neighbor; if clicked on **0**, effect unknown.  

**Note**: Rules apply simultaneously using the original board state. Neighbors are clipped at boundaries.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P04

#### **Glyph g1**
- **Observations**: 
  - Clicking D (g1) in initial state `010101101` (D=1) flips D to 0, with no neighbor changes.
  - Clicking D again later (value 0) flips it back to 1.
- **Rule**: When a **g1** cell is clicked, it **flips its own value** (0→1 or 1→0) **regardless of its original state**. No neighbors are affected.
- **Application**: Toggle the clicked cell's value.

#### **Glyph g2**
- **Observations**: 
  - Clicking F (g2) in state `010001101` (F=1) flips F to 0.
  - Clicking H (g2) in state `010000110` (H=0) flips H to 1.
- **Rule**: When a **g2** cell is clicked, it **flips its own value** (0→1 or 1→0) **regardless of its original state**. No neighbors are affected.
- **Application**: Toggle the clicked cell's value.

#### **Glyph g3**
- **Observations**: 
  - Clicking A (g3) in state `001000111` (A=0) flips A to 1.
- **Rule**: When a **g3** cell is clicked, it **flips its own value** (0→1 or 1→0) **regardless of its original state**. No neighbors are affected.
- **Application**: Toggle the clicked cell's value.

---

### **Summary**
- **All glyphs (g1, g2, g3)** follow the same rule: clicking a cell **toggles its own value**. No neighboring cells are affected. This applies **regardless of the original value** (0 or 1) of the clicked cell.
- **Unresolved Cases**: The trajectory does not include examples where clicking a cell affects neighbors. The rules are inferred solely from observed toggles of the clicked cell. No evidence supports neighbor interactions for any glyph in this instance.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance P04

#### Glyph g1
**Rule:** Clicking a `g1` cell flips the cell itself, regardless of its original value (0 or 1). No neighbors are affected.  
**Evidence:**  
- **Step 1:** Clicking D (g1) on 0 flipped D from 0→1.  
- **Step 4:** Clicking D (g1) on 1 flipped D from 1→0.  
- **Step 7:** Clicking I (g1) on 0 flipped I from 0→1.  
**Application:** When a `g1` cell is clicked, toggle its value (0↔1) independently of neighbors.  

---

#### Glyph g2
**Rule:** Clicking a `g2` cell flips the cell itself, regardless of its original value (0 or 1). No neighbors are affected.  
**Evidence:**  
- **Step 2:** Clicking H (g2) on 1 flipped H from 1→0.  
- **Step 5:** Clicking F (g2) on 0 flipped F from 0→1.  
- **Step 8:** Clicking F (g2) on 1 flipped F from 1→0.  
**Application:** When a `g2` cell is clicked, toggle its value (0↔1) independently of neighbors.  

---

#### Glyph g3
**Rule:** Clicking a `g3` cell when it is **0** flips the cell and its **left neighbor** (if the neighbor exists). When clicked on **1**, the effect is **unobserved** in the provided trajectory.  
**Evidence:**  
- **Step 3:** Clicking A (g3) on 0 flipped A from 0→1 (no left neighbor, so only A changed).  
- **Step 6:** Clicking E (g3) on 0 flipped E from 0→1 and its left neighbor D from 0→1.  
**Application:**  
- If a `g3` cell is clicked and its original value is **0**, flip the cell and its **left neighbor** (if within bounds).  
- If the cell is on the **left edge** (e.g., A, D, G), only the cell itself is flipped.  
- **Unresolved case:** No data exists for `g3` clicked on **1**; the effect in this scenario is unknown.  

---

### Summary
- **g1 and g2** always flip the clicked cell alone.  
- **g3** flips the cell and its left neighbor when clicked on **0**, but behavior for **1** is unobserved.  
- Rules apply **independently** of remaining clicks or goals.  
- **Unresolved:** No evidence for `g3` on 1; assume further data may refine this rule.
</trajectory_skill>

<trajectory_skill id="H08">


# Skill for Instance P04: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:** Clicking a **g1** cell flips the clicked cell (0→1 or 1→0) and has no effect on neighbors.  
**Evidence:**  
- **Step 1 (H08):** Clicked G (g1, original 0) → flipped to 1. No other changes.  
- **Step 3 (H08):** Clicked I (g1, original 1) → flipped to 0. No other changes.  
**Application:** When a g1 cell is clicked, toggle its value and ignore neighbors.

---

## Glyph g3
**Rule:** Clicking a **g3** cell flips the clicked cell and the cell **above** it (row-1, same column), regardless of the original value (0 or 1).  
**Evidence:**  
- **Step 2 (H08):** Clicked E (g3, original 1) → flipped E (1→0) and D (above E, 0→1).  
- **Step 4 (H08):** Clicked E (g3, original 0) → flipped E (0→1) and D (above E, 1→0).  
**Application:** When a g3 cell is clicked, toggle the clicked cell and the cell directly above it. Clip at board boundaries (e.g., no cell above row 1).

---

## Glyph g2
**Rule:** Clicking a **g2** cell **when it is 1** flips the clicked cell and the **right** and **down-left** neighbors.  
**Uncertainty:** No observed cases of clicking a g2 cell with value 0.  
**Evidence:**  
- **Step 5 (H08):** Clicked B (g2, original 1) → flipped B (1→0), right neighbor C (1→0), and down-left neighbor D (1→0).  
**Application:** When a g2 cell is clicked:  
- If the original value is **1**, flip the clicked cell, right neighbor, and down-left neighbor.  
- If the original value is **0**, the effect is **untested** and cannot be inferred from this trajectory.

---

## Notes
- Rules apply simultaneously using the original board state.  
- Neighbor updates depend on the **original values** of the clicked cell and affected neighbors.  
- This skill is derived from the trajectory H08 and does not assume behavior beyond the observed examples.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill for Instance P04

## Glyph g1
**Rule:** When a cell with glyph `g1` is clicked:
- If the cell was **0** before the click, **flip the clicked cell only**.
- **No evidence** for when the cell was **1** (untested).

**Evidence:**
- **Trajectory H09, Step 1:** Clicking `I` (g1, 0) flipped `I` from 0→1.
- **Trajectory H09, Step 4:** Clicking `G` (g1, 0) flipped `G` from 0→1.

**Application:** Clicking a `g1` cell with value **0** toggles it to **1**. If the cell was **1**, the rule is **unknown** (not observed).

---

## Glyph g2
**Rule:** When a cell with glyph `g2` is clicked:
- If the cell was **1** before the click, **flip the clicked cell and its right neighbor**.
- **No evidence** for when the cell was **0** (untested).

**Evidence:**
- **Trajectory H09, Step 2:** Clicking `F` (g2, 1) flipped `F` from 1→0 (no right neighbor, so only `F` changed).
- **Trajectory H09, Step 5:** Clicking `B` (g2, 1) flipped `B` and its right neighbor `C` from 1→0.

**Application:** Clicking a `g2` cell with value **1** toggles it and its **right neighbor**. If the cell was **0**, the rule is **unknown** (not observed).

---

## Glyph g3
**Rule:** When a cell with glyph `g3` is clicked:
- If the cell was **0** before the click, **flip the clicked cell and its left neighbor**.
- If the cell was **1** before the click, **flip the clicked cell only**.

**Evidence:**
- **Trajectory H09, Step 3:** Clicking `C` (g3, 0) flipped `C` and its left neighbor `B` from 0→1.
- **Trajectory H09, Step 6:** Clicking `A` (g3, 1) flipped `A` from 1→0 (no left neighbor, so only `A` changed).

**Application:** Clicking a `g3` cell:
- Toggles the **clicked cell** and its **left neighbor** if the cell was **0**.
- Toggles the **clicked cell only** if the cell was **1**.
</trajectory_skill>

<trajectory_skill id="H10">


# State-Transition Skill for Instance P04

## Glyph g1
**Rule:**  
When a **g1** button is clicked:
- If the clicked cell is **0**, it flips itself only.  
- If the clicked cell is **1**, the effect is **not observed** in the provided trajectory.  

**Supporting Evidence:**  
- In **Step 2**, clicking **I** (g1, value 0) flipped only itself (from 0 → 1).  
- No observations exist for g1 clicked on a 1.  

**Application:**  
- Clicking a g1 cell when it is 0 flips only the cell itself.  
- For g1 cells with value 1, the rule is **undetermined** based on the given data.  

---

## Glyph g2
**Rule:**  
When a **g2** button is clicked:
- Regardless of the clicked cell's value (**0** or **1**), it flips **itself** and its **right neighbor** (if the neighbor exists).  

**Supporting Evidence:**  
- **Step 1:** Clicking **H** (g2, value 1) flipped itself (H: 1 → 0) and right neighbor **I** (1 → 0).  
- **Step 4:** Clicking **H** (g2, value 0) flipped itself (H: 0 → 1) and right neighbor **I** (1 → 0).  

**Application:**  
- Clicking a g2 cell always flips itself and its right neighbor (if in bounds).  

---

## Glyph g3
**Rule:**  
When a **g3** button is clicked:
- If the clicked cell is **1**, it flips its **right neighbor** (if exists), otherwise the **left neighbor**.  
- If the clicked cell is **0**, it flips its **left neighbor** (if exists), otherwise the **right neighbor**.  

**Supporting Evidence:**  
- **Step 3:** Clicking **C** (g3, value 1) flipped itself (C: 1 → 0) and **left neighbor B** (0 → 1) (no right neighbor).  
- **Step 5:** Clicking **A** (g3, value 1) flipped itself (A: 1 → 0) and **right neighbor B** (1 → 0) (no left neighbor).  
- **Step 6:** Clicking **E** (g3, value 0) flipped itself (E: 0 → 1) and **left neighbor D** (1 → 0).  

**Application:**  
- For a g3 cell:  
  - If **value is 1**, prioritize flipping the **right neighbor** (if exists), else the **left**.  
  - If **value is 0**, prioritize flipping the **left neighbor** (if exists), else the **right**.  

---

## Unresolved Cases
- **g1** when clicked on a 1: No evidence in the trajectory.  
- **g3** rules depend on the clicked cell's value and position, but the behavior is consistent with the observed transitions.  

**Trajectory IDs:** H10 (all steps).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P04

#### **Glyph g1**  
- **Rule**: Clicking a `g1` cell when it is **0** flips **only the clicked cell**.  
- **Evidence**:  
  - In trajectory `H11`, clicking `I` (g1, value 0) flipped only `I` from 0 to 1.  
- **Application**:  
  - If a `g1` cell is 0, flip it to 1.  
  - If a `g1` cell is 1, no changes occur (no evidence for this case).  

---

#### **Glyph g2**  
- **Rule**: Clicking a `g2` cell when it is **0** flips **the clicked cell and its right neighbor** (if in bounds).  
- **Evidence**:  
  - In trajectory `H11`, clicking `H` (g2, value 0) flipped `H` (0→1) and its right neighbor `I` (1→0).  
- **Application**:  
  - If a `g2` cell is 0, flip it and its right neighbor.  
  - If a `g2` cell is 1, no changes occur (no evidence for this case).  

---

#### **Glyph g3**  
- **Rule**:  
  - If a `g3` cell is **0**, flip **the clicked cell and its left neighbor** (if in bounds).  
  - If a `g3` cell is **1**, flip **the clicked cell and its left neighbor** (if in bounds).  
- **Evidence**:  
  - Clicking `C` (g3, 0) flipped `C` and its left neighbor `B` (1→0).  
  - Clicking `A` (g3, 1) flipped only `A` (no left neighbor).  
  - Clicking `E` (g3, 1) flipped `E` and its left neighbor `D` (1→0).  
- **Application**:  
  - Always flip the clicked `g3` cell and its left neighbor (if in bounds), regardless of the clicked cell’s value.  

---

### Unresolved Cases  
- **g1** and **g2** rules for **1**-valued cells are **untested** (no evidence in the trajectory).  
- **g3** rules for **1**-valued cells are **observed to match 0-valued behavior**, but the problem statement allows for potential differences.  

### Prediction Procedure  
To predict the board after a click:  
1. Identify the clicked cell’s glyph and its value (0 or 1).  
2. Apply the glyph-specific rule:  
   - **g1**: Flip only the clicked cell if it was 0.  
   - **g2**: Flip the clicked cell and its right neighbor if it was 0.  
   - **g3**: Flip the clicked cell and its left neighbor (if in bounds), regardless of its value.  
3. Clip changes at board boundaries (e.g., no left neighbor for column 1).  
4. Apply all changes simultaneously using the original board state.  

**Cited Trajectory**: `H11` (steps 1–5).
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P04

#### **Glyph g1**
**Rule:** Clicking a `g1` cell toggles its own value (0 ↔ 1). No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicked `I` (g1, value 1) → flipped to 0. No other cells changed.  
- **Step 2:** Clicked `G` (g1, value 0) → flipped to 1. No other cells changed.  
- **Step 3:** Clicked `I` (g1, value 0) → flipped to 1. No other cells changed.  
- **Step 6:** Clicked `I` (g1, value 1) → flipped to 0. No other cells changed.  
**Application:** When a `g1` cell is clicked, flip only the clicked cell.  

---

#### **Glyph g2**
**Rule:** When a `g2` cell is **0**, clicking it toggles itself and its **right neighbor**. When a `g2` cell is **1**, the effect is **unobserved** (no data).  
**Evidence:**  
- **Step 5:** Clicked `H` (g2, value 0) → flipped to 1, and right neighbor `I` (value 1) flipped to 0.  
**Application:** If a `g2` cell is 0, toggle itself and its right neighbor. If it is 1, the effect is unknown (requires further observation).  

---

#### **Glyph g3**
**Rule:** When a `g3` cell is **1**, clicking it toggles itself and its **left neighbor**. When a `g3` cell is **0**, the effect is **unobserved** (no data).  
**Evidence:**  
- **Step 4:** Clicked `C` (g3, value 1) → flipped to 0, and left neighbor `B` (value 0) flipped to 1.  
**Application:** If a `g3` cell is 1, toggle itself and its left neighbor. If it is 0, the effect is unknown (requires further observation).  

---

### Notes on Unresolved Cases  
- **g2 and g3** have incomplete rules: their behavior when clicked on **1** (for g2) or **0** (for g3) is not observed in this trajectory.  
- Rules apply **independently** of the goal or remaining clicks.  
- All changes are applied **simultaneously** using the **original board state**.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for Instance P04

## Glyph g1
**Rule:** Clicking a g1 cell flips the clicked cell's value (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking G (g1, value 0) in step 3 flipped it to 1.  
- Clicking I (g1, value 1) in step 7 flipped it to 0.  
**Application:** When a g1 cell is clicked, its value is toggled independently of neighbors.  

---

## Glyph g2
**Rule:** Clicking a g2 cell flips the clicked cell's value. No neighbors are affected.  
**Evidence:**  
- Clicking F (g2, value 1) in step 2 flipped it to 0.  
- Clicking F (g2, value 0) in step 6 flipped it to 1.  
**Application:** When a g2 cell is clicked, its value is toggled independently of neighbors.  

---

## Glyph g3
**Rule:** Clicking a g3 cell flips the clicked cell's value and its left neighbor (if within bounds).  
**Evidence:**  
- Clicking E (g3, value 1) in step 1 flipped E (1→0) and its left neighbor D (1→0).  
- Clicking C (g3, value 0) in step 5 flipped C (0→1) and its left neighbor B (0→1).  
- Clicking A (g3, value 0) in step 4 flipped A (0→1) with no left neighbor (boundary).  
**Application:** When a g3 cell is clicked, flip the clicked cell and its left neighbor (if the neighbor exists).  

---

**Unresolved Cases:**  
- No evidence contradicts the rules for g1, g2, or g3 in this trajectory.  
- The rules are derived from observed transitions and are consistent with all steps.  
- No chained effects or boundary interactions beyond clipping are observed.  

**Application Procedure for New Boards:**  
1. Identify the glyph of the clicked cell.  
2. For g1 or g2: Toggle the clicked cell's value.  
3. For g3: Toggle the clicked cell and its left neighbor (if in bounds).  
4. Apply changes simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P04

## Glyph g1
**Rule**: Clicking a g1 cell flips the cell itself only.  
**Evidence**:  
- Clicking **D** (g1, value 1) in step 4 flipped D from 1 to 0.  
- Clicking **I** (g1, value 1) in step 6 flipped I from 1 to 0.  
**Application**: When a g1 cell is clicked, regardless of its original value (0 or 1), it flips itself. However, **no data exists** for g1 cells with value 0, so this rule is uncertain for that case.

---

## Glyph g2
**Rule**:  
- If the clicked g2 cell is **0**, it flips itself and its **right neighbor** (if the neighbor exists).  
- If the clicked g2 cell is **1**, it flips itself only.  
**Evidence**:  
- **Step 1**: Clicking **F** (g2, value 0) flipped F from 0 to 1 (no right neighbor, so only F changed).  
- **Step 2**: Clicking **B** (g2, value 0) flipped B and its right neighbor **C** (from 0 to 1).  
- **Step 3**: Clicking **F** (g2, value 1) flipped F from 1 to 0 (no neighbor change).  
- **Step 8**: Clicking **H** (g2, value 0) flipped H and its right neighbor **I** (from 0 to 1).  
**Application**: For a g2 cell, check its original value before clicking. If 0, flip self and right neighbor (if in bounds); if 1, flip self only.

---

## Glyph g3
**Rule**: Clicking a g3 cell flips the cell itself only.  
**Evidence**:  
- **Step 5**: Clicking **E** (g3, value 1) flipped E from 1 to 0.  
**Application**: When a g3 cell is clicked, it flips itself. **No data exists** for g3 cells with value 0, so this rule is uncertain for that case.

---

## Unresolved Cases
- **g1 and g3**: The rules for these glyphs are inferred from cases where the clicked cell was **1**. No observations exist for when these glyphs are clicked while holding **0**, so their behavior in that scenario remains **untested**.  
- **g2**: The rule for g2 is fully supported by the trajectory, including boundary conditions (e.g., F has no right neighbor).  

**Note**: These rules apply to all boards with the same glyphs, but further testing is required to confirm behavior for unobserved cases (e.g., g1/g3 with value 0).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance P04

#### Glyph g1
**Evidence**:  
- Clicking G (g1, value 1) in **Step 1** flipped itself (from 1 to 0).  
- Clicking D (g1, value 1) in **Step 4** flipped itself (from 1 to 0).  
- Clicking G (g1, value 1) in **Step 6** had **no effect** (remained 1).  

**Inference**:  
When **g1** is clicked and its original value is **1**, it **flips itself** in most cases. However, **Step 6** contradicts this, suggesting the rule may depend on unobserved conditions (e.g., neighbor values or boundary checks). **Uncertainty remains** due to inconsistent outcomes.

**Application**:  
- Click a **g1** cell with value **1** to flip it.  
- If no change occurs, recheck the original value and neighbors for potential dependencies.

---

#### Glyph g2
**Evidence**:  
- Clicking F (g2, value 1) in **Step 3** flipped itself (from 1 to 0).  
- Clicking H (g2, value 0) in **Step 7** flipped its **right neighbor** (I) from 1 to 0.  

**Inference**:  
- If **g2** is clicked and its original value is **1**, it **flips itself**.  
- If its original value is **0**, it **flips the right neighbor** (if it exists).  

**Application**:  
- Click a **g2** cell with value **1** to flip it.  
- Click a **g2** cell with value **0** to flip its **right neighbor** (if in bounds).

---

#### Glyph g3
**Evidence**:  
- Clicking C (g3, value 1) in **Step 5** flipped itself (from 1 to 0) and its **left neighbor** (B) from 0 to 1.  

**Inference**:  
- If **g3** is clicked and its original value is **1**, it **flips itself and its left neighbor** (if it exists).  

**Application**:  
- Click a **g3** cell with value **1** to flip it and its **left neighbor** (if valid).  

---

### Summary
- **g1**: Flips itself on 1, but **inconsistent behavior** observed (e.g., Step 6).  
- **g2**: Flips self on 1, or right neighbor on 0.  
- **g3**: Flips self and left neighbor on 1.  

**Unresolved Cases**:  
- **g1** requires further data to resolve the discrepancy in Step 6.  
- Rules apply **independently of board boundaries** (neighbors are clipped if out of bounds).  

**Trajectory Reference**:  
- **H15** (Steps 1–8) provides all observed transitions.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P04

## Glyph g1
**Evidence**: 
- Clicking button **I** (g1, value 0) flips it to 1. No neighbors changed.
- Clicking button **G** (g1, value 0) flips it to 1. No neighbors changed.

**Rule**:  
When a **g1** cell is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Uncertainty**: No evidence for behavior when a **g1** cell is clicked on **1** (no such clicks in the trajectory).

---

## Glyph g2
**Evidence**: 
- Clicking button **B** (g2, value 1) flips it to 0. No neighbors changed.
- Clicking button **F** (g2, value 0) flips it to 1. No neighbors changed.

**Rule**:  
When a **g2** cell is clicked, it flips its value (0→1 or 1→0). No neighboring cells are affected.  
**Uncertainty**: None—consistent behavior observed for both 0 and 1 states.

---

## Glyph g3
**Evidence**:  
No clicks occurred on any **g3** cells (A, C, E) in the trajectory.  

**Rule**:  
**Unknown**. No observations in this trajectory to determine the behavior of **g3**.  

---

## Application Procedure
- For **g1** and **g2**, clicking a cell flips its value (0↔1) **only** if the original value is **0** (for **g1**) or **any value** (for **g2**).  
- For **g3**, no rules can be applied based on this trajectory.  
- Changes occur **simultaneously** using the original board state.  
- **Goal**: Use these rules to predict board states for future tasks.  

**Trajectory Reference**: H16 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P04

#### Glyph g1
**Evidence**:  
- Clicking **D** (g1, value 0) flipped **D** and **E** (right neighbor).  
- Clicking **D** (g1, value 0) again flipped **D** and **E** again.  

**Rule**:  
When a **g1** button is clicked and its value is **0**, it flips the **clicked cell** and its **right neighbor** (if within bounds).  

**Application**:  
- Identify the clicked cell's value.  
- If **0**, flip the clicked cell and its right neighbor (if exists).  
- If **1**, no observed behavior (rule not established in this trajectory).  

**Uncertainty**:  
No cases where a **g1** button was clicked while its value was **1**. The rule for this scenario is unknown.

---

#### Glyph g2
**Evidence**:  
- Clicking **F** (g2, value 0) flipped **F** only.  
- Clicking **H** (g2, value 1) flipped **H** and **I** (right neighbor).  

**Rule**:  
When a **g2** button is clicked:  
- If its value is **0**, flip **only the clicked cell**.  
- If its value is **1**, flip the **clicked cell** and its **right neighbor** (if within bounds).  

**Application**:  
- Check the clicked cell's value.  
- Apply the corresponding flip rule based on its value.  

**Uncertainty**:  
No cases where a **g2** button was clicked while its value was **1** in earlier steps (e.g., if a **g2** button was **1** and clicked before step 4). The rule for **g2** on **1** is confirmed by step 4 but requires validation against other scenarios.

---

#### Glyph g3
**Evidence**:  
- Clicking **C** (g3, value 0) flipped **C** and **B** (left neighbor).  
- Clicking **A** (g3, value 0) flipped **A** only (no left neighbor).  

**Rule**:  
When a **g3** button is clicked and its value is **0**, it flips the **clicked cell** and its **left neighbor** (if within bounds).  

**Application**:  
- Identify the clicked cell's value.  
- If **0**, flip the clicked cell and its left neighbor (if exists).  
- If **1**, no observed behavior (rule not established in this trajectory).  

**Uncertainty**:  
No cases where a **g3** button was clicked while its value was **1**. The rule for this scenario is unknown.  

---

### Summary of Observed Rules
- **g1**: Flips self and right neighbor on **0**.  
- **g2**: Flips self only on **0**, self and right neighbor on **1**.  
- **g3**: Flips self and left neighbor on **0**.  

**Unresolved Cases**:  
- **g1** and **g3** when clicked on **1**.  
- **g2** when clicked on **1** in scenarios not observed in this trajectory.  

**Application**: Use the above rules for known cases; avoid assumptions for unresolved scenarios.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P04: State-Transition Rules for Glyphs

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` flips the **clicked cell only**, regardless of its original value (0 or 1).  
**Evidence**:  
- Step 3: Clicking **G** (g1, value 1) flipped **G** (from 1 → 0).  
- Step 5: Clicking **D** (g1, value 0) flipped **D** (from 0 → 1).  
**Application**: When a `g1` cell is clicked, flip the cell itself. Neighbors remain unchanged.  

---

## Glyph g2
**Rule**: Clicking a cell with glyph `g2` **flips the clicked cell and its right neighbor** if the clicked cell was **0** before the click. If the clicked cell was **1**, the rule is **not observed** in the provided data.  
**Evidence**:  
- Step 2: Clicking **H** (g2, value 0) flipped **H** (from 0 → 1) and its right neighbor **I** (from 1 → 0).  
**Application**: When a `g2` cell is clicked and its original value is **0**, flip the clicked cell and its right neighbor. If the right neighbor is out of bounds (e.g., column 3), only the clicked cell flips.  

---

## Glyph g3
**Rule**: Clicking a cell with glyph `g3` behaves differently based on its original value:  
- If the clicked cell was **0**, it flips **the clicked cell and its left neighbor**.  
- If the clicked cell was **1**, it flips **only the clicked cell**.  
**Evidence**:  
- Step 1: Clicking **E** (g3, value 0) flipped **E** (from 0 → 1) and its left neighbor **D** (from 1 → 0).  
- Step 4: Clicking **A** (g3, value 1) flipped **A** (from 1 → 0). No left neighbor exists for **A**, so only the clicked cell flipped.  
**Application**: When a `g3` cell is clicked:  
- If the original value is **0**, flip the clicked cell and its left neighbor (if within bounds).  
- If the original value is **1**, flip the clicked cell only.  

---

## Unresolved Cases
- **g2 on value 1**: No observations in the trajectory test this scenario. The rule for `g2` when clicked on **1** is **unknown** based on the provided data.  
- **g3 on value 1 with neighbors**: The rule for `g3` when clicked on **1** is confirmed, but no evidence exists for whether neighbors might be affected in other contexts.  

This skill applies to all boards with the same glyph rules, assuming the environment adheres to the observed patterns.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P04

#### Glyph g1
**Observed Rule:**  
When a **g1** button is clicked **on a 1**, it flips **only itself**.  
**Evidence:**  
- In the final step of trajectory H19, clicking **I (g1)** (which was 1) changed it to 0. No other cells were affected.  
**Uncertainty:**  
- No data on **g1** clicked on 0. The rule for 0 is untested.

#### Glyph g2
**Observed Rule:**  
When a **g2** button is clicked **on a 1**, it flips **itself, its left, and right neighbors**.  
**Evidence:**  
- In trajectory H19, clicking **B (g2)** (which was 1) flipped **A (left), B (self), and C (right)** from 1→0, 1→0, and 1→0 respectively.  
**Uncertainty:**  
- No data on **g2** clicked on 0. The rule for 0 is untested.

#### Glyph g3
**Observed Rule:**  
When a **g3** button is clicked **on a 0**, it flips **itself and its left neighbor**.  
**Evidence:**  
- In trajectory H19:  
  - Clicking **C (g3)** (0) flipped **B (left) and C (self)** from 0→1, 0→1.  
  - Clicking **E (g3)** (0) flipped **D (left) and E (self)** from 0→1, 0→1.  
**Uncertainty:**  
- No data on **g3** clicked on 1. The rule for 1 is untested.

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - **g1 (1 → 0)**: Flip only the clicked cell.  
   - **g2 (1 → 0)**: Flip the clicked cell and its left/right neighbors.  
   - **g3 (0 → 1)**: Flip the clicked cell and its left neighbor.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).  
5. **Update all cells simultaneously** using the original board state.  

**Note:** Rules for untested cases (e.g., g1 on 0, g2 on 0, g3 on 1) are unknown and should not be assumed.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for Instance P04

## Glyph g1 (Buttons D, G, I)
- **Rule**: Clicking a g1 button flips **only the clicked cell** regardless of its original value (0 or 1).  
- **Evidence**:  
  - Step 1: Clicked D (g1, original 0) → flipped to 1.  
  - Step 4: Clicked I (g1, original 1) → flipped to 0.  
  - Step 5: Clicked D (g1, original 0) → flipped to 1.  
- **Application**: When a g1 button is clicked, flip its own value (0→1 or 1→0). No neighbors are affected.

## Glyph g2 (Buttons B, F, H)
- **Rule**:  
  - If the clicked g2 button is **0**, flip **itself and its right neighbor** (if in bounds).  
  - If the clicked g2 button is **1**, the effect is **unknown** (no observed instances).  
- **Evidence**:  
  - Step 6: Clicked B (g2, original 0) → flipped B (0→1) and right neighbor C (1→0).  
  - Step 7: Clicked F (g2, original 0) → flipped F (0→1) (no right neighbor to affect).  
- **Application**: When a g2 button is clicked:  
  - If original value is 0, flip self and right neighbor (if exists).  
  - If original value is 1, **no rule established** from observations.

## Glyph g3 (Buttons A, C, E)
- **Rule**:  
  - If the clicked g3 button is **1**, flip **itself and the cell above** (if in bounds).  
  - If the clicked g3 button is **0**, the effect is **unknown** (no observed instances).  
- **Evidence**:  
  - Step 3: Clicked E (g3, original 1) → flipped E (1→0) and cell above D (1→0).  
- **Application**: When a g3 button is clicked:  
  - If original value is 1, flip self and cell above (if exists).  
  - If original value is 0, **no rule established** from observations.

## Unresolved Cases
- **g2 (1)**: No observed clicks on g2 buttons with original value 1.  
- **g3 (0)**: No observed clicks on g3 buttons with original value 0.  
- **Boundary Handling**: For g2 and g3, effects are clipped at board boundaries (e.g., rightmost column for g2, top row for g3).  

This skill applies to any board with glyphs g1, g2, and g3, using the inferred rules and clipping at boundaries. Unresolved cases require further observations.
</trajectory_skill>