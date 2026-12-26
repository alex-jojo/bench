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

<trajectory_skill id="H02">


### Skill for Instance P10

#### **Glyph g1**
- **Rule**: Clicking a g1 cell flips its value **only**. No effect on neighbors.
- **Evidence**:
  - **Trajectory H02 Step 1**: Clicking H (g1, value 1) flipped it to 0. No other changes.
  - **Trajectory H02 Step 2**: Clicking B (g1, value 0) flipped it to 1. No other changes.
- **Application**: When a g1 cell is clicked, toggle its value (0→1 or 1→0). Neighbors remain unchanged.

#### **Glyph g2**
- **Rule**: Clicking a g2 cell:
  - If the cell is **1**, flip itself **and its right neighbor** (if within bounds).
  - If the cell is **0**, flip only the cell itself.
- **Evidence**:
  - **Trajectory H02 Step 3**: Clicking E (g2, value 1) flipped E (1→0) and its right neighbor F (0→1).
  - **Trajectory H02 Step 5**: Clicking G (g2, value 0) flipped G (0→1). No other changes.
- **Application**: When a g2 cell is clicked:
  - If the cell is 1, flip it and its right neighbor (if exists).
  - If the cell is 0, flip only the cell itself.

#### **Glyph g3**
- **Rule**: Clicking a g3 cell:
  - If the cell is **1**, flip itself **and its left neighbor** (if within bounds).
  - If the cell is **0**, flip only the cell itself.
- **Evidence**:
  - **Trajectory H02 Step 4**: Clicking A (g3, value 1) flipped A (1→0). No left neighbor exists, so no other changes.
  - **Trajectory H02 Step 6**: Clicking C (g3, value 1) flipped C (1→0) and its left neighbor B (1→0).
- **Application**: When a g3 cell is clicked:
  - If the cell is 1, flip it and its left neighbor (if exists).
  - If the cell is 0, flip only the cell itself.

#### **Unresolved Cases**
- **g3 with left neighbor 0**: The rule assumes flipping the left neighbor when the cell is 1, but this scenario is untested in the provided trajectory.
- **g2 with right neighbor at boundary**: The rule applies to right neighbors, but boundary clipping is not explicitly tested (e.g., clicking the rightmost cell in a row). The data supports the rule, but edge cases remain unverified.

This skill is derived from the observed transitions in trajectory H02 and applies to the same rules across all boards.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance P10

#### **g1 Rule**
- **Observation**: Clicking a `g1` cell toggles its value (0 → 1 or 1 → 0) regardless of its original value.  
  - **Evidence**:  
    - **Step 1**: Clicking `H` (g1, 0) → toggled to 1.  
    - **Step 3**: Clicking `D` (g1, 0) → toggled to 1.  
    - **Step 5**: Clicking `B` (g1, 1) → toggled to 0.  
  - **Application**: When a `g1` cell is clicked, flip its value. No neighbors are affected.  

---

#### **g2 Rule**
- **Observation**: Clicking a `g2` cell toggles its value (0 → 1 or 1 → 0) regardless of its original value.  
  - **Evidence**:  
    - **Step 2**: Clicking `G` (g2, 0) → toggled to 1.  
    - **Step 7**: Clicking `G` (g2, 1) → toggled to 0.  
  - **Application**: When a `g2` cell is clicked, flip its value. No neighbors are affected.  

---

#### **g3 Rule**
- **Observation**: Clicking a `g3` cell when its value is **0** toggles itself and its **left neighbor**. The effect when the cell is **1** is **unobserved**.  
  - **Evidence**:  
    - **Step 4**: Clicking `C` (g3, 0) → toggled `C` (0 → 1) and its left neighbor `B` (0 → 1).  
    - **Step 6**: Clicking `I` (g3, 0) → toggled `I` (0 → 1) and its left neighbor `H` (0 → 1).  
  - **Application**:  
    - If the clicked `g3` cell is **0**, flip it and its **left neighbor** (if within bounds).  
    - If the clicked `g3` cell is **1**, **no evidence** exists to define the behavior.  

---

### **Unresolved Cases**
- **g3 when clicked on 1**: No trajectory data exists to infer the effect.  
- **Boundary cases for g3**: The rule assumes left neighbors exist; clipping at boundaries is enforced (e.g., clicking `A` would only affect itself, not a nonexistent left neighbor).  

