<trajectory_skill id="H01">


### Skill: State Transition Rules for Glyphs g1, g2, g3

#### **g1:**
- **Observed Rule:** When a **g1** cell is **1** before clicking, it flips to **0**, and the **cell to the right** also flips to **0**.  
- **Supporting Evidence:**  
  - **Step 4 (click D, g1):** Before: D=1, E=0. After: D=0, E=0.  
- **Application:**  
  - Clicking a **g1** cell with value **1** flips it to **0** and the cell to its right (if in bounds) to **0**.  
- **Unresolved Cases:**  
  - No evidence exists for clicking a **g1** cell with value **0**. The effect of such a click is **unknown**.  

---

#### **g2:**
- **Observed Rule:** When a **g2** cell is **1** before clicking, it flips to **0**, and the **cell to the right** flips to **1**.  
- **Supporting Evidence:**  
  - **Step 1 (click H, g2):** Before: H=1, I=0. After: H=0, I=1.  
- **Application:**  
  - Clicking a **g2** cell with value **1** flips it to **0** and the cell to its right (if in bounds) to **1**.  
- **Unresolved Cases:**  
  - No evidence exists for clicking a **g2** cell with value **0**. The effect of such a click is **unknown**.  

---

#### **g3:**
- **Observed Rule:** When a **g3** cell is **1** before clicking, it flips to **0**, and the **cell to the left** flips to **1**.  
- **Supporting Evidence:**  
  - **Step 2 (click E, g3):** Before: E=1, D=0. After: E=0, D=1.  
  - **Step 3 (click C, g3):** Before: C=1, B=0. After: C=0, B=1.  
- **Application:**  
  - Clicking a **g3** cell with value **1** flips it to **0** and the cell to its left (if in bounds) to **1**.  
- **Unresolved Cases:**  
  - No evidence exists for clicking a **g3** cell with value **0**. The effect of such a click is **unknown**.  

---

### Notes:
- **Boundary Handling:** Changes are **clipped at board boundaries** (e.g., clicking the rightmost cell affects no cell to the right).  
- **Simultaneity:** All changes are applied **simultaneously** using the **original board state** before the click.  
- **Chained Clicks:** No chained effects are triggered; only the immediate rule applies.  
- **Limitations:** The rules are derived from a single trajectory (H01) and are **conditional on the clicked cell being 1**. Effects for **0** are untested and **not confirmed**.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance P04

#### Glyph g1
**Observations:**
- Clicking **D (g1, value 1)** in step 2: D flips from 1 → 0.
- Clicking **G (g1, value 1)** in step 4: G flips from 1 → 0.

**Rule:**  
When a cell with glyph **g1** is clicked and its value is **1**, it flips to **0**.  
**Application:**  
- Identify the cell's value before clicking.  
- If the value is **1**, flip it to **0**.  
- Changes apply **only to the clicked cell**.  

**Uncertainty:**  
No evidence for g1 behavior when clicked on **0** (no such event in the trajectory).

---

#### Glyph g2
**Observations:**
- Clicking **H (g2, value 0)** in step 1: H flips from 0 → 1, and **I (right neighbor)** flips from 1 → 0.  
- Clicking **B (g2, value 0)** in step 3: A, B, and C (entire row) change from **1, 0, 0 → 1, 1, 1**.  

**Rule:**  
When a cell with glyph **g2** is clicked and its value is **0**, it **flips the cell and its right neighbor**.  
**Application:**  
- Identify the cell's value before clicking.  
- If the value is **0**, flip the **clicked cell** and its **right neighbor** (if within bounds).  
- Changes apply **only to the clicked cell and its right neighbor**.  

**Uncertainty:**  
The step 3 change (entire row flipping) contradicts the observed rule in step 1. This may reflect an untested possibility (e.g., edge-case behavior for row 1), but the evidence does not rule out alternative rules. The row-wide flip in step 3 is **not supported** by other observations and may be an anomaly or untested scenario.

---

#### Glyph g3
**Observations:**  
- No clicks on g3 in the trajectory.  

**Rule:**  
**Unobserved**. No evidence to infer the transition rule for **g3**.  

**Application:**  
- Cannot be determined from the given trajectory.  

**Uncertainty:**  
No recorded interactions with g3 cells in this instance. The rule may depend on unobserved conditions.

---

### Summary
- **g1**: Flips to 0 when clicked on 1.  
- **g2**: Flips the cell and its right neighbor when clicked on 0 (step 1). Step 3's row-wide flip is **untested** and **not confirmed**.  
- **g3**: No evidence.  

**Unresolved Cases:**  
- g2's behavior in step 3 (row-wide flip) may reflect an untested rule or error.  
- g3's transition rule is unknown.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance P04

#### **g1 Transition Rule**
- **Observations**: 
  - Clicking **g1** on a **1** (e.g., step 4: D=1 → E=1) flips the **cell to the right**.
  - Clicking **g1** on a **0** (e.g., step 7: G=0 → G=1) flips the **cell itself** to 1.
- **Rule**: 
  - When a **g1** cell is clicked:
    - If its value is **1**, flip the **cell to the right** (clip at board boundaries).
    - If its value is **0**, flip the **cell itself** to **1**.
- **Evidence**: 
  - Step 4 (click D=1 → E=1), Step 7 (click G=0 → G=1).
- **Uncertainty**: 
  - No evidence for clicking **g1** on a **0** in column 3 (no cell to the right), but the rule still applies.

---

#### **g2 Transition Rule**
- **Observations**: 
  - Clicking **g2** on a **1** (e.g., step 2: B=1 → B=0, C=1) flips the **cell itself** to 0 and the **cell to the right**.
  - Clicking **g2** on a **0** (e.g., step 3: F=0 → F=1) flips the **cell itself** to 1.
