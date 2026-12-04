<trajectory_skill id="H01">


# Provisional Skill for Instance P11

## Glyph g3: Toggle (0 ↔ 1)
**Evidence**:  
- Clicking **I (g3)** on value `0` → toggled to `1` (Trajectory H01, Step 1).  
- Clicking **H (g3)** on value `1` → toggled to `0` (Trajectory H01, Step 4).  

**Application**:  
When a cell with glyph `g3` is clicked, its value toggles between `0` and `1`. This rule applies to all `g3` cells (A, H, I) regardless of position.  

---

## Glyph g2: Set to 1 if current value is 0  
**Evidence**:  
- Clicking **E (g2)** on value `0` → set to `1` (Trajectory H01, Step 2).  
- Clicking **D (g2)** on value `0` → set to `1` (Trajectory H01, Step 3).  

**Application**:  
When a cell with glyph `g2` is clicked and its value is `0`, it is set to `1`. No evidence exists for the effect of clicking `g2` on a `1` cell. This behavior may differ when the cell is `1`, but it is untested in this trajectory.  

---

## Glyph g1: Set to 1 if current value is 0  
**Evidence**:  
- Clicking **F (g1)** on value `0` → set to `1` (Trajectory H01, Step 5).  

**Application**:  
When a cell with glyph `g1` is clicked and its value is `0`, it is set to `1`. No evidence exists for the effect of clicking `g1` on a `1` cell. This behavior may differ when the cell is `1`, but it is untested in this trajectory.  

---

## Summary of Uncertainties  
- **g1 and g2**: Their behavior on `1` cells is **untested** and remains unknown.  
- **g3**: Fully confirmed (toggle behavior) based on two distinct clicks (0 → 1 and 1 → 0).  
- **Neighboring cells**: No evidence of indirect effects (e.g., toggling neighbors) in this trajectory. All observed changes were to the clicked cell only.  

This skill applies to all boards with the same glyph assignments and transition rules.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Glyph Transition Rules for Instance P11

#### **g1: Toggle the clicked cell**
- **Evidence**: In trajectory **H02**, clicking **F** (g1) when it was **1** changed it to **0**. No other cells changed. This supports the rule that clicking **g1** toggles the cell's value.
- **Application**: When a **g1** cell is clicked, its value flips (0 → 1 or 1 → 0). Neighboring cells remain unchanged.
- **Unresolved**: No evidence of neighbor effects when clicking **g1** on **0** (only **1** was tested).

#### **g2: Toggle the clicked cell**
- **Evidence**: 
  - Clicking **E** (g2, value **0**) in trajectory **H02** changed it to **1**.
  - Clicking **C** (g2, value **1**) later in the same trajectory changed it to **0**.
- **Application**: When a **g2** cell is clicked, its value flips. Neighboring cells are unaffected.
- **Unresolved**: The rule is consistent with toggling, but no neighbor effects were observed. The instruction mentions potential neighbor effects based on cell value, but this remains untested for **g2**.

#### **g3: Toggle the clicked cell**
- **Evidence**: Clicking **A** (g3, value **0**) in trajectory **H02** changed it to **1**. No other cells changed.
- **Application**: When a **g3** cell is clicked, its value flips. Neighboring cells remain unchanged.
- **Unresolved**: No evidence of neighbor effects when clicking **g3** on **1** (only **0** was tested).

---

### **Summary**
- **All glyphs (g1, g2, g3)** appear to toggle the clicked cell's value (0 ↔ 1) when clicked. This is supported by the observed transitions in **H02**.
- **No neighbor effects** were observed in the given trajectory, though the instruction allows for such possibilities. Further testing would be required to confirm or rule out neighbor interactions.
- **Glyph-specific rules**: Each glyph independently toggles its own cell. The glyph identity does not alter the toggle behavior based on the provided data.
</trajectory_skill>

<trajectory_skill id="H03">


# Provisional Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking g1 buttons (B, G, F) toggles their cell's value:
  - Click G (1 → 0) in trajectory H03 step 1.
  - Click B (0 → 1) in step 2.
  - Click B (1 → 0) in step 7.
- No neighboring cells changed in these cases.

**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1). The change affects only the clicked cell, regardless of its prior state.  
**Application:** When a g1 cell is clicked, invert its value. No neighboring cells are modified.

---

## Glyph g2
**Observations:**
- Clicking g2 buttons (C, D, E) toggles their cell's value:
  - Click D (1 → 0) in step 4.
  - Click C (1 → 0) in step 5.
  - Click E (1 → 0) in step 6.
  - Click C (0 → 1) in step 8.
- No neighboring cells changed in these cases.

**Rule:** Clicking a g2 cell toggles its value (0 ↔ 1). The change affects only the clicked cell, regardless of its prior state.  
**Application:** When a g2 cell is clicked, invert its value. No neighboring cells are modified.

---

## Glyph g3
**Observations:**
- Clicking g3 buttons (A, H, I) toggles their cell's value:
  - Click H (1 → 0) in step 3.
  - (No other g3 clicks in the trajectory; A and I were not clicked.)
- No neighboring cells changed in the observed case.

**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1). The change affects only the clicked cell, regardless of its prior state.  
**Application:** When a g3 cell is clicked, invert its value. No neighboring cells are modified.

---

## Unresolved Cases
- **Boundary Effects:** No evidence of boundary clipping or neighbor modifications in this trajectory. The rules for g1, g2, and g3 do not involve neighbors, but this cannot be confirmed as the data does not test such scenarios.
- **State-Dependent Rules:** The problem states that clicking a 0 or 1 may have different effects for the same glyph. However, in this trajectory, all clicks on g1, g2, and g3 toggled the cell regardless of its initial state. This suggests that the rule is state-independent for these glyphs, but this conclusion is based on limited data. Further testing would be needed to confirm or refute this.