### **Predictive Use**
To apply this skill to a new board:  
1. Identify the glyph of the clicked cell.  
2. If the glyph is `g1` or `g2`, toggle the cell’s value.  
3. If the glyph is `g3` and the cell’s value is `0`, toggle it and its left neighbor (if valid).  
4. Ignore chained effects and apply changes simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill for Instance P10

## Glyph g1
**Evidence**:  
- Clicking **B** (g1, value 0) flipped **B** to 1 (Trajectory H04, step 4).  
- Clicking **D** (g1, value 0) flipped **D** to 1 (Trajectory H04, step 3).  

**Rule**:  
When a **g1** cell is clicked and its original value is **0**, it flips itself.  
**Uncertainty**: No observations exist for g1 cells clicked when their original value is **1**.

**Application**:  
If a g1 cell is clicked and its value is 0, flip it. If its value is 1, the effect is unknown.

---

## Glyph g2
**Evidence**:  
- Clicking **G** (g2, value 0) flipped **G** to 1 and its right neighbor **H** to 0 (Trajectory H04, step 2).  

**Rule**:  
When a **g2** cell is clicked and its original value is **0**, it flips itself and its right neighbor.  
**Uncertainty**: No observations exist for g2 cells clicked when their original value is **1**.

**Application**:  
If a g2 cell is clicked and its value is 0, flip it and its right neighbor (if in bounds). If its value is 1, the effect is unknown.

---

## Glyph g3
**Evidence**:  
- Clicking **A** (g3, value 1) flipped **A** to 0 (Trajectory H04, step 1).  
- Clicking **C** (g3, value 0) flipped **C** to 1 (Trajectory H04, step 5).  

**Rule**:  
When a **g3** cell is clicked, it always flips itself, regardless of its original value.  

**Application**:  
If a g3 cell is clicked, flip it. No neighbors are affected.

---

## Summary
- **g1**: Flips self only if original value is 0.  
- **g2**: Flips self and right neighbor if original value is 0.  
- **g3**: Flips self unconditionally.  
- **Unresolved Cases**: g1 and g2 rules when clicked as 1 are not determined by the given data.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Instance P10: Glyph Transition Rules

## Glyph g1
**Rule**: Clicking a g1 cell flips the clicked cell itself, regardless of its original value (0 or 1). No neighboring cells are affected.

**Evidence**:
- **Step 1**: Clicking D (g1, value 1) flips D from 1 → 0. No other changes.
- **Step 3**: Clicking B (g1, value 1) flips B from 1 → 0. No other changes.
- **Step 8**: Clicking H (g1, value 0) flips H from 0 → 1. No other changes.

**Application Procedure**: When a g1 cell is clicked, simply flip its value (0 ↔ 1) and leave all other cells unchanged.

---

## Glyph g2
**Rule**: Clicking a g2 cell flips the clicked cell itself, regardless of its original value (0 or 1). No neighboring cells are affected.

**Evidence**:
- **Step 4**: Clicking F (g2, value 1) flips F from 1 → 0. No other changes.
- **Step 7**: Clicking E (g2, value 0) flips E from 0 → 1. No other changes.

**Application Procedure**: When a g2 cell is clicked, simply flip its value (0 ↔ 1) and leave all other cells unchanged.

---

## Glyph g3
**Rule**: 
- If the clicked g3 cell is **0**, flip the clicked cell and its **left neighbor**.
- If the clicked g3 cell is **1**, flip only the clicked cell.

**Evidence**:
- **Step 2**: Clicking A (g3, value 1) flips A from 1 → 0. No other changes.
- **Step 5**: Clicking C (g3, value 1) flips C from 1 → 0. No other changes.
- **Step 6**: Clicking C (g3, value 0) flips C from 0 → 1 and its left neighbor B from 0 → 1.

**Application Procedure**:
1. Check the value of the clicked g3 cell.
2. If the value is **0**, flip the clicked cell and its **left neighbor** (clip at board boundaries if needed).
3. If the value is **1**, flip only the clicked cell.

---

## Unresolved Cases
- **g1 and g2**: The evidence only includes cases where clicking these glyphs flips the clicked cell. No observations test whether clicking them affects neighbors, but the rules are supported by all available data.
- **g3**: The rule for clicking a 0 is supported by one case (step 6), but no other instances of g3 being clicked on 0 are observed. The rule for 1 is supported by two cases. Further data would be needed to confirm the rule for g3 when clicked on 0 in different contexts.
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