- **Rule**: 
  - When a **g2** cell is clicked:
    - If its value is **1**, flip the **cell itself** to **0** and the **cell to the right** (clip at board boundaries).
    - If its value is **0**, flip the **cell itself** to **1**.
- **Evidence**: 
  - Step 2 (click B=1 → B=0, C=1), Step 3 (click F=0 → F=1).
- **Uncertainty**: 
  - No evidence for clicking **g2** on a **0** in column 3 (no cell to the right), but the rule still applies.

---

#### **g3 Transition Rule**
- **Observations**: 
  - Clicking **g3** on a **1** (e.g., steps 1 and 5: E=1 → E=0) flips the **cell itself** to 0.
- **Rule**: 
  - When a **g3** cell is clicked:
    - If its value is **1**, flip the **cell itself** to **0**.
    - If its value is **0**, **no change** (untested).
- **Evidence**: 
  - Step 1 (click E=1 → E=0), Step 5 (click E=1 → E=0).
- **Uncertainty**: 
  - No evidence for clicking **g3** on a **0**. The rule for 0 is **untested** and **not ruled out**.

---

### **Application Procedure**
1. **For g1**: 
   - Check the clicked cell's value.
   - If **1**, flip the **cell to the right** (if exists).
   - If **0**, flip the **cell itself** to **1**.
2. **For g2**: 
   - Check the clicked cell's value.
   - If **1**, flip the **cell itself** to **0** and the **cell to the right** (if exists).
   - If **0**, flip the **cell itself** to **1**.
3. **For g3**: 
   - Check the clicked cell's value.
   - If **1**, flip the **cell itself** to **0**.
   - If **0**, **no change** (assumed based on lack of evidence for alternative behavior).

**Note**: Rules apply **simultaneously** to all clicked cells using the **original board state**. Changes are **applied in parallel** and **do not trigger chained clicks**.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill for Instance P04

## Glyph g1
**Observations:**  
- Clicking g1 toggles the cell's state (0 ↔ 1) **regardless** of its initial value.  
- No neighboring cells are affected.  

**Evidence:**  
- Step 3: Clicking **I** (g1, initial value 1) → I toggles to 0.  
- Step 4: Clicking **G** (g1, initial value 0) → G toggles to 1.  
- Step 5: Clicking **D** (g1, initial value 1) → D toggles to 0.  

**Application:**  
When clicking a g1 cell, flip its value (0→1 or 1→0). Do not alter other cells.

---

## Glyph g2
**Observations:**  
- If the clicked g2 cell is **1**, it toggles itself and the **cell to its right**.  
- If the clicked g2 cell is **0**, it toggles only itself.  

**Evidence:**  
- Step 1: Clicking **B** (g2, initial value 1) → B toggles to 0, and **C** (right neighbor) toggles to 1.  
- Step 2: Clicking **F** (g2, initial value 0) → F toggles to 1 (no other changes).  

**Application:**  
When clicking a g2 cell:  
- If the cell is **1**, toggle itself and the cell to the right (clip at board boundaries).  
- If the cell is **0**, toggle only itself.  

---

## Glyph g3
**Observations:**  
- **No evidence** from this trajectory. No g3 cells were clicked.  

**Unresolved Cases:**  
- The rules for g3 are **untested** in this data. Possible behaviors include toggling itself, affecting neighbors, or conditional rules based on initial value.  

**Application:**  
- No rule can be inferred from this trajectory. Further observations are required.  

---

### Notes
- All changes are applied **simultaneously** using the **original board state** before the click.  
- Rules for g1 and g2 are consistent with the observed transitions.  
- This skill applies to **any board** with the same glyphs, assuming the rules are universal.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance P04

#### Glyph g1 (Buttons D, G, I)
**Evidence**:  
- Clicking D (g1) when it was `0` (before: `101010111`) toggled it to `1` (after: `101110111`).  
- No other g1 clicks observed in the trajectory.  

**Rule**:  
When a g1 cell is clicked, it toggles its own state (0 → 1 or 1 → 0). This is supported by the observed transition for D. No evidence contradicts this rule, but further testing is needed to confirm behavior when a g1 cell is `1` and clicked.

---

#### Glyph g2 (Buttons B, F, H)
**Evidence**:  
- Clicking B (g2) when it was `1` (before: `110011111`) toggled it to `0` (after: `101011111`).  
- Clicking F (g2) when it was `0` (before: `110010111`) toggled it to `1` (after: `110011111`).  
- Clicking F (g2) when it was `1` (before: `101011111`) toggled it to `0` (after: `101010111`).  

**Rule**:  
When a g2 cell is clicked, it toggles its own state (0 → 1 or 1 → 0). All observed transitions align with this rule. No neighboring cells were affected in any step, and no evidence contradicts this behavior.

---

#### Glyph g3 (Buttons A, C, E)
**Evidence**:  
- Clicking C (g3) when it was `1` (before: `101111111`) toggled it to `0` (after: `110111111`).  
- No other g3 clicks observed in the trajectory.  

**Rule**:  
When a g3 cell is clicked, it toggles its own state (0 → 1 or 1 → 0). This is supported by the observed transition for C. However, no evidence confirms behavior when a g3 cell is `0` and clicked. Alternative explanations (e.g., toggling only if the cell is `1`) cannot be ruled out with the current data.

---

#### Application Procedure  
For any board with glyphs g1, g2, or g3:  
1. Identify the clicked button’s glyph and its current state (0 or 1).  
2. Toggle the clicked cell’s state (0 → 1 or 1 → 0).  
3. Apply changes simultaneously using the original board state.  
4. Leave neighboring cells unchanged unless further evidence suggests otherwise.  

**Uncertainty**:  
- g3’s behavior when clicked on a `0` is untested.  
- No evidence of neighbor effects for any glyph in this trajectory.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance P04