---

## Summary
All three glyphs (g1, g2, g3) appear to follow the same rule: clicking a cell toggles its value. This rule applies only to the clicked cell and does not involve neighbors or state-dependent effects in the observed trajectory. The evidence rules out any interaction with neighboring cells in this case, but alternative explanations (e.g., state-dependent neighbor effects) remain untested.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P11

#### Glyph g1
**Observed Rule**:  
When a **g1** cell is clicked **and its value is 0**, it flips to **1**, and the cell **to the right** (if within bounds) also flips to **1**.  
- **Evidence**:  
  - Step 3: Clicking **F (g1)** (value 0) flipped **F** to 1 and **I** (cell to the right of F in row 2, column 3) to 1.  
  - Step 5: Clicking **G (g1)** (value 0) flipped **G** to 1 and **H** (cell to the right of G in row 3, column 2) to 1 (though H was already 1, the rule still applied).  

**Application Procedure**:  
- Clicking a **g1** cell with value **0** toggles it to **1** and toggles the adjacent cell to the right (if it exists).  
- **Uncertainty**: No observations for **g1** when the cell is **1**. The rule for this case is **untested**.

---

#### Glyph g2
**Observed Rule**:  
When a **g2** cell is clicked **and its value is 1**, it flips to **0**.  
- **Evidence**:  
  - Step 1: Clicking **E (g2)** (value 1) flipped it to **0**.  

**Application Procedure**:  
- Clicking a **g2** cell with value **1** toggles it to **0**.  
- **Uncertainty**: No observations for **g2** when the cell is **0**. The rule for this case is **untested**.

---

#### Glyph g3
**Observed Rule**:  
When a **g3** cell is clicked, it toggles its value (0 ↔ 1), **regardless of its initial state**. No neighboring cells are affected.  
- **Evidence**:  
  - Step 2: Clicking **H (g3)** (value 0) flipped it to **1**.  
  - Step 4: Clicking **I (g3)** (value 1) flipped it to **0**.  

**Application Procedure**:  
- Clicking a **g3** cell toggles its value **only**. No changes to neighboring cells.  

---

### Summary of Applicability and Uncertainties
- **g1** and **g2** have **partial rules** based on observed cases (0 → 1 or 1 → 0).  
- **g3** has a **complete rule** (toggle self only).  
- **Unresolved Cases**:  
  - **g1** when the cell is **1**.  
  - **g2** when the cell is **0**.  
- **No evidence** of boundary clipping effects for **g1** (e.g., clicking column 3 for g1).  
- **Rules apply independently** of the goal and remaining clicks.  

**Trajectory ID**: H04  
**Key Observations**:  
- g1 toggles self and right neighbor on 0.  
- g2 toggles self on 1.  
- g3 toggles self only.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance P11

#### Glyph g1
**Observed Behavior**:  
- Clicking a **g1** cell with value **0** toggles the cell itself and the cell **directly below** it (if within bounds).  
  - **Example 1**: Clicking **F** (g1, 0) in state `001010000` toggles F (0→1) and **I** (0→1).  
  - **Example 2**: Clicking **G** (g1, 0) in state `001011001` toggles G (0→1) and **H** (0→0? No, H remains 0. Conflict here).  
- **Inconsistency**: In step 5, clicking **F** (g1, 0) in state `001000110` (F=0, I=0) had **no effect**, contradicting the rule. This may indicate a data error or a dependency on unobserved conditions.  

**Application**:  
When clicking a **g1** cell:  
- If the cell is **0**, toggle it and the cell **directly below** (if within bounds).  
- If the cell is **1**, **no change** (observed in step 5, though untested).  

#### Glyph g2
**Observed Behavior**:  
- Clicking a **g2** cell with value **1** toggles the cell itself.  
  - **Example**: Clicking **E** (g2, 1) in state `001011101` toggles E (1→0).  

**Application**:  
When clicking a **g2** cell:  
- If the cell is **1**, toggle it.  
- If the cell is **0**, **no change** (untested, but inferred from lack of observed toggling on 0).  

#### Glyph g3
**Observed Behavior**:  
- Clicking a **g3** cell with value **0** toggles the cell itself.  
  - **Example 1**: Clicking **H** (g3, 0) in state `001001101` toggles H (0→1).  
  - **Example 2**: Clicking **A** (g3, 0) in state `001010010` toggles A (0→1).  

**Application**:  
When clicking a **g3** cell:  
- If the cell is **0**, toggle it.  
- If the cell is **1**, **no change** (untested, but inferred from lack of observed toggling on 1).  

---

### Unresolved Cases
- **g1**: The step 5 click on **F** (g1, 0) had **no effect**, conflicting with the rule derived from step 1. This may indicate a data error or a dependency on unobserved conditions (e.g., neighboring cells).  
- **g2 and g3**: No observations of clicks on **0** for **g2** or **1** for **g3**, so rules for these cases are **untested**.  

### Summary
The rules for **g2** and **g3** are supported by direct observations. For **g1**, the rule is plausible but **partially untested** due to conflicting data. Future tasks should verify **g1**'s behavior on 0 in different contexts.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs in Instance P11