<trajectory_skill id="H07">


### Skill for Instance P10

#### **Glyph g1 Rules**  
**Evidence**:  
- Clicking **g1** (e.g., button B in step H07-1, original value 0) flips **only the clicked cell**.  
- Clicking **g1** (e.g., button H in step H07-4, original value 1) flips **only the clicked cell**.  

**Rule**:  
When a **g1** cell is clicked, **flip the clicked cell only**, regardless of its original value (0 or 1).  

---

#### **Glyph g2 Rules**  
**Evidence**:  
- Clicking **g2** (e.g., button G in step H07-2, original value 1) flips **only the clicked cell**.  
- No observed clicks on **g2** cells with original value 0.  

**Rule**:  
When a **g2** cell is clicked, **flip the clicked cell only**. This rule is inferred from observed steps where **g2** was clicked on 1. The effect for **g2** when clicked on 0 is **untested** and **unknown**.  

---

#### **Glyph g3 Rules**  
**Evidence**:  
- Clicking **g3** (e.g., button C in step H07-3, original value 1) flips **the clicked cell and its left neighbor** (if within bounds).  
- Clicking **g3** (e.g., button C in step H07-7, original value 0) flips **the clicked cell and its left neighbor** (if within bounds).  
- Clicking **g3** (e.g., button A in step H07-6, original value 1) flips **only the clicked cell** (no left neighbor exists).  

**Rule**:  
When a **g3** cell is clicked, **flip the clicked cell and its left neighbor** (if the left neighbor exists). This rule applies **regardless of the clicked cell's original value (0 or 1)**.  

---

#### **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Determine the original value** of the clicked cell (0 or 1) from the pre-click state.  
3. **Apply the glyph-specific rule**:  
   - **g1**: Flip **only the clicked cell**.  
   - **g2**: Flip **only the clicked cell** (note: untested for original value 0).  
   - **g3**: Flip **the clicked cell and its left neighbor** (if within bounds).  
4. **Use the original board state** for all neighbor checks and updates.  
5. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).  

---

#### **Unresolved Cases**  
- **g2**: The effect of clicking a **g2** cell with original value 0 is **not observed** in the provided trajectory.  
- **g3**: The rule is consistent across observed cases, but further testing is needed to confirm it applies universally (e.g., other neighbors or edge cases).  

**Trajectory IDs Cited**: H07 (steps 1–8).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P10

#### Glyph g1
**Observations**:  
- Clicking g1 (e.g., button B, D) flips the clicked cell **only**, regardless of its original value (0 or 1).  
- Example: In trajectory H08, clicking B (g1, value 1) flipped it to 0; clicking B again (value 0) flipped it back to 1.  

**Rule**:  
When a g1 cell is clicked, it flips its **own value** (0→1 or 1→0). No neighbors are affected.  

**Application**:  
- For any g1 cell, clicking it toggles its state.  

---

#### Glyph g2
**Observations**:  
- Only one observed case: clicking F (g2, value 0) flipped it to 1.  
- No other transitions for g2 (e.g., clicking E or G) are recorded.  

**Rule**:  
When a g2 cell is clicked, it flips its **own value** (0→1 or 1→0). However, this rule is **not fully confirmed** due to limited data.  

**Application**:  
- For any g2 cell, clicking it toggles its state. This is inferred from the single observed case, but further evidence is needed to confirm.  

---

#### Glyph g3
**Observations**:  
- Clicking g3 (e.g., C or I) has **two distinct effects** depending on its original value:  
  1. If the clicked cell is **0**, it flips **itself and its left neighbor** (e.g., clicking C (0) flipped C and B).  
  2. If the clicked cell is **1**, it flips **only itself** (e.g., clicking I (1) flipped I only).  

**Rule**:  
When a g3 cell is clicked:  
- If its original value is **0**, flip the **clicked cell and its left neighbor** (if within bounds).  
- If its original value is **1**, flip **only the clicked cell**.  

**Application**:  
- For any g3 cell:  
  - Check its original value before clicking.  
  - If 0: flip self and left neighbor (if exists).  
  - If 1: flip self only.  

---