#### **Glyph g1:**
- **Rule:** Clicking a g1 cell toggles its value. If the cell is **0**, it also toggles the **cell to the right** (if within bounds). If the cell is **1**, only itself is toggled.
- **Supporting Evidence:**
  - **Step 1 (H06):** Clicking D (g1, value 1) toggled D to 0 (no right neighbor change).
  - **Step 8 (H06):** Clicking D (g1, value 0) toggled D to 1 and E (right neighbor) to 1.
  - **Step 4 (H06):** Clicking I (g1, value 0) toggled I to 1 (no right neighbor).
- **Application:** When clicking a g1 cell, check its current value. If 0, toggle itself and the right neighbor (if exists). If 1, toggle only itself.

#### **Glyph g2:**
- **Rule:** Clicking a g2 cell toggles its value **and the cell to the right** (if within bounds), **regardless of its original value**.
- **Supporting Evidence:**
  - **Step 2 (H06):** Clicking F (g2, value 1) toggled F to 0 (no right neighbor).
  - **Step 3 (H06):** Clicking H (g2, value 0) toggled H to 1 and I (right neighbor) to 0.
  - **Step 5 (H06):** Clicking B (g2, value 1) toggled B to 0 and C (right neighbor) to 1.
- **Application:** When clicking a g2 cell, toggle itself and the right neighbor (if exists), irrespective of the cell’s original value.

#### **Glyph g3:**
- **Rule:** Clicking a g3 cell toggles its value. **Evidence is limited** (only one observed click).
- **Supporting Evidence:**
  - **Step 6 (H06):** Clicking A (g3, value 0) toggled A to 1 (no other changes observed).
- **Application:** Tentatively, clicking a g3 cell toggles itself. However, this rule is **unconfirmed** due to insufficient data (no observations of g3 cells with value 1).

---

### **Unresolved Cases:**
- **g3:** The rule is uncertain because only one click on a g3 cell (value 0) was observed. No data exists for g3 cells with value 1 or interactions with neighbors.
- **g1/g2 Boundary Behavior:** Rules apply at board boundaries (e.g., column 3 for g1/g2 has no right neighbor, so only the clicked cell is toggled).

### **Summary:**
- **g1:** Toggle itself (or itself + right neighbor if value is 0).
- **g2:** Toggle itself + right neighbor (always).
- **g3:** Tentative toggle of itself (requires further validation).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance P04

#### **Glyph g1 (buttons D, G, I)**
- **Rule**: Clicking a `g1` cell toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected.
- **Evidence**:
  - **Step 1**: Clicking D (g1, value 0) → D toggles to 1.
  - **Step 4**: Clicking D (g1, value 1) → D toggles to 0.
  - **Step 7**: Clicking I (g1, value 0) → I toggles to 1.
- **Application**: Clicking any `g1` cell inverts its value alone, regardless of its current state.

---

#### **Glyph g2 (buttons B, F, H)**
- **Rule**: Clicking a `g2` cell toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected.
- **Evidence**:
  - **Step 2**: Clicking H (g2, value 1) → H toggles to 0.
  - **Step 5**: Clicking F (g2, value 0) → F toggles to 1.
- **Application**: Clicking any `g2` cell inverts its value alone, regardless of its current state.

---

#### **Glyph g3 (buttons A, C, E)**
- **Rule**: 
  - If a `g3` cell is **0** when clicked, it toggles **itself** and the **cell to its left** (if within bounds).
  - If a `g3` cell is **1** when clicked, the effect is **untested** (no evidence in this trajectory).
- **Evidence**:
  - **Step 3**: Clicking A (g3, value 0) → A toggles to 1 (no left cell, so only A changes).
  - **Step 6**: Clicking E (g3, value 0) → E and D (left neighbor) toggle from 0 → 1.
- **Application**: 
  - Click a `g3` cell with value 0 to toggle itself and its left neighbor (if exists).
  - **Unresolved**: The effect of clicking a `g3` cell with value 1 is not observed in this trajectory.

---

### Notes
- **Boundary Handling**: When a `g3` cell is on the leftmost column (e.g., A), only itself is toggled.
- **No Chained Effects**: Changes are applied simultaneously and do not trigger additional clicks.
- **Uncertainty**: The rule for `g3` when its value is 1 is not confirmed by this trajectory. Alternative explanations (e.g., toggling itself and the right neighbor) remain possible.
</trajectory_skill>

<trajectory_skill id="H08">


# Transition Rules for Glyphs in Instance P04

## Glyph g1
**Rule:** Clicking a g1 cell toggles its own value (0→1 or 1→0). No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicked G (g1, value 0) → toggled G from 0→1.  
- **Step 3:** Clicked I (g1, value 1) → toggled I from 1→0.  
**Boundary Behavior:** No effect beyond the board (e.g., clicking a leftmost column g1 cell only toggles itself).  

## Glyph g2
**Rule:** Clicking a g2 cell toggles its own value and the value of the cell to its right. If the cell is in the rightmost column, only itself toggles.  
**Evidence:**  
- **Step 5:** Clicked B (g2, value 1) → toggled B (1→0) and C (1→0).  
**Unresolved Case:** No observed example of clicking a g2 cell with value 0.  

## Glyph g3
**Rule:** Clicking a g3 cell toggles its own value and the value of the cell to its left. If the cell is in the leftmost column, only itself toggles.  
**Evidence:**  
- **Step 2:** Clicked E (g3, value 1) → toggled E (1→0) and D (0→1).  
- **Step 4:** Clicked E (g3, value 0) → toggled E (0→1) and D (1→0).  
**Boundary Behavior:** Clicking a leftmost column g3 cell (e.g., D) would only toggle itself.  