#### **g1 (Glyph g1)**
- **Observed Behavior**: Clicking a g1 cell toggles its value (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - In trajectory H06, clicking **F** (g1) when it was **0** changed it to **1** (before: "100110111", after: "100111111").  
- **Application**: When a g1 cell is clicked, its value is flipped (0 ↔ 1).  
- **Unresolved Case**: No evidence exists for clicking a g1 cell that is **1** (e.g., B in the initial state). The rule assumes toggling applies universally but is untested for 1 → 0.

---

#### **g2 (Glyph g2)**
- **Observed Behavior**: Clicking a g2 cell toggles its value (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - Clicking **C** (g2) when it was **1** changed it to **0** (before: "101110110", after: "100110110").  
  - Clicking **E** (g2) when it was **0** changed it to **1** (before: "101101111", after: "101111111").  
- **Application**: When a g2 cell is clicked, its value is flipped (0 ↔ 1).  
- **Unresolved Case**: None. The rule is fully supported by the observed transitions for both 0 → 1 and 1 → 0.

---

#### **g3 (Glyph g3)**
- **Observed Behavior**: Clicking a g3 cell toggles its value **only if it is 0** (0 → 1). If the cell is 1, the effect is **not observed**.  
- **Supporting Evidence**:  
  - Clicking **A** (g3) when it was **0** changed it to **1** (before: "011110110", after: "101110110").  
  - Clicking **I** (g3) when it was **0** changed it to **1** (before: "100110110", after: "100110111").  
- **Application**: When a g3 cell is clicked:  
  - If it is **0**, toggle it to **1**.  
  - If it is **1**, **no change** (untested).  
- **Unresolved Case**: Clicking a g3 cell that is **1** (e.g., H in the initial state) has not been tested. The rule assumes no effect, but this is speculative.

---

### Summary
- **g1**: Toggle on click (0 ↔ 1).  
- **g2**: Toggle on click (0 ↔ 1).  
- **g3**: Toggle on click **only if 0**; no effect if 1 (untested).  

**Note**: Rules apply to all cells of the same glyph, regardless of position or goal. Effects are applied simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance P11

#### **Glyph g1**
**Rule**: Clicking a `g1` cell toggles its value and the cell directly below it (same column, row+1). If the cell below is out of bounds, only the clicked cell toggles.

**Evidence**:
- **Step 2**: Clicking `F` (g1, row 2, column 3) toggles itself (from 1 → 0) and the cell directly below (I, row 3, column 3, from 1 → 0).  
- **Unresolved**: No evidence for `g1` in row 1 (would toggle itself and row 2). No evidence for `g1` in row 3 (would toggle only itself).

#### **Glyph g2**
**Rule**: Clicking a `g2` cell toggles its value and the cell two rows below it (same column, row+2). If the cell two rows below is out of bounds, only the clicked cell toggles.

**Evidence**:
- **Step 3**: Clicking `E` (g2, row 2, column 2) toggles itself (from 1 → 0). No cell two rows below (row 4) exists.  
- **Step 6**: Clicking `C` (g2, row 1, column 3) toggles itself (from 1 → 0) and the cell two rows below (I, row 3, column 3, from 0 → 1).  
- **Unresolved**: No evidence for `g2` in row 3 (would toggle only itself).

#### **Glyph g3**
**Rule**: Clicking a `g3` cell toggles its value, regardless of its prior state.

**Evidence**:
- **Step 1**: Clicking `I` (g3, value 0) toggles it to 1.  
- **Step 5**: Clicking `I` (g3, value 1) toggles it to 0.  
- **Unresolved**: No evidence for `g3` in other positions, but the rule is consistent across observed clicks.

---

### Application Procedure
- **For any click**:
  - **g1**: Toggle the clicked cell and the cell directly below (if in bounds).  
  - **g2**: Toggle the clicked cell and the cell two rows below (if in bounds).  
  - **g3**: Toggle the clicked cell only.  
- **Changes apply simultaneously** to the original board state before the click.  
- **Clipping at board boundaries**: Only toggle cells within the 3×3 grid.  

**Note**: This skill is derived from the observed trajectory and assumes the rules apply universally to all boards. Unobserved scenarios (e.g., `g1` in row 1 or `g2` in row 3) remain untested.
</trajectory_skill>

<trajectory_skill id="H08">


# Skill for Instance P11

## Glyph g1
**Observations:** No clicks on g1 (B, F, G) were recorded in the trajectory. The state of these cells (B=0, F=1, G=0) remained unchanged across all steps.  
**Inference:** No evidence to determine the transition rule for g1. The rule for g1 remains **untested** and **unknown**.  
**Application:** Cannot be applied without further observations.

---

## Glyph g2
**Observations:**  
- Clicking **D (g2)** (value 0 → 1) in step 1: Only D toggled.  
- Clicking **C (g2)** (value 1 → 0) in step 2: Only C toggled.  
- Clicking **D (g2)** (value 1 → 0) in step 4: Only D toggled.  
- Clicking **E (g2)** (value 1 → 0) in step 5: Only E toggled.  

**Inference:**  
- Clicking a **g2 cell** toggles its own value (0 ↔ 1).  
- No neighboring cells are affected.  
- This rule applies regardless of the clicked cell’s value (0 or 1).  

**Application:**  
- When clicking a g2 cell, **toggle only the clicked cell**.  
- Example: Clicking C (value 1) changes it to 0, and no other cells are modified.  

---

## Glyph g3
**Observations:**  
- Clicking **H (g3)** (value 1 → 0) in step 3: H toggled to 0, and **I (right neighbor)** toggled to 1.  
- Clicking **I (g3)** (value 1 → 0) in step 6: Only I toggled (no right neighbor exists).  

**Inference:**  
- Clicking a **g3 cell with value 1** toggles itself and its **right neighbor** (if it exists).  
- No evidence for behavior when clicking a **g3 cell with value 0** (untested).  

**Application:**  
- When clicking a g3 cell with value **1**, toggle itself and the cell to its **right** (if within bounds).  
- If the cell is on the **right edge** (e.g., I), only toggle itself.  
- **Uncertainty:** Behavior for g3 cells with value 0 is **untested** and **unknown**.  

---

## Summary of Rules
- **g1:** No evidence; rule unknown.  
- **g2:** Toggle only the clicked cell.  
- **g3:** Toggle self and right neighbor (if exists) when value is 1.  

**Trajectory Evidence:**  
- g2 toggles: Steps 1, 2, 4, 5.  
- g3 toggles: Steps 3, 6.  
- g1: No clicks recorded.
</trajectory_skill>

<trajectory_skill id="H09">


# Provisional Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking **B** (g1) when it was **1** (state "011101001" → "001101000") toggled it to **0**.
- Clicking **G** (g1) when it was **0** (state "001101000" → "001101100") toggled it to **1**.
- Clicking **B** again (g1) when it was **0** (state "001111110" → "011111110") toggled it to **1**.

**Rule:**  
Clicking a **g1** button **toggles its own value** (0 ↔ 1) regardless of its initial state. No neighboring cells are affected.

**Application:**  
If a **g1** cell is clicked, its value flips. This rule applies to all instances of **g1**.

---

## Glyph g2
**Observations:**
- Clicking **E** (g2) when it was **0** (state "001101100" → "001111100") toggled it to **1**.

**Rule:**  
Clicking a **g2** button **toggles its own value** (0 ↔ 1) regardless of its initial state. No neighboring cells are affected.

**Application:**  
If a **g2** cell is clicked, its value flips. This rule applies to all instances of **g2**.

---

## Glyph g3
**Observations:**
- Clicking **I** (g3) when it was **1** (state "011101001" → "011101000") toggled it to **0**.
- Clicking **H** (g3) when it was **0** (state "001111100" → "001111110") toggled it to **1**.

**Rule:**  
Clicking a **g3** button **toggles its own value** (0 ↔ 1) regardless of its initial state. No neighboring cells are affected.

**Application:**  
If a **g3** cell is clicked, its value flips. This rule applies to all instances of **g3**.

---

## Unresolved Cases
- **No evidence of neighbor effects:** The observed transitions for all glyphs only involve the clicked cell. The problem statement notes that same-glyph rules may differ based on the cell's state (0/1), but this was not observed in the trajectory.
- **Lack of repeated tests:** For example, **g2** was only clicked once (when it was 0). A click on **g2** when it was 1 would be needed to confirm the rule fully.

## Summary
All glyphs (g1, g2, g3) follow the same rule: **clicking toggles the cell's value (0 ↔ 1)**. This rule applies independently of the cell's initial state and does not affect neighboring cells. The evidence does not rule out potential differences in behavior for different glyphs, but the observed data supports a unified rule for all.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance P11

#### **Glyph g3**  
**Observed Rule**: Clicking a cell with glyph `g3` toggles its value (0 ↔ 1).  
**Supporting Evidence**:  
- Trajectory H10:  
  - Step 1: Clicking A (g3, value 0) → toggles to 1.  
  - Step 3: Clicking A (g3, value 1) → toggles to 0.  
  - Step 5: Clicking A (g3, value 0) → toggles to 1.  
- All changes to g3 cells occur only on the clicked cell itself, with no evidence of neighbor effects.  

**Application**:  
When a `g3` cell is clicked, its value is flipped (0 → 1, 1 → 0). No neighbor cells are affected.  

---

#### **Glyph g1**  
**Observed Rule**: Clicking a cell with glyph `g1` toggles its value (0 ↔ 1) **only when the clicked cell is 1**.  
**Supporting Evidence**:  
- Trajectory H10:  
  - Step 2: Clicking F (g1, value 1) → toggles to 0.  
- No examples of clicking a `g1` cell with value 0 are present in the trajectory.  

**Unresolved Cases**:  
- The rule for `g1` when clicked on a 0 is untested. The observed behavior (toggling on 1) may not generalize to all cases.  

**Application**:  
When a `g1` cell is clicked and its value is 1, it toggles to 0. If the value is 0, the behavior is unknown and requires further testing.  

---

#### **Glyph g2**  
**Observed Rule**: Clicking a cell with glyph `g2` toggles its value (0 ↔ 1) **only when the clicked cell is 0**.  
**Supporting Evidence**:  
- Trajectory H10:  
  - Step 4: Clicking D (g2, value 0) → toggles to 1.  
  - Step 6: Clicking C (g2, value 0) → toggles to 1.  
- No examples of clicking a `g2` cell with value 1 are present in the trajectory.  

**Unresolved Cases**:  
- The rule for `g2` when clicked on a 1 is untested. The observed behavior (toggling on 0) may not generalize to all cases.  

**Application**:  
When a `g2` cell is clicked and its value is 0, it toggles to 1. If the value is 1, the behavior is unknown and requires further testing.  

---

### Summary  
- **g3**: Always toggles the clicked cell (0 ↔ 1).  
- **g1** and **g2**: Only observed toggling when clicked on 1 (g1) or 0 (g2). No evidence of neighbor effects or chained behavior in this trajectory.  
- **Unresolved**: Rules for `g1` (on 0) and `g2` (on 1) are untested. Alternative explanations (e.g., neighbor toggling) cannot be ruled out.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
**Observations:**
- **When clicked on 1 (e.g., button B in step 2):** The cell itself flips (B: 1 → 0).
- **When clicked on 0 (e.g., button F in step 1):** Cells to the left (E) and below (I) flip (E: 1 → 0, I: 1 → 0). However, in a later click on F (step 3), clicking F (0) also flipped F itself (F: 0 → 1), suggesting inconsistency in the rule.

**Supported Rule:**
- Clicking a **g1** cell **on 1** toggles the cell itself.
- Clicking a **g1** cell **on 0** flips the **left** and **below** neighbors. The inconsistency in step 3 (F flipping itself) may indicate boundary or state-dependent behavior not fully captured by this data, or a potential error in the trajectory.

**Application:**
- For a g1 cell with value 1: flip the cell itself.
- For a g1 cell with value 0: flip the left and below neighbors (if within bounds).

---

#### **Glyph g2**
**Observations:**
- **When clicked on 1 (e.g., buttons C, D in steps 4 and 6):** The cell itself flips (C: 1 → 0, D: 1 → 0).
- **When clicked on 0 (e.g., button E in step 7):** The cell itself flips (E: 0 → 1).

**Supported Rule:**
- Clicking a **g2** cell **always toggles the cell itself**, regardless of its initial value (0 or 1).

**Application:**
- For any g2 cell, clicking it flips its value (0 ↔ 1).

---

#### **Glyph g3**
**Observations:**
- **When clicked on 1 (button I in step 5):** The cell itself flips (I: 1 → 0).

**Supported Rule:**
- Clicking a **g3** cell **on 1** toggles the cell itself. No evidence exists for clicking a g3 cell on 0, so the rule for 0 is **untested**.

**Application:**
- For a g3 cell with value 1: flip the cell itself.
- For a g3 cell with value 0: **Unconfirmed**. Apply only if further data indicates a pattern.

---

### Summary of Uncertainty
- **g1:** Inconsistent behavior when clicked on 0 (step 1 vs. step 3). Likely requires more data to resolve.
- **g3:** No evidence for 0-click behavior.
- All rules apply **simultaneously** based on the original board state, with boundary clipping. Chained clicks are not triggered.
</trajectory_skill>

<trajectory_skill id="H12">


# Provisional Skill for Instance P11

## Glyph g1
**Rule**: Clicking a g1 cell toggles its value (0 ↔ 1) **regardless of its state**.  
**Evidence**:  
- **Step 1**: Clicking B (g1, initial value 0) → toggled to 1.  
- **Step 3**: Clicking B (g1, value 1) → toggled to 0.  
- **Step 5**: Clicking F (g1, value 1) → toggled to 0.  
**Application**: Toggle the clicked cell. No neighbor changes.  

---

## Glyph g2
**Rule**: Clicking a g2 cell toggles its value **if it is 1** (observed effect). The effect of clicking a 0 is **untested**.  
**Evidence**:  
- **Step 2**: Clicking D (g2, value 1) → toggled to 0.  
**Application**: If the clicked g2 cell is 1, toggle it. No neighbor changes. **Uncertainty**: No evidence for 0 → 1 behavior.  

---

## Glyph g3
**Rule**: Clicking a g3 cell toggles **itself and the cell to its right** (if within bounds). This applies **regardless of the clicked cell’s state**.  
**Evidence**:  
- **Step 4**: Clicking H (g3, value 0) → H toggled to 1, I (right neighbor) toggled to 0.  
- **Step 6**: Clicking H (g3, value 1) → H toggled to 0, I toggled to 1.  
**Application**: Toggle the clicked cell and the cell to its right (if in bounds).  

---

## Unresolved Cases
- **g2**: No observations for clicking a g2 cell with value 0.  
- **g3**: No observations for clicking g3 cells in columns 1 or 3 (e.g., A or I), but the rule is inferred from H’s behavior.  

This skill applies to the observed transitions and is grounded in the trajectory H12.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for Instance P11: Glyph Transition Rules

## Glyph g1
**Rule**:  
- If the clicked cell is **1**, toggle **itself**.  
- If the clicked cell is **0**, toggle **itself** and the **cell directly below** (if in bounds).  

**Evidence**:  
- Clicking **B (g1, value 1)** toggled **B** from 1 → 0 (Trajectory H13, step 3).  
- Clicking **F (g1, value 0)** toggled **F** (0 → 1) and **I** (0 → 1) (Trajectory H13, step 6).  

**Unresolved Case**:  
- No observation for g1 when clicked on a **0** in a position where the cell below is out of bounds (e.g., row 3).  

---

## Glyph g2
**Rule**:  
- **Always toggle itself**, regardless of its value (0 or 1).  

**Evidence**:  
- Clicking **C (g2, value 1)** toggled **C** from 1 → 0 (Trajectory H13, step 2).  
- Clicking **C (g2, value 0)** toggled **C** from 0 → 1 (Trajectory H13, step 4).  
- Clicking **E (g2, value 0)** toggled **E** from 0 → 1 (Trajectory H13, step 5).  

**Unresolved Case**:  
- No observation for g2 when clicked on a **0** and neighboring cells (e.g., whether it affects adjacent cells).  

---

## Glyph g3
**Rule**:  
- If the clicked cell is **1**, toggle **itself** and the **cell directly to the right** (if in bounds).  
- If the clicked cell is **0**, the effect is **unknown** (not observed in this trajectory).  

**Evidence**:  
- Clicking **A (g3, value 1)** toggled **A** (1 → 0) and **B** (0 → 1) (Trajectory H13, step 1).  
- Clicking **H (g3, value 1)** toggled **H** (1 → 0) and **I** (1 → 0) (Trajectory H13, step 7).  

**Unresolved Case**:  
- No observation for g3 when clicked on a **0** (e.g., whether it affects itself or other cells).  

---

## Application Procedure
1. **Check the value** of the clicked cell before the click (0 or 1).  
2. **Apply the glyph-specific rule** based on the value:  
   - For **g1**: Toggle self if 1; toggle self and cell below (if in bounds) if 0.  
   - For **g2**: Always toggle self.  
   - For **g3**: Toggle self and cell to the right (if in bounds) if 1.  
3. **Clip changes at board boundaries** (e.g., do not affect cells outside the grid).  
4. **Do not trigger chained clicks** (apply changes simultaneously based on the original board state).  

**Note**: Rules are inferred from Trajectory H13. Unobserved cases (e.g., g1/g3 on 0, g2 on 0 with neighbor effects) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P11: Glyph Transition Rules

## Glyph g1 (e.g., button G)
**Observed Rule**: Clicking a `g1` cell when its value is **0** toggles it to **1**.  
**Evidence**:  
- Trajectory H14, Step 1: Clicking `G` (g1, value 0) changed it to 1.  
- No evidence for clicking `g1` when it is 1 (e.g., button F in the initial state was 1 but never clicked).  
**Application**:  
- If a `g1` cell is 0, clicking it sets it to 1.  
- If a `g1` cell is 1, the effect is **untested** and **unknown**.

---

## Glyph g2 (e.g., buttons D, E, F)
**Observed Rule**: Clicking a `g2` cell when its value is **0** sets it to **1** and sets the cell to the **right** (same row, next column) to **1**.  
**Evidence**:  
- Trajectory H14, Step 4: Clicking `D` (g2, value 0) set `D` and `E` to 1.  
- Trajectory H14, Step 5: Clicking `E` (g2, value 0) set `E` and `F` to 1 (F was already 1, but the rule applies regardless).  
**Application**:  
- If a `g2` cell is 0, clicking it sets it and the cell to the right to 1.  
- If a `g2` cell is 1, the effect is **untested** and **unknown**.  
- **Boundary Handling**: If the cell is in the rightmost column (e.g., `I`), the "right" cell is ignored.

---

## Glyph g3 (e.g., buttons H, I)
**Observed Rule**: Clicking a `g3` cell **toggles** its value (0 ↔ 1).  
**Evidence**:  
- Trajectory H14, Step 2: Clicking `H` (g3, value 0) set it to 1.  
- Trajectory H14, Step 3: Clicking `H` (g3, value 1) set it back to 0.  
**Application**:  
- Clicking a `g3` cell always toggles its value, regardless of its prior state.  
- No untested possibilities for this glyph (rule is fully supported by observations).

---

## Summary of Uncertainty
- **g1 and g2**: Effects of clicking when their value is **1** are **untested**.  
- **g3**: Rule is fully supported by observations.  
- **Boundary Cases**: g2 rules apply only if the "right" cell exists (e.g., `I` has no right neighbor).  
- **Unresolved Cases**: No evidence for chained transitions or interactions between glyphs.  

This skill applies to any board with these glyphs and their observed behaviors. Use with caution for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking button **F** (g1) when it was **1** changed it to **0** (step H15).
- Clicking button **G** (g1) when it was **0** changed it to **1** (step H15).
- No neighboring cells changed in either case.

**Inferred Rule:**
Clicking a **g1** button **toggles its value** (0 ↔ 1) **independently of neighboring cells**. This rule applies regardless of the cell's initial state (0 or 1).

**Application:**
- When a **g1** button is clicked, its value is flipped (0 → 1 or 1 → 0).
- No other cells are affected by this action.

---

## Glyph g2
**Observations:**
- Clicking button **C** (g2) when it was **0** changed it to **1** (step H15).
- No neighboring cells changed.

**Inferred Rule:**
Clicking a **g2** button **toggles its value** (0 ↔ 1) **independently of neighboring cells**. This rule applies regardless of the cell's initial state (0 or 1).

**Application:**
- When a **g2** button is clicked, its value is flipped (0 → 1 or 1 → 0).
- No other cells are affected by this action.

---

## Glyph g3
**Observations:**
- Clicking button **A** (g3) when it was **0** changed it to **1** (step H15).
- No neighboring cells changed.

**Inferred Rule:**
Clicking a **g3** button **toggles its value** (0 ↔ 1) **independently of neighboring cells**. This rule applies regardless of the cell's initial state (0 or 1).

**Application:**
- When a **g3** button is clicked, its value is flipped (0 → 1 or 1 → 0).
- No other cells are affected by this action.

---

## Summary
All three glyphs (**g1**, **g2**, **g3**) share the same transition rule: **clicking a button toggles its own value** (0 ↔ 1). Neighboring cells are unaffected. This rule is consistent with all observed transitions in the trajectory.

**Unresolved Cases:**
- The note about differing effects for clicking **0** vs. **1** on the same glyph is not supported by the given data. No evidence of neighboring cell changes exists in this trajectory. Alternative explanations (e.g., no effect on neighbors) are consistent with the observations.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance P11

---

#### **Glyph g1**
**Observed Rule:**  
When a **g1** cell is clicked and its value is **0**, it toggles to **1**. No neighboring cells are affected.  
- **Evidence:**  
  - **Step 1 (H16):** Clicking **G** (g1, value 0) changed it to **1**.  
  - **Step 4 (H16):** Clicking **F** (g1, value 0) changed it to **1**.  
- **Untested Possibility:**  
  If a **g1** cell is clicked while its value is **1**, it may toggle to **0** (not observed in this trajectory).  

**Application:**  
- Click a **g1** cell. If its value is **0**, it becomes **1**.  
- If its value is **1**, the effect is **untested** (do not assume).  

---

#### **Glyph g3**
**Observed Rule:**  
- If a **g3** cell is clicked and its value is **0**, it toggles to **1**, and the cell to its **right** (if within bounds) also toggles.  
- If a **g3** cell is clicked and its value is **1**, it toggles to **0**, and no other cells are affected.  
- **Evidence:**  
  - **Step 2 (H16):** Clicking **H** (g3, value 1) toggled it to **0** (no other changes).  
  - **Step 3 (H16):** Clicking **A** (g3, value 0) toggled **A** to **1** and **B** to **0**.  
- **Boundary Rule:**  
  If the cell is on the rightmost column (e.g., **I**), clicking it when **0** toggles only itself (no cell to the right exists).  

**Application:**  
- Click a **g3** cell.  
  - If its value is **0**: Toggle itself and the cell to the right (if valid).  
  - If its value is **1**: Toggle only itself.  

---

#### **Glyph g2**
**Observations:**  
No **g2** cells were clicked in the provided trajectory.  
- **No evidence** to infer transition rules for **g2**.  
- **Untested Possibility:**  
  Any rule (e.g., toggling itself, neighbors, or conditional behavior) remains **unconfirmed**.  

**Application:**  
- **No rule** can be applied for **g2** based on this trajectory.  

---

### Summary  
- **g1** and **g3** have defined rules based on observed transitions.  
- **g2** lacks observed data; its behavior is **unknown**.  
- All changes occur **simultaneously** using the **original board state**.  
- **Boundary clipping** ensures no out-of-bounds modifications.  

**Trajectory ID:** H16  
**Uncertainty Note:** Rules for **g2** and untested cases for **g1** and **g3** remain speculative.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking **g1 on a 0** cell (e.g., step 2: B=0) sets the cell and its adjacent cells to **1**.  
  - Before: `1 0 1 1 1 1 1 1 1` → After: `1 1 1 1 1 1 1 1 1`  
  - Adjacent cells (A, C, D, E) were already **1**, so no visible change.  
- Clicking **g1 on a 1** cell (e.g., step 4: B=1) toggles the cell to **0** and its **down-right neighbor (E)** to **0**.  
  - Before: `1 1 0 1 1 1 1 1 1` → After: `1 0 0 1 0 1 1 1 1`  

**Rule:**  
- **g1 on 0**: Set the cell and its adjacent cells to **1**.  
- **g1 on 1**: Toggle the cell and its **down-right neighbor** to **0**.  

**Uncertainty:**  
- No evidence for **g1 on 1** affecting other cells (e.g., A, C, D). Only **E** changed in step 4.  
- No observed behavior for **g1 on 1** when neighbors are **0**.

---

## Glyph g2
**Observations:**
- Clicking **g2 on a 0** cell (e.g., step 1: D=0) toggles the cell to **1**.  
  - Before: `1 0 1 0 1 1 1 1 1` → After: `1 0 1 1 1 1 1 1 1`  
- Clicking **g2 on a 1** cell (e.g., step 3: C=1) toggles the cell to **0**.  
  - Before: `1 1 1 1 1 1 1 1 1` → After: `1 1 0 1 1 1 1 1 1`  

**Rule:**  
- **g2**: Toggle the cell’s state (**0→1** or **1→0**) regardless of its previous value.  
- **No effect on adjacent cells**.  

**Uncertainty:**  
- No evidence of neighbor changes for **g2**. All effects are **local**.

---

## Glyph g3
**Observations:**
- Clicking **g3 on a 1** cell (e.g., step 8: H=1) toggles the cell to **0** and its **right neighbor (I)** to **1**.  
  - Before: `1 0 0 1 1 0 0 1 0` → After: `1 0 0 1 1 0 0 0 1`  

**Rule:**  
- **g3 on 1**: Toggle the cell and its **right neighbor**.  

**Uncertainty:**  
- Only **one instance** observed (clicking H=1). No data for **g3 on 0** or other neighbor interactions.  
- Cannot confirm if **g3 on 0** behaves differently or if other neighbors (e.g., up/down) are affected.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s state (0 or 1)** before the click.  
3. Apply the glyph-specific rule:  
   - **g1**: Toggle or set adjacent cells based on the cell’s state.  
   - **g2**: Toggle only the clicked cell.  
   - **g3**: Toggle the cell and its right neighbor (if 1).  
4. **Clip at board boundaries** and apply changes **simultaneously** using the original board state.  

**Note:** This skill is **provisional** due to limited data for **g1 on 1** and **g3**. Repeated observations are needed to confirm rules.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance P11

#### **Glyph g1**
- **Observations**: 
  - Clicking **F (g1)** when it was **0** toggled itself (F) and the cell to the left (E).
  - Clicking **G (g1)** when it was **0** toggled only itself (no left neighbor exists in column 1).
  - Clicking **G (g1)** when it was **1** toggled only itself (no evidence of left/right neighbor toggles).
- **Rule**: 
  - When **clicked on 0**, toggle **itself** and the **cell to the left** (if it exists).
  - When **clicked on 1**, toggle **only itself**.
- **Application**: 
  - Identify the cell's value before the click.
  - If **0**, toggle the cell and its left neighbor (if within bounds).
  - If **1**, toggle only the cell.

#### **Glyph g2**
- **Observations**: 
  - Clicking **D (g2)** and **E (g2)** when they were **0** toggled only themselves.
- **Rule**: 
  - When **clicked on 0**, toggle **only itself**.
- **Application**: 
  - If the cell is **0**, toggle it.
  - **Unresolved**: No observations for g2 clicked on **1**; behavior is unknown.

#### **Glyph g3**
- **Observations**: 
  - No clicks on **A, H, or I (g3)** in the trajectory.
- **Rule**: 
  - **Unresolved**: No data to infer behavior for g3.

---

### Summary of Evidence and Uncertainty
- **g1**: Confirmed rules for 0 and 1 based on toggling patterns. Clicking on 0 affects left neighbor; clicking on 1 affects only itself.
- **g2**: Only tested on 0 (toggles itself). Behavior for 1 is **untested**.
- **g3**: **No observations**; rules cannot be inferred.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P11

#### **g1 Transition Rule**
**Evidence**:  
- Clicking **F** (g1, value 1) in step 2 changed **F (position 6)** from 1 → 0 and **I (position 9)** from 1 → 0.  
- **F** is in row 2, column 3. **I** is directly below **F** (row 3, column 3).  

**Rule**:  
When a **g1** button is clicked and its original value is **1**, it flips the **clicked cell** and the **cell directly below** (if in bounds).  

**Application**:  
- For a **g1** button in position (row, column), if the original value is **1**, flip:  
  - The cell itself.  
  - The cell in the same column, one row below (if within the board).  

---

#### **g3 Transition Rule**  
**Evidence**:  
- Clicking **H** (g3, value 1) in step 1 changed **H (position 8)** from 1 → 0 and **I (position 9)** from 0 → 1.  
- Clicking **A** (g3, value 1) in step 3 changed **A (position 1)** from 1 → 0, but **B (position 2)** (to the right) remained 1.  

**Rule**:  
When a **g3** button is clicked and its original value is **1**, it flips the **clicked cell** and the **cell to the right** (if in bounds).  

**Uncertainty**:  
- The rule is supported by the first step (H and I flipped).  
- However, the third step (A clicked) contradicts this: **A** was flipped, but **B** (to the right) was **not** flipped. This inconsistency may indicate:  
  - A **boundary condition** (e.g., different behavior for edge cells).  
  - A **data error** in the observation.  
  - A **conditional rule** (e.g., flipping only the clicked cell if the cell to the right is 0).  

**Application**:  
- For a **g3** button in position (row, column), if the original value is **1**, flip:  
  - The cell itself.  
  - The cell in the same row, one column to the right (if within the board).  

---

#### **g2 Transition Rule**  
**Evidence**:  
- No **g2** buttons were clicked in trajectory **H19**.  

**Uncertainty**:  
- No observations are available to infer **g2** rules from this trajectory.  

**Application**:  
- Insufficient data to determine **g2** rules.  

---

### Summary  
- **g1**: Confirmed rule (flip cell and cell below when value is 1).  
- **g3**: Tentative rule (flip cell and cell to the right when value is 1), but conflicting evidence requires further testing.  
- **g2**: No evidence provided in this trajectory.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs in Instance P11

#### **g1: Toggle Below Cell on 0**
- **Rule**: When a `g1` button is clicked and its value is `0`, set the clicked cell to `1` and the cell directly below it (if within bounds) to `1`. If the cell below is out of bounds, only the clicked cell is set to `1`.
- **Evidence**:
  - **Step 1**: Clicking `F` (row 2, column 3, value `0`) sets `F` to `1` and `I` (directly below) to `1`.
  - **Step 3**: Clicking `G` (row 3, column 1, value `0`) sets `G` to `1` (no cell below).
- **Unresolved**: No examples of clicking a `g1` cell with value `1` exist in the trajectory to confirm the rule for `1`.

---

#### **g2: Set to 1 on 0**
- **Rule**: When a `g2` button is clicked and its value is `0`, set the clicked cell to `1`. No other cells are affected.
- **Evidence**:
  - **Step 6**: Clicking `E` (row 2, column 2, value `0`) sets `E` to `1`.
- **Unresolved**: No examples of clicking a `g2` cell with value `1` exist to confirm the rule for `1`.

---

#### **g3: Toggle Right Cell on Any Value**
- **Rule**: When a `g3` button is clicked, toggle the clicked cell and the cell directly to its right (if within bounds). If the right cell is out of bounds, only the clicked cell is toggled.
- **Evidence**:
  - **Step 2**: Clicking `H` (row 3, column 2, value `1`) toggles `H` and `I` (right) to `0`.
  - **Step 4**: Clicking `H` (row 3, column 2, value `0`) toggles `H` to `1` and `I` to `0`.
  - **Step 5**: Clicking `A` (row 1, column 1, value `0`) toggles `A` to `1` and `B` (right) to `1`. However, the observed result shows `B` remains `0`, which **conflicts** with this rule. This discrepancy may indicate a boundary or positional exception, but no further data is available to resolve it.
- **Unresolved**: The behavior of `g3` when clicking `A` (step 5) contradicts the proposed rule, suggesting an untested edge case or alternative rule for certain positions.

---

### Application Procedure
- **For g1**: Click a `g1` cell. If it is `0`, set the cell and the one below to `1`. If it is `1`, the rule is untested.
- **For g2**: Click a `g2` cell. If it is `0`, set the cell to `1`. If it is `1`, the rule is untested.
- **For g3**: Click a `g3` cell. Toggle the cell and the one to its right. If the right cell is out of bounds, toggle only the clicked cell.

**Note**: The rule for `g3` may have exceptions for edge cells (e.g., `A`), but this requires further testing. The rules for `g1` and `g2` are supported by the trajectory, but their behavior when clicking `1` is untested.
</trajectory_skill>