### Summary of Uncertainties  
- **g2**: The rule for g2 is inferred from a single observation (clicking F, value 0). No data exists for g2 when clicked on 1.  
- **g3**: The rule is supported by two observations (C and I), but further testing at board edges (e.g., clicking g3 in column 1) would confirm boundary behavior.  

**Trajectory Cited**: H08 (steps 1, 3, 5).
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

<trajectory_skill id="H10">


### Skill for Instance P10

#### Glyph g1
**Evidence**:  
- **Trajectory H10, Step 3**: Clicking **B (g1)** (value 1) flipped it to 0. No neighbors changed.  
- **Trajectory H10, Step 4**: Clicking **H (g1)** (value 0) flipped it to 1. No neighbors changed.  

**Rule**:  
Clicking a **g1** cell **flips its value (0 ↔ 1)** regardless of its original state. No neighbors are affected.  

**Application**:  
When a **g1** cell is clicked, invert its value. Do not modify adjacent cells.  

---

#### Glyph g2
**Evidence**:  
- **Trajectory H10, Step 1**: Clicking **F (g2)** (value 1) flipped it to 0. No neighbors changed.  

**Rule**:  
Clicking a **g2** cell **flips its value (0 ↔ 1)** regardless of its original state. No neighbors are affected.  

**Application**:  
When a **g2** cell is clicked, invert its value. Do not modify adjacent cells.  

---

#### Glyph g3
**Evidence**:  
- **Trajectory H10, Step 2**: Clicking **A (g3)** (value 0) flipped it to 1. No neighbors changed.  

**Rule**:  
Clicking a **g3** cell **flips its value (0 ↔ 1)** regardless of its original state. No neighbors are affected.  

**Application**:  
When a **g3** cell is clicked, invert its value. Do not modify adjacent cells.  

---

### Notes on Uncertainty
- The observed transitions only involve the **clicked cell** changing. No evidence of neighbor effects was found in the given trajectory.  
- The problem statement notes that **same-glyph rules may differ based on clicked cell value (0/1)**, but the provided data does not include cases where this distinction affects outcomes.  
- **Unresolved Case**: If a **g1/g2/g3** cell is clicked in a different context (e.g., with neighbors in specific states), the rule might involve neighbor updates. However, this cannot be confirmed from the current data.  

**Summary**:  
All three glyphs flip the clicked cell’s value (0 ↔ 1) without affecting neighbors. This behavior is consistent across the observed steps, though further data would be needed to confirm or refute potential neighbor interactions.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill for Instance P10

## Glyph g1 Rules
**Observations:**
- Clicking **D (g1)** when it was **1** (step 2): D flipped to 0. No other changes.
- Clicking **D (g1)** when it was **0** (step 6): D flipped to 1. No other changes.

**Rule:**  
Clicking a **g1** cell **always flips the clicked cell**, regardless of its original value (0 or 1).  
**Supporting Evidence:**  
- Trajectory H11, steps 2 and 6 show D (g1) flips unconditionally when clicked.  
**Application:**  
When a **g1** cell is clicked, its value is flipped (0→1 or 1→0). No neighbor changes are observed.

---

## Glyph g2 Rules
**Observations:**
- Clicking **E (g2)** when it was **0** (step 1): E flipped to 1. No other changes.
- Clicking **G (g2)** when it was **0** (step 3): G flipped to 1. No other changes.
- Clicking **G (g2)** when it was **1** (step 5): G flipped to 0, and **H (right neighbor)** flipped to 1.

**Rule:**  
- If the clicked **g2** cell is **0**, only the clicked cell flips.  
- If the clicked **g2** cell is **1**, the clicked cell and its **right neighbor** flip.  
**Supporting Evidence:**  
- Trajectory H11, steps 1, 3, and 5 confirm the conditional neighbor effect for g2.  
**Application:**  
- When clicking a **g2** cell:  
  - If the cell is **0**, flip it alone.  
  - If the cell is **1**, flip it and its **right neighbor** (clip at board boundaries).  

---

## Glyph g3 Rules
**Observations:**
- Clicking **A (g3)** when it was **1** (step 4): A flipped to 0. No other changes.