## Application Procedure
To predict the board after a click:  
1. Identify the clicked cell's glyph and its value (0 or 1) before the click.  
2. Apply the glyph-specific rule:  
   - **g1:** Toggle only the clicked cell.  
   - **g2:** Toggle the clicked cell and the cell to its right (if within bounds).  
   - **g3:** Toggle the clicked cell and the cell to its left (if within bounds).  
3. Update all affected cells simultaneously using the original board state.  

**Uncertainty:** The g2 rule is untested for clicks on 0-valued cells. Other rules are supported by multiple observations.
</trajectory_skill>

<trajectory_skill id="H09">


# Provisional Skill for Instance P04

## Glyph g1  
**Observed Rule:**  
- Clicking a **0** cell with glyph `g1` toggles it to **1**.  
- **Evidence:**  
  - Trajectory H09, Step 1: Clicking `I` (g1, 0) → `I` becomes 1.  
  - Trajectory H09, Step 4: Clicking `G` (g1, 0) → `G` becomes 1.  
- **Untested Possibility:**  
  - Clicking a **1** cell with `g1` may toggle it to **0**, but this is not confirmed by observations.  

**Application:**  
When clicking a `g1` cell:  
- If the cell is **0**, toggle it to **1**.  
- If the cell is **1**, assume it toggles to **0** (untested).  

---

## Glyph g2  
**Observed Rule:**  
- Clicking a **1** cell with glyph `g2` toggles it to **0**.  
- **Evidence:**  
  - Trajectory H09, Step 2: Clicking `F` (g2, 1) → `F` becomes 0.  
  - Trajectory H09, Step 5: Clicking `B` (g2, 1) → `B` becomes 0.  
- **Untested Possibility:**  
  - Clicking a **0** cell with `g2` may have a different effect (e.g., toggle to 1 or affect neighbors), but this is not confirmed.  

**Application:**  
When clicking a `g2` cell:  
- If the cell is **1**, toggle it to **0**.  
- If the cell is **0**, behavior is unknown (untested).  

---

## Glyph g3  
**Observed Rule:**  
- Clicking a **0** cell with glyph `g3` toggles **itself** and its **immediate left neighbor** (if in bounds).  
- **Evidence:**  
  - Trajectory H09, Step 3: Clicking `C` (g3, 0) → `B` (left neighbor) and `C` toggle from 0→1.  
- **Untested Possibility:**  
  - Clicking a **1** cell with `g3` may have a different effect (e.g., toggle itself and right neighbor, or no change), but this is not confirmed.  

**Application:**  
When clicking a `g3` cell:  
- If the cell is **0**, toggle **itself** and the **cell to its left** (if within bounds).  
- If the cell is **1**, behavior is unknown (untested).  

---

## Summary  
- **Confirmed Rules:**  
  - `g1`: 0→1.  
  - `g2`: 1→0.  
  - `g3`: 0→toggle self and left neighbor.  
- **Unresolved Cases:**  
  - Effects of clicking **1** on `g1` or `g3`, and **0** on `g2`.  
- **Application Notes:**  
  - Changes apply simultaneously using the original board state.  
  - Boundary clipping applies (e.g., leftmost column has no left neighbor).  
  - Rules are glyph-specific and independent of goals or remaining clicks.  

This skill is provisional and based on the single trajectory H09. Further observations are needed to confirm rules for untested cases.
</trajectory_skill>

<trajectory_skill id="H10">


# Provisional Skill for Instance P04

## Glyph g1
**Observed Behavior:**  
- Clicking a g1 cell (e.g., I) when it is **0** flips the cell to **1**.  
- **No evidence** for behavior when a g1 cell is **1**.  

**Application Procedure:**  
- Clicking a g1 cell toggles its value. If the cell is **0**, it becomes **1**. The effect is **local** (only the clicked cell).  
- **Uncertainty:** The rule for g1 when the cell is **1** is untested. This may require further observations.

**Supporting Evidence:**  
- Trajectory H10, step 2: Clicking I (g1, value 0) → I changes from 0 → 1.

---

## Glyph g2
**Observed Behavior:**  
- Clicking a g2 cell (e.g., H) **always** flips the **clicked cell** and its **right neighbor** (if within bounds).  
- This applies regardless of the original value (0 or 1).  

**Application Procedure:**  
- When a g2 cell is clicked, toggle the cell and its **right neighbor** (if exists).  
- **Example:** Clicking H (g2) in column 2 toggles H and I (column 3).  

**Supporting Evidence:**  
- Trajectory H10, step 1: Clicking H (g2, value 1) → H and I (both 1 → 0).  
- Trajectory H10, step 4: Clicking H (g2, value 0) → H (0 → 1) and I (1 → 0).  

---

## Glyph g3
**Observed Behavior:**  
- Clicking a g3 cell **always** flips the **clicked cell** and its **left neighbor** (if within bounds).  
- This applies regardless of the original value (0 or 1).  

**Application Procedure:**  
- When a g3 cell is clicked, toggle the cell and its **left neighbor** (if exists).  
- **Example:** Clicking C (g3) in column 3 toggles B (column 2) and C. Clicking A (g3) in column 1 toggles only A (no left neighbor).  

**Supporting Evidence:**  
- Trajectory H10, step 3: Clicking C (g3, value 1) → B and C toggled (B: 0 → 1, C: 1 → 0).  
- Trajectory H10, step 5: Clicking A (g3, value 1) → A toggled (1 → 0).  
- Trajectory H10, step 6: Clicking E (g3, value 0) → D and E toggled (D: 1 → 0, E: 0 → 1).  

---

## Summary of Applicability
- **g1:** Rule applies to toggling the cell, but **untested** when the cell is 1.  
- **g2 and g3:** Rules are **confirmed** for both 0 and 1 values, with directional effects (right for g2, left for g3).  
- **Boundaries:** Changes are clipped at the board edges (e.g., no left neighbor for column 1, no right neighbor for column 3).  

**Unresolved Cases:**  
- g1 behavior when clicked on a 1.  
- No evidence for chained clicks or interactions between glyphs.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill for Instance P04

## Glyph g3 (Left Neighbor Flip)
**Rule**: Clicking a cell with glyph g3 flips the cell and its immediate left neighbor (same row, column-1). If the cell is in column 1 (no left neighbor), only the cell is flipped.

**Evidence**:
- **Step 1**: Clicking C (g3, value 0) flipped B (left neighbor) and C. Initial: `110111101` → After: `101111101`.
- **Step 2**: Clicking A (g3, value 1) flipped A (no left neighbor). Initial: `101111101` → After: `001111101`.
- **Step 3**: Clicking E (g3, value 1) flipped D (left neighbor) and E. Initial: `001111101` → After: `001001101`.

**Application**:
- For any g3 cell, flip itself and the cell to its immediate left (if within bounds). Apply changes simultaneously based on the original board state.

---

## Glyph g2 (Right Neighbor Flip)
**Rule**: Clicking a cell with glyph g2 flips the cell and its immediate right neighbor (same row, column+1). If the cell is in column 3 (no right neighbor), only the cell is flipped.

**Evidence**:
- **Step 4**: Clicking H (g2, value 0) flipped H and I (right neighbor). Initial: `001001101` → After: `001001110`.

**Application**:
- For any g2 cell, flip itself and the cell to its immediate right (if within bounds). Apply changes simultaneously based on the original board state.

**Uncertainty**:
- Only one observed example for g2. The rule is tentative and requires further validation.

---

## Glyph g1 (Self-Flip)
**Rule**: Clicking a cell with glyph g1 flips the cell itself.

**Evidence**:
- **Step 5**: Clicking I (g1, value 0) flipped I. Initial: `001001110` → After: `001001111`.

**Application**:
- For any g1 cell, flip the cell itself. Apply changes simultaneously based on the original board state.

**Uncertainty**:
- Only one observed example for g1. The rule is tentative and requires further validation.

---

## Summary
- **g3**: Confirmed rule based on multiple observations (left neighbor flip).
- **g2**: Tentative rule (right neighbor flip) based on one observation.
- **g1**: Tentative rule (self-flip) based on one observation.

**Unresolved Cases**:
- g2 and g1 rules require additional observations to confirm consistency across different cell values (0 vs. 1) and positions (e.g., edge cases).
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P04

#### **g1 (Glyph Transition Rule)**
- **Rule**: Clicking a `g1` cell toggles its own state (0 ↔ 1), regardless of its current value.
- **Evidence**:
  - **Step 1**: Clicking `I` (g1, value 1) changed it to 0.
  - **Step 2**: Clicking `G` (g1, value 0) changed it to 1.
  - **Step 3**: Clicking `I` (g1, value 0) changed it to 1.
- **Application**: Toggle the clicked cell's state. Boundary clipping applies if the cell is on an edge (no effect on non-existent neighbors).

#### **g2 (Glyph Transition Rule)**
- **Rule**: Clicking a `g2` cell **when it is 0** toggles itself and its **right neighbor**. The effect is applied **simultaneously** using the original board state.
- **Evidence**:
  - **Step 5**: Clicking `H` (g2, value 0) toggled `H` (0 → 1) and its right neighbor `I` (1 → 0).
- **Unresolved**: No evidence for `g2` clicked on 1. The rule may differ for 1s, but this remains untested.

#### **g3 (Glyph Transition Rule)**
- **Rule**: Clicking a `g3` cell **when it is 1** toggles itself and its **left neighbor**. The effect is applied **simultaneously** using the original board state.
- **Evidence**:
  - **Step 4**: Clicking `C` (g3, value 1) toggled `C` (1 → 0) and its left neighbor `B` (0 → 1).
- **Unresolved**: No evidence for `g3` clicked on 0. The rule may differ for 0s, but this remains untested.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph and its pre-click value (0 or 1)**.
2. **Apply the corresponding rule**:
   - **g1**: Toggle the clicked cell (no neighbor changes).
   - **g2**: If the cell is 0, toggle itself and the right neighbor (if within bounds).
   - **g3**: If the cell is 1, toggle itself and the left neighbor (if within bounds).
3. **Clip changes at board boundaries** (ignore out-of-bounds neighbors).
4. **Update the board state simultaneously** using the original pre-click values. Do not trigger chained clicks.

---

### **Limitations**
- **g2 and g3** rules are only confirmed for specific pre-click states (0 for g2, 1 for g3). Their behavior for unobserved states (g2 on 1, g3 on 0) is unknown and requires further testing.
- **g1** is fully determined by the evidence.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State Transition Rules for Glyphs g1, g2, and g3

#### **g1: Toggle the clicked cell**
- **Evidence**: 
  - Clicking G (g1, 0) in trajectory H13 step 3 toggled G from 0 to 1.
  - Clicking I (g1, 1) in trajectory H13 step 7 toggled I from 1 to 0.
- **Application**: When a cell with glyph g1 is clicked, its value is toggled (0→1 or 1→0). No neighboring cells are affected.

#### **g2: Toggle the clicked cell**
- **Evidence**: 
  - Clicking F (g2, 1) in trajectory H13 step 2 toggled F from 1 to 0.
  - Clicking F (g2, 0) in trajectory H13 step 6 toggled F from 0 to 1.
- **Application**: When a cell with glyph g2 is clicked, its value is toggled (0→1 or 1→0). No neighboring cells are affected.