**Rule:**  
Clicking a **g3** cell **flips the clicked cell**. However, the rule for when the cell is **0** is **not observed** in the trajectory.  
**Supporting Evidence:**  
- Trajectory H11, step 4 shows A (g3) flips when it was 1.  
**Application:**  
- When clicking a **g3** cell, it flips (0→1 or 1→0).  
**Uncertainty:**  
- No evidence is provided for the behavior of **g3** when clicked on a **0**. The rule may still apply unconditionally, but this remains unverified.  

---

## Summary
- **g1** and **g3** appear to flip the clicked cell unconditionally (based on observed cases for g1 and partial evidence for g3).  
- **g2** has a conditional rule based on the original value of the clicked cell.  
- All rules apply **simultaneously** using the original board state, and **no chained clicks** are triggered.  
- **Unresolved Cases:** The behavior of **g3** when clicked on a **0** is not determined by the provided data.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Observations**:
  - Clicking **H (g1)** on **0** (initial state `101000000`) flipped **H** to 1, but **I** remained 0.
  - Clicking **D (g1)** on **0** (state `101000010`) flipped **D** and **E** to 1.
  - Clicking **B (g1)** on **0** (state `101100000`) flipped **B** to 1, with no change to **A** or **C**.
  - Clicking **H (g1)** on **0** (state `101100000`) had **no effect**, contradicting earlier behavior.

- **Inferred Rule**:
  - **When clicked on 0**: Flips the **clicked cell** and the **right neighbor** if it exists.  
    - **Example**: Clicking **D (g1)** on 0 flips **D** and **E** (right neighbor).  
    - **Contradiction**: Clicking **H (g1)** on 0 in the third step had no effect, suggesting the rule might depend on other factors (e.g., board boundaries or unobserved conditions).  
  - **When clicked on 1**: Rule not fully determined (no clicks on g1=1 in the trajectory).

- **Application**:
  - For a g1 button:  
    - If **clicked cell is 0**: Flip the clicked cell and its **right neighbor** (if within bounds).  
    - If **clicked cell is 1**: Rule unknown (requires further observation).

#### **Glyph g2**
- **Observations**:
  - Clicking **F (g2)** on **0** (state `111100011`) flipped **F** and **E** to 1.

- **Inferred Rule**:
  - **When clicked on 0**: Flips the **clicked cell** and the **left neighbor** (if exists).  
    - **Example**: Clicking **F (g2)** on 0 flips **F** and **E** (left neighbor).  

- **Application**:
  - For a g2 button:  
    - If **clicked cell is 0**: Flip the clicked cell and its **left neighbor** (if within bounds).  
    - If **clicked cell is 1**: Rule not tested (no data).

#### **Glyph g3**
- **Observations**:
  - Clicking **I (g3)** on **0** (state `111100000`) flipped **I** and **H** to 1.  
  - Clicking **I (g3)** on **1** (state `111101011`) flipped **I** and **H** to 0.