#### **g3: Toggle the clicked cell and the cell to its left (if within bounds)**
- **Evidence**: 
  - Clicking E (g3, 1) in trajectory H13 step 1 toggled E (1→0) and D (1→0).
  - Clicking C (g3, 0) in trajectory H13 step 5 toggled C (0→1) and B (0→1).
  - **Uncertainty**: Clicking A (g3, 1) in trajectory H13 step 4 had no effect, conflicting with the pattern. This may indicate an edge case or an unobserved rule variation.
- **Application**: When a cell with glyph g3 is clicked:
  - If the cell is **1**, toggle itself and the cell to its left (if it exists).
  - If the cell is **0**, toggle itself and the cell to its left (if it exists).
  - **Unresolved**: The failure to toggle A (g3, 1) in step 4 suggests an untested edge case (leftmost column) or a potential error in the observed trajectory.

---

### Summary of Rules
- **g1** and **g2** always toggle the clicked cell independently.
- **g3** toggles the clicked cell and its immediate left neighbor, but the behavior at board boundaries (e.g., leftmost column) remains unconfirmed. The observed inconsistency with A (g3, 1) in trajectory H13 step 4 highlights this uncertainty.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P04

#### Glyph g1
**Rule:**  
When a cell with glyph **g1** is clicked and its value is **1**, it toggles **only itself** to **0**.  
- **Evidence:**  
  - Step 4: Clicking **D** (g1, value 1) changed D from 1 to 0, with no changes to neighbors (A, E, G).  
  - Step 6: Clicking **I** (g1, value 1) changed I from 1 to 0, with no changes to neighbors (F, H).  
- **Unresolved Cases:**  
  - No observations where a **g1** cell with value **0** is clicked. The rule for **0** remains untested.

#### Glyph g2
**Rule:**  
- If a **g2** cell is clicked and its value is **0**, it toggles **itself and its right neighbor** (if within bounds).  
- If a **g2** cell is clicked and its value is **1**, it toggles **only itself** to **0**.  
- **Evidence:**  
  - Step 1: Clicking **F** (g2, value 0) toggled F from 0 to 1 (no right neighbor exists).  
  - Step 2: Clicking **B** (g2, value 0) toggled B from 0 to 1 and its right neighbor **C** from 0 to 1.  
  - Step 3: Clicking **F** (g2, value 1) toggled F from 1 to 0 (no changes to neighbors).  
  - Step 7: Clicking **F** (g2, value 0) toggled F from 0 to 1 (no right neighbor).  
- **Unresolved Cases:**  
  - No observations where a **g2** cell with value **0** is clicked in a position with no right neighbor (e.g., column 3). The rule for such cases is untested.

#### Glyph g3
**Rule:**  
When a cell with glyph **g3** is clicked and its value is **1**, it toggles **only itself** to **0**.  
- **Evidence:**  
  - Step 5: Clicking **E** (g3, value 1) toggled E from 1 to 0, with no changes to neighbors (B, D, F, H).  
- **Unresolved Cases:**  
  - No observations where a **g3** cell with value **0** is clicked. The rule for **0** remains untested.

---

### Application Procedure
1. **Identify the clicked cell's glyph and value** (0 or 1) from the current board state.  
2. **Apply the glyph-specific rule:**  
   - **g1:** Toggle the cell itself if it is **1**.  
   - **g2:** Toggle the cell and its right neighbor if it is **0**; toggle only the cell if it is **1**.  
   - **g3:** Toggle the cell itself if it is **1**.  
3. **Clip changes at board boundaries** (e.g., ignore right neighbor for column 3).  
4. **Update the board state simultaneously** using the original values before any clicks.  

**Note:** Rules for **g1** and **g3** when clicked on **0** are untested and require further observations.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P04: Glyph Transition Rules

## Glyph g1
**Rule:** Clicking a `g1` cell toggles its own state (0 ↔ 1).  
**Evidence:**  
- Clicking **G** (g1, 1 → 0) in step 1 and **D** (g1, 1 → 0) in step 4 toggled the cell itself.  
- Clicking **G** (g1, 0 → 1) in step 6 toggled the cell from 0 to 1.  
**Application:** When a `g1` cell is clicked, its value flips regardless of its original state. No neighboring cells are affected.

---

## Glyph g2
**Rule:** Clicking a `g2` cell toggles its own state **only if it was 1** before the click. The effect of clicking a `g2` cell with value 0 is untested.  
**Evidence:**  
- Clicking **F** (g2, 1 → 0) in step 3 and **H** (g2, 1 → 0) in step 7 toggled the cell itself.  
**Application:** If a `g2` cell is 1, clicking it toggles it to 0. If it is 0, the behavior is unknown and requires further testing.

---

## Glyph g3
**Rule:** Clicking a `g3` cell toggles its **left neighbor** (if it exists) **only if the clicked cell was 1** before the click. The effect of clicking a `g3` cell with value 0 is untested.  
**Evidence:**  
- Clicking **C** (g3, 1 → 0) in step 5 toggled its left neighbor **B** (0 → 1).  
**Application:** If a `g3` cell is 1, clicking it toggles the left neighbor (if within bounds). If the cell is 0, the behavior is unknown. No other cells are affected.

---

### Notes on Uncertainty
- **g2** and **g3** rules for 0-values are untested in this trajectory.  
- **g3**'s rule applies only to the left neighbor; boundary clipping ensures no out-of-bounds changes.  
- Rules are derived from observed transitions and apply to other boards unless contradicted by new data.
</trajectory_skill>

<trajectory_skill id="H16">


# Provisional Skill for Instance P04

## Glyph g1
**Observations**:  
- Clicking button **I** (g1) when it was `0` flipped it to `1` (Trajectory H16, Step 1).  
- Clicking button **G** (g1) when it was `0` flipped it to `1` (Trajectory H16, Step 3).  

**Rule**:  
When a cell with glyph **g1** is clicked:  
- If the cell was `0` before the click, it flips to `1`.  
- No other cells are affected.  

**Application**:  
- Identify the clicked cell (must be g1).  
- If its value was `0`, flip it to `1`.  
- Ignore all other cells.  

**Unresolved Cases**:  
No evidence for clicking a g1 cell with value `1`.  

---

## Glyph g2  
**Observations**:  
- Clicking button **B** (g2) when it was `1` flipped it to `0` and its right neighbor **C** to `1` (Trajectory H16, Step 2).  
- Clicking button **F** (g2) when it was `0` flipped it to `1` (Trajectory H16, Step 4).  

**Rule**:  
When a cell with glyph **g2** is clicked:  
- If the cell was `1` before the click:  
  - Flip the cell to `0`.  
  - Flip its **right neighbor** (if within bounds) to `1`.  
- If the cell was `0` before the click:  
  - Flip the cell to `1`.  
  - No other cells are affected.  

**Application**:  
- Identify the clicked cell (must be g2).  
- If its value was `1`:  
  - Flip it to `0`.  
  - Flip the cell to its right (if it exists) to `1`.  
- If its value was `0`:  
  - Flip it to `1`.  

**Unresolved Cases**:  
- No evidence for clicking a g2 cell with value `1` at the rightmost column (e.g., column 3).  

---

## Glyph g3  
**Observations**:  
- No clicks on cells with glyph **g3** (buttons A, C, E) in the provided trajectory.  

**Rule**:  
**Unknown**. No observations to infer behavior.  

**Application**:  
- Cannot be determined from this trajectory.  

**Unresolved Cases**:  
- All possible scenarios (clicking g3 cells with values `0` or `1`) are untested.  

---

### Notes  
- Rules are based on the single trajectory H16.  
- **g3** remains undetermined due to lack of interaction data.  
- Rules apply **only to the original board state** before the click, with simultaneous updates.  
- Boundary clipping is enforced (e.g., no out-of-bounds neighbor updates).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P04

#### **g1 Transition Rule**
- **Evidence**: 
  - Clicking **D (g1)** when it was `0` (step 3) changed it to `1`. 
  - Clicking **D (g1)** again when it was `1` (step 5) changed it to `0`. 
  - Clicking **D (g1)** when it was `0` (step 7) changed it to `1`. 
- **Rule**: Clicking a **g1** cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected. 
- **Application**: When a **g1** cell is clicked, its value is flipped. This applies regardless of its original state (0 or 1). 

#### **g2 Transition Rule**
- **Evidence**: 
  - Clicking **F (g2)** when it was `0` (step 2) changed it to `1`. 
  - Clicking **H (g2)** when it was `1` (step 4) changed it to `0`. 
- **Rule**: Clicking a **g2** cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected. 
- **Application**: When a **g2** cell is clicked, its value is flipped. This applies regardless of its original state (0 or 1). 

#### **g3 Transition Rule**
- **Evidence**: 
  - Clicking **C (g3)** when it was `0` (step 1) changed it to `1`. 
  - Clicking **A (g3)** when it was `0` (step 6) changed it to `1`. 
- **Rule**: Clicking a **g3** cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected. 
- **Application**: When a **g3** cell is clicked, its value is flipped. This applies regardless of its original state (0 or 1). 

---