- **Inferred Rule**:
  - **Always flips the clicked cell and the left neighbor** (regardless of the clicked cell's value).  
    - **Example**: Clicking **I (g3)** flips **I** and **H** (left neighbor).  

- **Application**:
  - For a g3 button:  
    - Flip the **clicked cell** and its **left neighbor** (if within bounds).  
    - Rule applies **regardless of the clicked cell's original value** (0 or 1).

---

### **Unresolved Cases**
- **g1**: Inconsistent behavior when clicking on 0 (e.g., H in step 3 had no effect). This may indicate a dependency on unobserved factors (e.g., neighboring cells) or a rule that depends on more than just the clicked cell's value.
- **g2**: Only one click on g2=0 observed; no data for g2=1.
- **g3**: Rule is consistent across observed cases, but further testing would confirm if it applies to all positions.

---

### **Predictive Application**
To predict the board after a click:
1. Identify the glyph of the clicked button.
2. Determine the clicked cell's original value (0 or 1).
3. Apply the glyph-specific rule:
   - **g1**: Flip clicked cell and right neighbor (if exists) when clicked on 0.
   - **g2**: Flip clicked cell and left neighbor (if exists) when clicked on 0.
   - **g3**: Always flip clicked cell and left neighbor (if exists).  
4. Update the board state simultaneously using original values, clipping at boundaries.

---

### **Supporting Evidence**
- **g1**: Trajectory H12 steps 1 (H), 2 (D), 4 (B), and 3 (H).  
- **g2**: Trajectory H12 step 6 (F).  
- **g3**: Trajectory H12 steps 5 (I) and 7 (I).  

**Note**: The rule for g1 remains partially uncertain due to inconsistent behavior. Further data would be needed to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill: State Transition Rules for Glyphs g1, g2, g3

## Glyph g3  
**Observed Behavior**:  
- Clicking a **g3** cell flips its own state (0 → 1 or 1 → 0).  
- **No neighbors are affected** regardless of the original value of the clicked cell.  

**Supporting Evidence**:  
- **Trajectory H13**:  
  - Step 1: Clicking **I** (g3, original value 1) → I flips to 0 (no other changes).  
  - Step 3: Clicking **A** (g3, original value 0) → A flips to 1 (no other changes).  

**Application**:  
When a **g3** cell is clicked, its state is inverted. No neighboring cells are modified.  

---

## Glyph g2  
**Observed Behavior**:  
- Clicking a **g2** cell flips its own state (0 → 1 or 1 → 0).  
- **Neighbors are affected based on the original value of the clicked cell**:  
  - If the clicked cell was **0**, the **up neighbor** is flipped (0 → 1 or 1 → 0).  
  - If the clicked cell was **1**, the **right neighbor** is flipped (0 → 1 or 1 → 0).  

**Supporting Evidence**:  
- **Trajectory H13**:  
  - Step 2: Clicking **F** (g2, original value 0) → F flips to 1, and **E** (up neighbor, original 0) flips to 1.  
  - Step 4: Clicking **G** (g2, original value 1) → G flips to 0, and **H** (right neighbor, original 0) flips to 1.  

**Application**:  
When a **g2** cell is clicked:  
1. Invert the clicked cell's state.  
2. If the original value was **0**, invert the **up neighbor** (if it exists).  
3. If the original value was **1**, invert the **right neighbor** (if it exists).  

---

## Glyph g1  
**Observations**:  
- No **g1** buttons were clicked in the provided trajectory (H13).  
- **No evidence** is available to determine the transition rules for **g1** from this data.  

**Application**:  
The transition rules for **g1** cannot be inferred from the given trajectory. Additional observations involving **g1** clicks are required to define its behavior.  

---

### Notes on Uncertainty  
- The rules for **g2** are inferred from two data points and assume neighbor directionality (up for 0, right for 1). Other possibilities (e.g., different directions or conditions) remain untested.  
- **g1** rules are entirely unknown based on this trajectory.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P10

#### Glyph g1
**Evidence:**
- Clicking **H** (g1, value 0) flipped **H** and its right neighbor **I**.
- Clicking **H** (g1, value 1) flipped only **H**.
- Clicking **D** (g1, value 0) flipped only **D** (inconsistent with other g1 steps, but no further data).

**Rule:**
When a **g1** cell is clicked:
- If its value is **0**, flip the clicked cell and its **right neighbor** (if it exists).
- If its value is **1**, flip only the clicked cell.

**Application:**
- For a g1 cell at position (row, column), check its value before clicking.
- If value is 0: flip the cell and the cell to the right (if within bounds).
- If value is 1: flip only the cell itself.

#### Glyph g2
**Evidence:**
- Clicking **E** (g2, value 1) flipped **E** and its right neighbor **F**.
- Clicking **F** (g2, value 1) flipped only **F** (no right neighbor).
- No steps show g2 clicked with value 0.

**Rule:**
When a **g2** cell is clicked:
- If its value is **1**, flip the clicked cell and its **right neighbor** (if it exists).
- If its value is **0**, flip only the clicked cell (no observed steps for this case).

**Application:**
- For a g2 cell at position (row, column), check its value before clicking.
- If value is 1: flip the cell and the cell to the right (if within bounds).
- If value is 0: flip only the cell itself.

#### Glyph g3
**Evidence:**
- Clicking **A** (g3, value 0) flipped only **A**.
- No other steps show g3 clicked with value 1.

**Rule:**
When a **g3** cell is clicked:
- If its value is **0**, flip only the clicked cell.
- If its value is **1**, flip only the clicked cell (no observed steps for this case).

**Application:**
- For a g3 cell at any position, flip only the clicked cell regardless of its value (based on observed data).

---

### Notes
- **Unresolved Cases:**
  - The step where **D** (g1, value 0) was clicked only flipped **D**, not **E**, contradicts the inferred rule for g1. This may indicate a boundary condition or an unobserved rule variant, but no further data is available.
- **Assumptions:**
  - Rules for g1 and g2 are derived from consistent observations, with g3 inferred from limited data.
  - Rules apply independently of the goal and remaining clicks, as per the task description.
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

<trajectory_skill id="H16">


### Skill for Instance P10

---

#### **Glyph g1**
**Evidence**:  
- Clicking **B** (g1) when it was **1** caused the **down neighbor (E)** to flip from **1 → 0**.  
- Clicking **D** (g1) when it was **1** caused **no change** to the **down neighbor (E)** (which was **0**).  

**Rule**:  
When a **g1** cell is clicked and its value is **1**, the **clicked cell flips** (1 → 0) and the **down neighbor is set to 0** (regardless of its original value).  

**Application**:  
- Identify the clicked **g1** cell.  
- If the cell was **1**:  
  - Flip the cell to **0**.  
  - Set the **down neighbor** to **0** (clip at board boundaries).  

**Uncertainty**:  
No data exists for **g1** when clicked on **0**.  

---

#### **Glyph g3**  
**Evidence**:  
- Clicking **C** (g3) when it was **0** caused the **left neighbor (B)** and **down neighbor (E)** to flip from **0 → 1**.  
- Clicking **I** (g3) when it was **1** caused only the **clicked cell** to flip from **1 → 0**.  

**Rule**:  
When a **g3** cell is clicked:  
- If the cell was **0**:  
  - Flip the **clicked cell** and **left/down neighbors** (clip at board boundaries).  
- If the cell was **1**:  
  - Flip only the **clicked cell**.  

**Application**:  
- Identify the clicked **g3** cell.  
- If the cell was **0**:  
  - Flip the cell and its **left/down neighbors**.  
- If the cell was **1**:  
  - Flip only the cell.  

**Uncertainty**:  
No data exists for **g3** when clicked on **0** in corner positions (e.g., **I** is a corner, but only **C** was clicked on **0** in this trajectory).  

---

#### **Glyph g2**  
**Evidence**:  
No clicks on **g2** (buttons **E**, **F**, **G**) occurred in the trajectory.  

**Rule**:  
**Unknown**. No observations are available to infer the transition rules for **g2**.  

**Application**:  
Cannot be determined from the provided data.  

---

### Summary  
- **g1** and **g3** rules are partially inferred from the trajectory.  
- **g2** rules remain unresolved due to lack of evidence.  
- Apply rules **only** for **g1** and **g3** as described, and avoid assumptions about **g2**.  

**Trajectory IDs**: H16 (observed transitions for g1 and g3).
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

<trajectory_skill id="H18">


# Skill for Instance P10

## Glyph g1
**Rule**: When a g1 cell is clicked and its value is **1**, it flips **itself**.  
**Evidence**:  
- **Step 2**: Clicking D (g1, value 1) flipped D from 1 to 0.  
- **Step 5**: Clicking B (g1, value 1) flipped B from 1 to 0.  
**Unresolved**: No observations of g1 clicked when its value is 0.  

**Application**: If a g1 cell is 1 and clicked, flip it. If 0, behavior is unknown.

---

## Glyph g2
**Rule**: When a g2 cell is clicked and its value is **1**, it flips **itself** and the **right neighbor** (if in bounds).  
**Evidence**:  
- **Step 1**: Clicking E (g2, value 1) flipped E (from 1→0) and F (from 0→1).  
- **Step 4**: Clicking F (g2, value 1) flipped F (from 1→0), with no right neighbor to affect.  
**Unresolved**: No observations of g2 clicked when its value is 0.  

**Application**: If a g2 cell is 1 and clicked, flip it and its right neighbor (if valid). If 0, behavior is unknown.

---

## Glyph g3
**Rule**: When a g3 cell is clicked and its value is **0**, it flips **itself** and the **left neighbor** (if in bounds).  
**Evidence**:  
- **Step 3**: Clicking C (g3, value 0) flipped C (from 0→1) and B (from 0→1).  
**Unresolved**: No observations of g3 clicked when its value is 1.  

**Application**: If a g3 cell is 0 and clicked, flip it and its left neighbor (if valid). If 1, behavior is unknown.  

---

### Summary
The rules for g1, g2, and g3 are partially established based on the trajectory. For **g1** and **g2**, only the behavior when the clicked cell is **1** is confirmed. For **g3**, only the behavior when the clicked cell is **0** is confirmed. All rules apply **simultaneously** using the original board state, with boundary clipping. Unresolved cases require further observations.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Instance P10

## Glyph g1
**Evidence**: 
- Clicking B (g1) when it was 0 flipped it to 1 (Trajectory H19, Step 1).
- Clicking D (g1) when it was 1 flipped it to 0 (Trajectory H19, Step 4).
- Clicking B (g1) again when it was 1 flipped it to 0 (Trajectory H19, Step 5).

**Rule**: Clicking a g1 cell toggles its value (0→1 or 1→0). No neighboring cells are affected.  
**Application**: When a g1 cell is clicked, flip its value. Leave all other cells unchanged.

---

## Glyph g2
**Evidence**: 
- Clicking G (g2) when it was 0 flipped it to 1 (Trajectory H19, Step 3).

**Rule**: Clicking a g2 cell toggles its value (0→1 or 1→0). No neighboring cells are affected.  
**Application**: When a g2 cell is clicked, flip its value. Leave all other cells unchanged.

---

## Glyph g3
**Evidence**: 
- Clicking A (g3) when it was 0 flipped it to 1 (Trajectory H19, Step 2).
- Clicking C (g3) when it was 1 flipped it to 0 (Trajectory H19, Step 6).

**Rule**: Clicking a g3 cell toggles its value (0→1 or 1→0). No neighboring cells are affected.  
**Application**: When a g3 cell is clicked, flip its value. Leave all other cells unchanged.

---

## Summary
All three glyphs (g1, g2, g3) follow the same rule: clicking a cell toggles its value (0→1 or 1→0), with no effect on neighboring cells. This behavior is consistent across all observed interactions in the trajectory. No evidence supports neighbor interactions for any glyph in this instance. The rules apply universally to all glyphs and are independent of the goal or remaining clicks.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P10

#### Glyph g1  
**Evidence**:  
- **Trajectory H20, Step 1**: Clicking D (g1, original value 1) flipped D to 0.  
- **Trajectory H20, Step 2**: Clicking H (g1, original value 0) flipped H to 1.  
- **Trajectory H20, Step 3**: Clicking D (g1, original value 0) flipped D to 1.  

**Rule**:  
Clicking a **g1** button flips the **clicked cell itself**. Neighboring cells are unaffected. This applies regardless of the original value (0 or 1) of the clicked cell.  

**Application**:  
When a **g1** button is clicked, toggle its state (0 → 1 or 1 → 0). No other cells are modified.  

---

#### Glyph g2  
**Evidence**:  
- **Trajectory H20, Step 4**: Clicking G (g2, original value 0) flipped G to 1 and its **right neighbor** (H) from 1 → 0.  

**Rule**:  
When a **g2** button is clicked **on a 0**, it flips the **clicked cell** and its **right neighbor**. If the right neighbor is at the board boundary, only the clicked cell is flipped.  

**Unresolved Case**:  
The effect of clicking a **g2** button on a **1** is untested in the provided trajectory.  

**Application**:  
- If the clicked **g2** cell is **0**, flip it and its **right neighbor** (if in bounds).  
- If the clicked **g2** cell is **1**, the effect is unknown (no observations).  

---

#### Glyph g3  
**Evidence**:  
- **Trajectory H20, Step 5**: Clicking A (g3, original value 1) flipped A to 0.  
- **Trajectory H20, Step 6**: Clicking I (g3, original value 1) flipped I to 0.  
- **Trajectory H20, Step 8**: Clicking I (g3, original value 0) flipped I to 1.  

**Rule**:  
Clicking a **g3** button flips the **clicked cell itself**. Neighboring cells are unaffected. This applies regardless of the original value (0 or 1) of the clicked cell.  

**Application**:  
When a **g3** button is clicked, toggle its state (0 → 1 or 1 → 0). No other cells are modified.  

---

### Summary  
- **g1** and **g3** follow identical rules: clicking flips the clicked cell alone.  
- **g2** flips the clicked cell and its right neighbor **only when clicked on 0** (confirmed by Trajectory H20, Step 4). The effect for **g2** on **1** remains untested.  
- All rules apply simultaneously using the original board state, with boundary clipping (no out-of-bounds changes).
</trajectory_skill>