### **Unresolved Cases and Uncertainty**
- **Neighbor Effects**: The observed transitions in all steps only show the clicked cell changing. The problem states that clicking a 0 can affect neighbors differently from clicking a 1, but no neighbor changes are visible in the trajectory. This may be due to boundary clipping or the specific board configuration. **No evidence supports or rules out neighbor effects** for any glyph in this trajectory.
- **Glyph-Specific Rules**: All glyphs appear to follow the same rule (toggle the cell's value). However, the problem specifies that glyphs have distinct rules. This discrepancy may be due to **limited data** (only one trajectory is available), which cannot distinguish between glyphs. **Alternative explanations** (e.g., glyphs being labels without functional differences) cannot be ruled out.

---

### **Summary**
- **All glyphs (g1, g2, g3)**: Clicking a cell toggles its value (0 ↔ 1). 
- **No evidence** of neighbor effects or glyph-specific differences in this trajectory. 
- **Predictive Application**: To simulate a click on a new board, flip the value of the clicked cell (regardless of glyph or original state). Neighboring cells remain unchanged.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P04

## Glyph g1 (Buttons D, G, I)
**Rule**: Clicking a g1 cell toggles its value (0 ↔ 1) **only itself**, regardless of its current state. No adjacent cells are affected.

**Evidence**:
- **Step 3**: Clicking G (g1, value=1) toggled G from 1 → 0.
- **Step 5**: Clicking D (g1, value=0) toggled D from 0 → 1.

**Application**:
- When clicking a g1 cell, flip its value. No other cells change.

---

## Glyph g2 (Buttons B, F, H)
**Rule**: Clicking a g2 cell toggles its value **and the cell to its right** if the cell exists. This applies **only when the clicked cell is 0**. If the cell is 1, the behavior is untested.

**Evidence**:
- **Step 2**: Clicking H (g2, value=0) toggled H (0 → 1) and I (1 → 0).

**Unresolved**:
- No observations of clicking g2 on a 1. The rule for g2 on 1 is unknown.

**Application**:
- If the clicked g2 cell is 0, toggle itself and the cell to the right (if within bounds). If the cell is 1, behavior is undefined by this data.

---

## Glyph g3 (Buttons A, C, E)
**Rule**: Clicking a g3 cell toggles its value **and the cell to its left** if the cell exists. This applies **only when the clicked cell is 0**. If the clicked cell is 1, only itself is toggled.

**Evidence**:
- **Step 1**: Clicking E (g3, value=0) toggled E (0 → 1) and D (1 → 0).
- **Step 4**: Clicking A (g3, value=1) toggled A (1 → 0), with no other changes (no cell to the left of A).

**Application**:
- If the clicked g3 cell is 0, toggle itself and the cell to the left (if within bounds).
- If the clicked g3 cell is 1, toggle only itself.

---

## Summary of Unresolved Cases
- **g2 on 1**: No observed data; behavior is unknown.
- **g3 on 1**: Confirmed to toggle only itself.
- **g1 on any value**: Confirmed to toggle only itself.
</trajectory_skill>

<trajectory_skill id="H19">


# Provisional Skill for Instance P04

## Glyph g1 (button G, I)
**Observed Rule:**  
When a **g1** cell is **1** before the click, it **flips to 0**.  
- **Evidence:**  
  - Trajectory H19: Clicking **I** (g1, value 1) changed it to 0. No other changes occurred.  
- **Unresolved Cases:**  
  - No observations for **g1** when clicked on **0**.  
  - No evidence for **g1** affecting neighboring cells.  

**Application:**  
- Clicking a **g1** cell with value **1** flips only that cell to **0**.  
- If the cell is **0**, the rule is **unknown**.  

---

## Glyph g2 (button B, H, F)
**Observed Rule:**  
When a **g2** cell is **1** before the click, it **flips to 0**, and its **left and right neighbors** also flip.  
- **Evidence:**  
  - Trajectory H19: Clicking **B** (g2, value 1) flipped **A** (from 1→1?), **B** (1→0), and **C** (1→0). Wait, initial state after step 1 was A=1, B=1, C=1. After clicking B, A=1, B=0, C=0. So A remained 1, but B and C flipped. This suggests only B and C changed. However, the left neighbor of B is A (row 1, column 1), and the right neighbor is C (row 1, column 3). So the rule appears to flip **self and adjacent left/right**.  
- **Unresolved Cases:**  
  - No observations for **g2** when clicked on **0**.  

**Application:**  
- Clicking a **g2** cell with value **1** flips **itself and its left/right neighbors**.  
- If the cell is **0**, the rule is **unknown**.  

---

## Glyph g3 (button A, C, E)
**Observed Rule:**  
When a **g3** cell is **0** before the click, it **flips to 1**, and its **left neighbor** also flips.  
- **Evidence:**  
  - Trajectory H19:  
    - Clicking **C** (g3, 0) flipped **B** (0→1) and **C** (0→1).  
    - Clicking **E** (g3, 0) flipped **D** (0→1) and **E** (0→1).  
- **Unresolved Cases:**  
  - No observations for **g3** when clicked on **1**.  

**Application:**  
- Clicking a **g3** cell with value **0** flips **itself and its left neighbor**.  
- If the cell is **1**, the rule is **unknown**.  

---

## Summary of Uncertainty  
- **g1** and **g2** rules are **only validated for value 1**; their behavior for **0** is **untested**.  
- **g3** rules are **only validated for value 0**; its behavior for **1** is **untested**.  
- All rules apply **only to the original board layout**; generalization to other boards is **hypothesized** but not confirmed.  
- **No evidence** of chained reactions or boundary clipping effects in this trajectory.  

**Note:** This skill is derived from **Trajectory H19** and assumes the observed behavior is consistent across all boards. Further testing is required to confirm rules for unobserved states.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance P04

#### Glyph g1
**Observations**:  
- Clicking **D** (g1, 0) toggles it to 1.  
- Clicking **I** (g1, 1) toggles it to 0.  
- Clicking **D** (g1, 0) again toggles it to 1.  

**Rule**:  
When a **g1** cell is clicked, it **toggles itself** (0 → 1 or 1 → 0), regardless of its current value. Neighboring cells are unaffected.  

**Supporting Evidence**:  
- Trajectory H20, steps 1 and 5: Clicking g1 cells (D and I) toggled only the clicked cell.  
- No evidence of neighbor effects for g1 in this trajectory.  

---

#### Glyph g2
**Observations**:  
- Clicking **F** (g2, 1) toggles it to 0.  
- Clicking **B** (g2, 0) toggles itself (B) and the cell to the right (C).  
- Clicking **F** (g2, 0) toggles only itself (no right neighbor exists).  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell is **1**, it **toggles itself**.  
- If the cell is **0**, it **toggles itself and the cell to the right** (if within board boundaries).  

**Supporting Evidence**:  
- Trajectory H20, steps 2, 6, and 7:  
  - Clicking **F** (g2, 1) toggled only F.  
  - Clicking **B** (g2, 0) toggled B and C.  
  - Clicking **F** (g2, 0) toggled only F (right boundary).  

---

#### Glyph g3
**Observations**:  
- Clicking **E** (g3, 1) changes the entire row 2 to 0s (D, E, F).  

**Rule**:  
When a **g3** cell is clicked:  
- If the cell is **1**, **all cells in the same row are set to 0**.  
- If the cell is **0**, the rule is **untested** (no evidence in this trajectory).  

**Supporting Evidence**:  
- Trajectory H20, step 3: Clicking **E** (g3, 1) set row 2 to 0s.  
- No data for g3 when it is 0.  

---

### Application Procedure  
To apply the rules:  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) before the click.  
3. **Apply the rule** for the glyph and value:  
   - **g1**: Toggle the clicked cell.  
   - **g2**: Toggle the clicked cell and its right neighbor (if within bounds).  
   - **g3**: If the cell is 1, set all cells in the same row to 0.  

**Uncertainty**:  
- The rule for **g3 when it is 0** is **untested** in this trajectory.  
- The rule for **g3 when it is 1** is inferred from a single step, so it may not generalize to all cases.  

**Trajectory IDs**:  
- **H20**: Steps 1–7 provide evidence for all three glyphs.
</trajectory_skill>