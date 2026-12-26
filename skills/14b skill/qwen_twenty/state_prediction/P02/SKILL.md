<trajectory_skill id="H01">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Evidence:**  
- Clicking **F** (g1, value 1) in step 4 flipped **F**, **D** (above), and **I** (below).  
- Clicking **A** (g1, value 1) in step 5 only flipped **A** itself.  

**Rule:**  
When a **g1** cell is clicked:  
- **If the clicked cell is 1**, it flips the **cell itself**, **the cell above**, and **the cell below** (if in bounds).  
- **Uncertainty:** The rule for g1 is ambiguous due to conflicting observations. Clicking A (edge case) did not flip the cell below (D), while clicking F (central case) did. This suggests position-dependent behavior or potential observation errors.  

**Application:**  
For a new click on a **g1** cell:  
1. Check the clicked cell's value.  
2. If it is **1**, flip the **cell itself**, **above**, and **below** (clip at boundaries).  
3. If it is **0**, no effect (no evidence of such a case).  

---

#### **Glyph g2**  
**Evidence:**  
- Clicking **E** (g2, value 1) in step 1 flipped **E** itself, with no effect on neighbors.  

**Rule:**  
When a **g2** cell is clicked:  
- **If the clicked cell is 1**, it flips **only the cell itself**.  
- **If the clicked cell is 0**, no effect (no evidence of such a case).  

**Application:**  
For a new click on a **g2** cell:  
1. Check the clicked cell's value.  
2. If it is **1**, flip **only the cell itself**.  
3. If it is **0**, do nothing.  

---

#### **Glyph g3**  
**Evidence:**  
- Clicking **G** (g3, value 1) in step 3 flipped **G** and **H** (right neighbor).  
- Clicking **I** (g3, value 1) in step 2 flipped **I** itself (no right neighbor).  

**Rule:**  
When a **g3** cell is clicked:  
- **If the clicked cell is 1**, it flips **the cell itself** and **the right neighbor** (if in bounds).  

**Application:**  
For a new click on a **g3** cell:  
1. Check the clicked cell's value.  
2. If it is **1**, flip **the cell itself** and **the right neighbor** (if it exists).  
3. If it is **0**, no effect (no evidence of such a case).  

---

### **Unresolved Cases**  
- **g1** rules are uncertain due to conflicting edge-case behavior (A vs. F).  
- No evidence for **g1** or **g2** when clicked on **0**.  
- No evidence for **g3** when clicked on **0**.  

**Trajectory References:**  
- **g1**: Steps 4 (F) and 5 (A) in H01.  
- **g2**: Step 1 (E) in H01.  
- **g3**: Steps 2 (I) and 3 (G) in H01.  

This skill applies to the given instance and similar boards, assuming the observed rules generalize. Edge cases and untested conditions (e.g., clicking 0) require further data.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Instance P02

## Glyph g1
**Evidence**:  
- Clicked on F (value 0) in step 1: Only the clicked cell (F) flipped from 0 → 1.  
- Clicked on A (value 0) in step 2: Only the clicked cell (A) flipped from 0 → 1.  

**Rule**:  
When a `g1` cell is clicked **and its value is 0**, it flips itself (0 → 1).  
**Unresolved**: No observations for `g1` clicked on 1. The effect for this case is unknown.

---

## Glyph g2
**Evidence**:  
- Clicked on D (value 1) in step 4: Only the clicked cell (D) flipped from 1 → 0.  

**Rule**:  
When a `g2` cell is clicked **and its value is 1**, it flips itself (1 → 0).  
**Unresolved**: No observations for `g2` clicked on 0. The effect for this case is unknown.

---

## Glyph g3
**Evidence**:  
- Clicked on G (value 1) in step 3: The clicked cell (G) flipped from 1 → 0, and its **right neighbor (H)** flipped from 1 → 0.  

**Rule**:  
When a `g3` cell is clicked **and its value is 1**, it flips itself (1 → 0) and its **right neighbor** (if it exists).  
**Unresolved**: No observations for `g3` clicked on 0. The effect for this case is unknown.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the corresponding rule** for the glyph and value:  
   - **g1 (value 0)**: Flip the clicked cell.  
   - **g2 (value 1)**: Flip the clicked cell.  
   - **g3 (value 1)**: Flip the clicked cell and its right neighbor (if it exists).  
4. **Clip changes at board boundaries** (e.g., no effect for nonexistent neighbors).  
5. **Apply all changes simultaneously** using the original board state.  

**Limitations**:  
- Rules for `g1`, `g2`, and `g3` when clicked on 1, 0, or 0 respectively are untested.  
- This skill is based on the trajectory H02 and may require further validation.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Instance P02

## Glyph g1
**Rule**: When a `g1` cell is clicked:
- If the cell is **0**, flip **only itself**.
- If the cell is **1**, flip **itself and the cell directly below** (down neighbor).

**Evidence**:
- **Step 2**: Clicking `A` (g1, value 0) flipped only `A` (from 0→1).
- **Step 4**: Clicking `A` (g1, value 1) flipped `A` (1→0) and `D` (0→1).
- **Step 5**: Clicking `H` (g1, value 0) flipped only `H` (0→1).
- **Step 6**: Clicking `A` (g1, value 0) flipped only `A` (0→1).

**Unresolved**: No observations for `g1` clicked on 1 at board boundaries (e.g., bottom row). Rule assumes down neighbor is valid; boundary clipping may apply if no down neighbor exists.

---

## Glyph g2
**Rule**: When a `g2` cell is clicked:
- If the cell is **0**, flip **itself and the cell directly below** (down neighbor).
- If the cell is **1**, flip **only itself**.

**Evidence**:
- **Step 3**: Clicking `E` (g2, value 1) flipped only `E` (1→0).
- **Step 7**: Clicking `C` (g2, value 0) flipped `C` (0→1) and `F` (0→1).

**Unresolved**: No observations for `g2` clicked on 1 at board boundaries. Rule assumes down neighbor is valid; boundary clipping may apply if no down neighbor exists.

---

## Glyph g3
**Rule**: When a `g3` cell is clicked:
- If the cell is **1**, flip **only itself**.
- If the cell is **0**, **no effect** (untested).

**Evidence**:
- **Step 1**: Clicking `G` (g3, value 1) flipped only `G` (1→0).

**Unresolved**: No observations for `g3` clicked on 0. Cannot confirm behavior for 0-value cells.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1**:
     - Value 0: Flip self.
     - Value 1: Flip self and down neighbor (if exists).
   - For **g2**:
     - Value 0: Flip self and down neighbor (if exists).
     - Value 1: Flip self.
   - For **g3**:
     - Value 1: Flip self.
     - Value 0: No change (untested).
4. **Update the board** simultaneously using original values. Clip at boundaries if needed.

**Note**: Boundary clipping applies if a neighbor is out of bounds (e.g., clicking a bottom-row cell has no down neighbor). Unresolved cases (e.g., `g3` on 0) are assumed to have no effect unless further evidence is available.
</trajectory_skill>

<trajectory_skill id="H04">


# State-Transition Rules for Glyphs in Instance P02

## Glyph g1
**Evidence:**  
- Clicking **A** (g1, value 0) in trajectory H04 flipped **A** only (from 0 to 1), with no changes to neighbors.  

**Rule:**  
When a **g1** cell is clicked and its original value is **0**, flip the **clicked cell only**. The effect of clicking a **g1** cell with value **1** is **not observed** in this trajectory.  

**Application:**  
For any **g1** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, **no rule is established** from the given data.  

---

## Glyph g2
**Evidence:**  
- Clicking **E** (g2, value 0) in trajectory H04 flipped **E** and its **right neighbor F** (from 0→1 and 1→0).  
- Clicking **C** (g2, value 0) flipped **C** only (no right neighbor exists for column 3).  

**Rule:**  
When a **g2** cell is clicked and its original value is **0**, flip the **clicked cell** and its **right neighbor** (if within bounds). The effect of clicking a **g2** cell with value **1** is **not observed** in this trajectory.  

**Application:**  
For any **g2** cell:  
- If the cell is **0**, flip it and its **right neighbor** (if within bounds).  
- If the cell is **1**, **no rule is established** from the given data.  

---

## Glyph g3
**Evidence:**  
- Clicking **G** (g3, value 1) in trajectory H04 flipped **G** and its **right neighbor H** (from 1→0 and 1→0).  

**Rule:**  
When a **g3** cell is clicked and its original value is **1**, flip the **clicked cell** and its **right neighbor** (if within bounds). The effect of clicking a **g3** cell with value **0** is **not observed** in this trajectory.  

**Application:**  
For any **g3** cell:  
- If the cell is **1**, flip it and its **right neighbor** (if within bounds).  
- If the cell is **0**, **no rule is established** from the given data.  

---

## Notes on Uncertainty  
- **All glyphs** have **unobserved cases** (clicking on 1 for g1/g2, and 0 for g3).  
- The rules **do not trigger chained clicks** or depend on the goal or remaining clicks.  
- **Boundary clipping** applies: neighbors outside the board are ignored.  
- This skill is **specific to this instance** and may require refinement with additional observations.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance P02

#### **Glyph g1**
**Rule:**  
- **When clicked on 0:** Flip the clicked cell only.  
- **When clicked on 1:** Flip the clicked cell and the cell directly below it (down).  

**Supporting Evidence:**  
- **Trajectory H05, Step 2:** Clicked A (g1, value 0) → only A flipped (0→1).  
- **Trajectory H05, Step 5:** Clicked F (g1, value 1) → F (1→0) and I (1→0) flipped.  

**Application Procedure:**  
1. Identify the clicked cell's original value (0 or 1).  
2. If 0: Flip the clicked cell only.  
3. If 1: Flip the clicked cell and the cell directly below it (if within bounds).  

---

#### **Glyph g2**
**Rule:**  
- **Regardless of clicked cell's value (0 or 1):** Flip the clicked cell only.  

**Supporting Evidence:**  
- **Trajectory H05, Step 1:** Clicked D (g2, value 0) → only D flipped (0→1).  
- **Trajectory H05, Step 3:** Clicked E (g2, value 0) → only E flipped (0→1).  
- **Trajectory H05, Step 7:** Clicked C (g2, value 1) → only C flipped (1→0).  

**Application Procedure:**  
1. Flip the clicked cell only, regardless of its original value.  

---

#### **Glyph g3**
**Rule:**  
- **When clicked on 0:** Flip the clicked cell only.  
- **When clicked on 1:** **Unresolved.** No evidence in the provided trajectory to determine the effect.  

**Supporting Evidence:**  
- **Trajectory H05, Step 4:** Clicked I (g3, value 0) → only I flipped (0→1).  
- **Trajectory H05, Step 6:** Clicked I (g3, value 0) → only I flipped (0→1).  

**Application Procedure:**  
1. If the clicked cell is 0: Flip it only.  
2. If the clicked cell is 1: **Unknown behavior** (not observed in the provided trajectory).  

---

### Notes on Unresolved Cases  
- **g3 (1):** No recorded attempts clicked a g3 cell with value 1. The rule for this case cannot be determined from the given data.  
- **g1 (down direction):** The "down" neighbor is defined as the cell directly below (e.g., F → I). Boundary checks are applied (e.g., clicking I (row 3) has no "down" neighbor).  
- **g2:** Consistently flips only the clicked cell, regardless of its original value.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P02

#### Glyph g1
**Evidence:**
- Clicking **A (g1)** when it was **1** flipped it to **0** (step 4).
- Clicking **H (g1)** when it was **1** flipped it to **0** (step 5).

**Rule:**  
Clicking a **g1** cell toggles its value (0 ↔ 1), regardless of its original state. No neighbors are affected.  
**Application:** When a **g1** cell is clicked, flip its value (0→1 or 1→0). No changes to adjacent cells.

#### Glyph g2
**Evidence:**
- Clicking **C (g2)** when it was **1** flipped it to **0** (step 1).
- Clicking **C (g2)** when it was **0** flipped it to **1** (step 3).

**Rule:**  
Clicking a **g2** cell toggles its value (0 ↔ 1), regardless of its original state. No neighbors are affected.  
**Application:** When a **g2** cell is clicked, flip its value (0→1 or 1→0). No changes to adjacent cells.

#### Glyph g3
**Evidence:**
- Clicking **B (g3)** when it was **0** flipped it to **1** (step 2).
- Clicking **B (g3)** when it was **1** flipped it to **0** (step 7).
- Clicking **G (g3)** when it was **0** flipped it to **1** (step 6).
- Clicking **I (g3)** when it was **1** flipped it to **0** (step 8).

**Rule:**  
Clicking a **g3** cell toggles its value (0 ↔ 1), regardless of its original state. No neighbors are affected.  
**Application:** When a **g3** cell is clicked, flip its value (0→1 or 1→0). No changes to adjacent cells.

---

### Summary
- **All glyphs (g1, g2, g3)** follow the same rule: clicking a cell toggles its value (0 ↔ 1) **only** for the clicked cell.  
- **No neighbor effects** are observed in the provided trajectory.  
- **Unresolved:** The problem statement mentions neighbor interactions, but the evidence does not support them. Alternative rules (e.g., neighbor flips) cannot be ruled out without further data.  
- **Application:** For any click, flip the clicked cell’s value. Do not modify neighbors.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for Instance P02

## Glyph g1
**Rule**:  
- If the clicked cell is **0**, flip it to **1**.  
- If the clicked cell is **1**, flip it to **0** and also flip the **cell directly above** (if it exists).  

**Evidence**:  
- **Step 5**: Clicking H (g1, value 0) flipped itself only (0→1).  
- **Step 7**: Clicking H (g1, value 1) flipped itself (1→0) and the cell above (E) from 1→0.  

**Application**:  
- Check the original value of the clicked cell.  
- For **0**, flip only the clicked cell.  
- For **1**, flip the clicked cell and the cell above (clip at boundaries).  

---

## Glyph g2
**Rule**:  
- Always flip the **clicked cell** to the opposite value (0→1 or 1→0), regardless of its original state.  

**Evidence**:  
- **Step 1**: Clicking C (g2, value 1) flipped it to 0.  
- **Step 4**: Clicking E (g2, value 0) flipped it to 1.  

**Application**:  
- Flip the clicked cell only. No neighbor changes.  

---

## Glyph g3
**Rule**:  
- If the clicked cell is **0**, flip it to **1**.  
- If the clicked cell is **1**, flip it to **0** and also flip the **cell directly to the right** (if it exists).  

**Evidence**:  
- **Step 2**: Clicking I (g3, value 0) flipped it to 1.  
- **Step 3**: Clicking B (g3, value 1) flipped it to 0 and the right neighbor (C) from 0→1.  

**Application**:  
- Check the original value of the clicked cell.  
- For **0**, flip only the clicked cell.  
- For **1**, flip the clicked cell and the cell to the right (clip at boundaries).  

---

## Unresolved Cases  
- **g1**: No evidence for clicking a 1 in the top row (e.g., A) or a 0 in the bottom row (e.g., G).  
- **g3**: No evidence for clicking a 1 in the rightmost column (e.g., I).  
- **g2**: No evidence for clicking a 1 in a corner or edge.  

The rules are inferred from the provided trajectory and apply to the observed transitions. Edge cases may behave as described but are not explicitly tested.
</trajectory_skill>

<trajectory_skill id="H08">


# Skill for Instance P02

## Glyph g1
**Evidence**: Clicking g1 (cell F) when its value was 0 (step 1) flipped it to 1. Clicking g1 again when its value was 1 (step 3) flipped it back to 0.  
**Rule**: When a g1 cell is clicked, it flips its own value (0→1 or 1→0). No neighbor changes were observed in this trajectory.  
**Application**: Flip the clicked g1 cell.  
**Uncertainty**: No neighbor interactions were observed in this trajectory. Further data may reveal neighbor dependencies.

## Glyph g2
**Evidence**: Clicking g2 (cells C and D) when their values were 1 (steps 2 and 4) flipped them to 0.  
**Rule**: When a g2 cell is clicked, it flips its own value (0→1 or 1→0). No neighbor changes were observed in this trajectory.  
**Application**: Flip the clicked g2 cell.  
**Uncertainty**: No neighbor interactions were observed in this trajectory. Further data may reveal neighbor dependencies.

## Glyph g3
**Evidence**: Clicking g3 (cells B and G) when their values were 0 (steps 5 and 6) flipped them to 1.  
**Rule**: When a g3 cell is clicked, it flips its own value (0→1 or 1→0). No neighbor changes were observed in this trajectory.  
**Application**: Flip the clicked g3 cell.  
**Uncertainty**: No neighbor interactions were observed in this trajectory. Further data may reveal neighbor dependencies.

## Summary
All observed transitions involve only the clicked cell flipping its value. Neighbor interactions are not evident in the provided trajectory. This skill applies to the given instance but may require refinement with additional data to confirm or revise neighbor rules.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P02

#### Glyph g1
**Observations:**
- Clicking H (g1) when it was 0 flipped it to 1. No other cells changed.

**Rule:**
- Clicking a g1 cell toggles its own value (0→1 or 1→0). No neighbors are affected based on the single observed case. This rule is inferred from the one example, but further data would be needed to confirm if neighbors are ever involved.

**Application:**
- If a g1 cell is clicked, its value flips. Neighbors remain unchanged.

#### Glyph g2
**Observations:**
- Clicking E (g2) when it was 1 flipped it to 0. No other cells changed.

**Rule:**
- Clicking a g2 cell toggles its own value (0→1 or 1→0). No neighbors are affected based on the single observed case. This rule is inferred from the one example, but further data would be needed to confirm if neighbors are ever involved.

**Application:**
- If a g2 cell is clicked, its value flips. Neighbors remain unchanged.

#### Glyph g3
**Observations:**
- Clicking B (g3) when it was 0 flipped it to 1. No other cells changed.
- Clicking B (g3) when it was 1 flipped it to 0 and its right neighbor (C) from 0 to 1.
- Clicking G (g3) when it was 1 flipped it to 0 and its right neighbor (H) from 1 to 0.

**Rule:**
- If a g3 cell is clicked:
  - **When its value is 0:** Toggle only the clicked cell.
  - **When its value is 1:** Toggle the clicked cell and its right neighbor (if within bounds).

**Application:**
- For a g3 cell:
  1. Check its current value.
  2. If 0: Flip only the cell.
  3. If 1: Flip the cell and its right neighbor (if it exists).

---

**Unresolved Cases:**
- For g1 and g2, the rules are inferred from a single example each. Additional data would be needed to confirm if their behavior changes when clicked on 1 or if neighbors are ever affected.
- The boundary behavior for g3's right neighbor (e.g., clicking I, which has no right neighbor) is not tested in this trajectory.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Evidence from Trajectory H10**:  
- Clicked **F (g1)** when its value was **0** (before: "101010111", after: "101011111").  
- Clicked **H (g1)** when its value was **1** (before: "101111111", after: "101111101").  
**Observation**: In both cases, **only the clicked cell flipped** (0→1 or 1→0). No neighbors changed.  

**Rule**:  
When a **g1** cell is clicked, **flip the clicked cell's value** (0→1 or 1→0). **No neighbors are affected**.  

---

#### **Glyph g2**  
**Evidence from Trajectory H10**:  
- Clicked **D (g2)** when its value was **1** (before: "101110111", after: "101010111").  
- Clicked **D (g2)** again when its value was **0** (before: "101011111", after: "101111111").  
**Observation**: In both cases, **only the clicked cell flipped** (1→0 or 0→1). No neighbors changed.  

**Rule**:  
When a **g2** cell is clicked, **flip the clicked cell's value** (0→1 or 1→0). **No neighbors are affected**.  

---

#### **Glyph g3**  
**Evidence from Trajectory H10**:  
- Buttons **B (g3)**, **G (g3)**, and **I (g3)** were **not clicked** in this trajectory.  
**Observation**: **No data** available to infer rules for **g3**.  

**Uncertainty**:  
The rules for **g3** cannot be determined from this trajectory. Additional observations (e.g., clicking g3 cells) are required to establish their behavior.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Flip the clicked cell's value** (0→1 or 1→0) for **g1** or **g2**.  
4. **Ignore neighbors** for **g1** and **g2**.  
5. **For g3**, no rule is known from this data; further testing is required.  

**Caveat**: This skill applies to **g1** and **g2** based on the observed behavior in trajectory H10. **g3** remains unresolved.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P02

#### **Glyph g1**
- **Observed Behavior**: 
  - When clicked with original value **1**, the clicked cell flips, and the **diagonally down-right neighbor** (if in bounds) also flips. 
  - Example: Clicking A (1,1) with value 1 flipped A and E (2,2). Clicking F (2,3) with value 1 flipped F and I (3,3). 
  - **Uncertainty**: The rule for g1 when clicked with original value 0 is untested. The behavior for out-of-bounds neighbors (e.g., clicking F (2,3) where down-right is out of bounds) may involve flipping the **directly below** neighbor instead of the diagonally down-right.

- **Application**: 
  - Clicking a g1 cell with value **1** flips the cell and its diagonally down-right neighbor (if in bounds). If the neighbor is out of bounds, flip the **directly below** neighbor (if in bounds). 
  - **Unresolved**: No evidence for g1 clicked with value 0.

---

#### **Glyph g2**
- **Observed Behavior**: 
  - When clicked with original value **0**, the **right neighbor** flips. 
  - Example: Clicking D (2,1) with value 0 flipped E (2,2). 
  - **Uncertainty**: No evidence for g2 clicked with original value 1.

- **Application**: 
  - Clicking a g2 cell with value **0** flips the **right neighbor** (if in bounds). 
  - **Unresolved**: Rule for g2 when clicked with value 1 is unknown.

---

#### **Glyph g3**
- **Observed Behavior**: 
  - When clicked with original value **0**, the **clicked cell** flips. 
  - When clicked with original value **1**, the **clicked cell** and its **right neighbor** (if in bounds) flip. 
  - Examples: 
    - Clicking B (1,2) with value 0 flipped only B. 
    - Clicking B (1,2) with value 1 flipped B and C (1,3).

- **Application**: 
  - Clicking a g3 cell: 
    - If original value is **0**, flip the **clicked cell**. 
    - If original value is **1**, flip the **clicked cell** and its **right neighbor** (if in bounds). 

---

### Summary of Rules
- **g1**: Flips clicked cell and diagonally down-right neighbor (or directly below if out of bounds) when clicked with value 1. No data for value 0.  
- **g2**: Flips right neighbor when clicked with value 0. No data for value 1.  
- **g3**: Flips clicked cell (value 0) or clicked cell and right neighbor (value 1).  

**Note**: These rules are inferred from the trajectory H11. Unresolved cases (e.g., g1 with value 0, g2 with value 1) require further testing.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill: State Transition Rules for Glyphs g1, g2, and g3

## Glyph g1
**Evidence**:  
- Clicking **F** (g1, value 1) in trajectory H12 flipped **F** and its **down neighbor I** (from 1→0).  
- No other g1 clicks observed in the trajectory.

**Rule**:  
When a **g1** cell is clicked **while its value is 1**, flip:  
- The **clicked cell itself** (self).  
- The **down neighbor** (cell directly below).  
- If the down neighbor is out of bounds (e.g., bottom row), it is **clipped** and unchanged.  

**Application**:  
1. Check the clicked cell's value (0 or 1).  
2. If value is **1**:  
   - Flip the clicked cell.  
   - Flip the **down neighbor** (if in bounds).  
3. If value is **0**: **Unknown** (no observed data).  

---

## Glyph g2  
**Evidence**:  
- Clicking **E** (g2, value 1) and **C** (g2, value 1) in trajectory H12 flipped **only the clicked cell** (no neighbor changes).  

**Rule**:  
When a **g2** cell is clicked **while its value is 1**, flip:  
- The **clicked cell itself** (self).  
- **No neighbors** are affected.  

**Application**:  
1. Check the clicked cell's value (0 or 1).  
2. If value is **1**:  
   - Flip the clicked cell.  
   - **No neighbors** are updated.  
3. If value is **0**: **Unknown** (no observed data).  

---

## Glyph g3  
**Evidence**:  
- Clicking **B** (g3, value 0) and **D** (g3, value 0) in trajectory H12 flipped **only the clicked cell** (no neighbor changes).  

**Rule**:  
When a **g3** cell is clicked **while its value is 0**, flip:  
- The **clicked cell itself** (self).  
- **No neighbors** are affected.  

**Application**:  
1. Check the clicked cell's value (0 or 1).  
2. If value is **0**:  
   - Flip the clicked cell.  
   - **No neighbors** are updated.  
3. If value is **1**: **Unknown** (no observed data).  

---

## Unresolved Cases  
- **g1 clicked on 0**: No data in trajectory.  
- **g2 clicked on 0**: No data in trajectory.  
- **g3 clicked on 1**: No data in trajectory.  

**Note**: Rules apply only to the conditions observed in the trajectory. Other scenarios require further testing.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance P02

#### Glyph g1
**Evidence**:  
- Clicking H (g1) when it was 1 (step5) flipped only the clicked cell (H:1→0).  
- No observations for g1 when clicked on 0.  

**Rule**:  
- When a **g1** cell is clicked and its value is **1**, flip **only the clicked cell**.  
- When clicked on **0**, the effect is **unknown** (no data).  

**Application**:  
- If the clicked g1 cell is **1**, flip it.  
- If the clicked g1 cell is **0**, assume only the clicked cell is flipped (hypothetical, not confirmed by data).  

---

#### Glyph g2  
**Evidence**:  
- Clicking E (g2) when it was 1 (steps4 and 6) flipped only the clicked cell (E:1→0).  
- No observations for g2 when clicked on 0.  

**Rule**:  
- When a **g2** cell is clicked and its value is **1**, flip **only the clicked cell**.  
- When clicked on **0**, the effect is **unknown** (no data).  

**Application**:  
- If the clicked g2 cell is **1**, flip it.  
- If the clicked g2 cell is **0**, assume only the clicked cell is flipped (hypothetical, not confirmed by data).  

---

#### Glyph g3  
**Evidence**:  
- Clicking G (g3) when it was **1** (step1): flipped G and its **right neighbor** (H:0→1).  
- Clicking B (g3) when it was **1** (step3): flipped B and its **down neighbor** (E:0→1).  
- Clicking G (g3) when it was **0** (step2): flipped only the clicked cell (G:0→1).  

**Rule**:  
- When a **g3** cell is clicked:  
  - If the value is **1**, flip the **clicked cell** and its **down neighbor** (if exists). If no down neighbor (e.g., last row), flip the **right neighbor** instead.  
  - If the value is **0**, flip **only the clicked cell**.  

**Application**:  
- For a clicked g3 cell:  
  1. Check its value.  
  2. If **1**:  
     - Flip the clicked cell.  
     - If the cell has a **down neighbor**, flip it.  
     - If no down neighbor (e.g., row 3), flip the **right neighbor**.  
  3. If **0**: Flip only the clicked cell.  

---

### Unresolved Cases  
- **g1 and g2** when clicked on **0** are **not observed**. The rules for these cases are **hypothetical** (assume only the clicked cell is flipped).  
- **g3** rules are fully supported by observations, including boundary behavior (e.g., flipping right neighbor when down neighbor is absent).  

### Summary  
- **g1 and g2** flip only the clicked cell when **1** (observed).  
- **g3** flips the clicked cell and a neighbor (down or right) when **1**, and only the clicked cell when **0**.  
- Apply rules **simultaneously** using the original board state.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: State-Transition Rules for Glyphs in Instance P02

#### **Glyph g1**
**Observed Behavior**:  
- When a **g1** button is clicked **and its original value is 0**, it **flips to 1**. No neighboring cells are affected.  
- **Evidence**:  
  - Step 3: Clicking **H** (g1, original value 0) → flips to 1.  
  - Step 4: Clicking **F** (g1, original value 0) → flips to 1.  
  - Step 5: Clicking **A** (g1, original value 0) → flips to 1.  
- **Unconfirmed Cases**:  
  - Effects of clicking a **g1** button with original value **1** (no data in this trajectory).  

**Application Procedure**:  
- If a **g1** button is clicked and its value is **0**, flip it to **1**.  
- If its value is **1**, the effect is **unknown** (requires further observation).

---

#### **Glyph g2**
**Observed Behavior**:  
- When a **g2** button is clicked **and its original value is 1**, it **flips to 0**. No neighboring cells are affected.  
- **Evidence**:  
  - Step 2: Clicking **E** (g2, original value 1) → flips to 0.  
- **Unconfirmed Cases**:  
  - Effects of clicking a **g2** button with original value **0** (no data in this trajectory).  

**Application Procedure**:  
- If a **g2** button is clicked and its value is **1**, flip it to **0**.  
- If its value is **0**, the effect is **unknown** (requires further observation).

---

#### **Glyph g3**
**Observed Behavior**:  
- When a **g3** button is clicked **and its original value is 1**, it **flips to 0**. No neighboring cells are affected.  
- **Evidence**:  
  - Step 1: Clicking **I** (g3, original value 1) → flips to 0.  
- **Unconfirmed Cases**:  
  - Effects of clicking a **g3** button with original value **0** (no data in this trajectory).  

**Application Procedure**:  
- If a **g3** button is clicked and its value is **1**, flip it to **0**.  
- If its value is **0**, the effect is **unknown** (requires further observation).

---

### **Unresolved Cases**  
- The rules for **g1, g2, and g3** when clicked on **0** (for g2/g3) or **1** (for g1) are **not confirmed** by this trajectory.  
- No evidence of neighbor interactions for any glyph in this data.  
- The rules are **glyph-specific** and **value-dependent** (0 or 1) based on the observed transitions.  

**Note**: This skill is **provisional** and applies only to the observed conditions. Further testing is required to confirm rules for unobserved cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance P02

#### Glyph g1
- **Rule**: Clicking a g1 cell always flips the clicked cell, regardless of its original value (0 or 1).  
- **Evidence**:  
  - **Step 3**: Clicked F (g1, value 0) → F flips to 1.  
  - **Step 8**: Clicked F (g1, value 1) → F flips to 0.  
- **Application**: When a g1 cell is clicked, its value is toggled (0 ↔ 1), and no neighbors are affected.  

#### Glyph g2
- **Rule**: Clicking a g2 cell flips the clicked cell if its original value is 0. If the original value is 1, the effect is **not observed** in the provided trajectory.  
- **Evidence**:  
  - **Step 5**: Clicked D (g2, value 0) → D flips to 1. No other changes.  
- **Uncertainty**: No data exists for g2 when clicked on a 1. The rule for g2 when clicked on 1 remains undetermined.  

#### Glyph g3
- **Rule**: Clicking a g3 cell flips the clicked cell if its original value is 0. If the original value is 1, it flips the clicked cell **and the right neighbor** (if it exists).  
- **Evidence**:  
  - **Step 1**: Clicked B (g3, value 0) → B flips to 1.  
  - **Step 2**: Clicked I (g3, value 1) → I flips to 0 (no right neighbor, so only the cell is flipped).  
  - **Step 4**: Clicked B (g3, value 1) → B flips to 0 and right neighbor C flips to 1.  
  - **Step 7**: Clicked I (g3, value 0) → I flips to 1.  
- **Conflict**: **Step 6** (clicking G, g3, value 1) flips G (remains 1) and F (2,3) from 1 to 0. F is not a direct neighbor of G, which contradicts the "right neighbor" rule. This suggests the rule may depend on position or an unobserved pattern.  
- **Application**: When a g3 cell is clicked:  
  - If the clicked cell is **0**, flip only the cell.  
  - If the clicked cell is **1**, flip the cell and the **right neighbor** (if it exists). **Note**: Step 6's result may indicate an untested edge case or position-dependent behavior.  

---

### Summary of Uncertainties
- **g2**: No evidence for clicking a 1.  
- **g3**: Step 6's effect on F (non-adjacent) suggests potential position-dependent rules or unobserved patterns.  

This skill applies to the given instance and may require refinement with additional data.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance P02

#### Glyph g1
**Evidence:**
- **Clicks on A (g1):**  
  - Step 2: Clicked A (0 → 1). Only A changed.  
  - Step 3: Clicked A (1 → 0). Only A changed.  
- **Click on H (g1):**  
  - Step 1: Clicked H (1 → 0). Only H changed.  

**Rule:**  
When a **g1** button is clicked, it **flips its own value** (0 ↔ 1). No neighbors are affected.  

**Application:**  
To apply this rule, toggle the clicked cell's value. No changes to adjacent cells.  

---

#### Glyph g3
**Evidence:**
- **Clicks on B (g3):**  
  - **Step 4:** Clicked B (0 → 1). Only B changed.  
  - **Step 5:** Clicked B (1 → 0). B, C (right), and D (down-left) all flipped.  

**Rule:**  
When a **g3** button is clicked:  
- If the **original value is 0**, flip the cell itself.  
- If the **original value is 1**, flip the cell itself, its **right neighbor**, and its **down-left neighbor**.  

**Application:**  
- Check the clicked cell's original value.  
- If 0: toggle the cell.  
- If 1: toggle the cell, its right neighbor (if exists), and its down-left neighbor (if exists).  

---

#### Glyph g2
**Evidence:**  
No clicks on buttons D, E, or F (g2) in the provided trajectory. The only observed change to a g2 cell (D) occurred due to a click on a **g3** button (B) in step 5.  

**Conclusion:**  
**Insufficient data** to determine the transition rules for **g2**.  

**Application:**  
Rules for g2 cannot be inferred from this trajectory. Further observations are required.  

---

### Summary
- **g1:** Toggle self only.  
- **g3:** Toggle self (and right/down-left neighbors if original value is 1).  
- **g2:** Undetermined based on this trajectory.  

**Trajectory H16** provides clear evidence for g1 and g3 but no data for g2.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P02

## Glyph g1
**Supporting Evidence**:  
- Only one observed click on a g1 cell (button F) in step 6 of trajectory H17.  
  - **Before**: F = 0  
  - **After**: F = 1  
  - No other cells changed.  

**Rule**:  
Clicking a g1 cell with value **0** flips it to **1**. No neighbor effects observed.  
**Uncertainty**: Insufficient data to determine behavior for g1 cells with value **1** or neighbor interactions.

---

## Glyph g2
**Supporting Evidence**:  
- Multiple observed clicks on g2 cells (buttons C, D, E) in trajectory H17.  
  - **Example 1**: Clicking E (value 1) flipped it to 0 (step 1).  
  - **Example 2**: Clicking D (value 0) flipped it to 1 (step 2).  
  - **Example 3**: Clicking C (value 1) flipped it to 0 (step 4).  
  - **Example 4**: Clicking D (value 1) flipped it to 0 (step 5).  
  - **Example 5**: Clicking C (value 0) flipped it to 1 (step 7).  

**Rule**:  
Clicking a g2 cell **flips its own value** (0 ↔ 1) **regardless of its initial state**. No neighbor cells are affected.  

**Application**:  
- When a g2 cell is clicked, toggle its value.  
- Ignore neighboring cells.  

---

## Glyph g3
**Supporting Evidence**:  
- No observed clicks on any g3 cells (buttons B, G, I) in trajectory H17.  

**Rule**:  
**Unknown**. No data to infer transition rules for g3.  

**Application**:  
- Cannot determine behavior; further observations required.  

---

## Summary  
- **g2**: Flips clicked cell only.  
- **g1**: Flips 0 to 1 (1 case observed).  
- **g3**: No data.  

**Cited Trajectory**: H17 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P02

## Glyph g1 Rules
**Observed Behavior:**  
- When a **g1** cell is **1** (original value), clicking it **flips the cell and its down neighbor**.  
- **No evidence** exists for **g1** cells with **original value 0** (no such clicks in the trajectory).  

**Supporting Evidence:**  
- **Step 1:** Clicking **F (g1)** with original value **1** flipped **F (from 1→0)** and **I (down neighbor, 0→1)**.  

**Application Procedure:**  
- For a **g1** cell with value **1**, flip the cell and its **down neighbor** (if in bounds).  
- For **g1** cells with value **0**, the rule is **untested** and **unknown**.

---

## Glyph g2 Rules
**Observed Behavior:**  
- Clicking a **g2** cell **always flips only the cell**, regardless of its original value (**0** or **1**).  

**Supporting Evidence:**  
- **Step 6:** Clicking **E (g2)** with original value **0** flipped **E (0→1)**.  
- **Step 7:** Clicking **C (g2)** with original value **1** flipped **C (1→0)**.  

**Application Procedure:**  
- For any **g2** cell, clicking it **flips only the cell**.  
- **No neighbors** are affected.

---

## Glyph g3 Rules
**Observed Behavior:**  
- When a **g3** cell is **0** (original value), clicking it **flips only the cell**.  
- When a **g3** cell is **1** (original value), clicking it **flips the cell and its right neighbor** (if in bounds).  

**Supporting Evidence:**  
- **Step 2:** Clicking **B (g3)** with original value **0** flipped **B (0→1)**.  
- **Step 4:** Clicking **B (g3)** with original value **1** flipped **B (1→0)** and **C (right neighbor, 0→1)**.  
- **Step 5:** Clicking **G (g3)** with original value **1** flipped **G (1→0)** and **H (right neighbor, 1→0)**.  
- **Step 3:** Clicking **I (g3)** with original value **1** flipped **I (1→0)** (no right neighbor to affect).  

**Application Procedure:**  
- For a **g3** cell:  
  - If original value is **0**, flip **only the cell**.  
  - If original value is **1**, flip the **cell and its right neighbor** (if in bounds).  

---

## Notes on Uncertainty
- **g1** rules for **original value 0** are **untested**.  
- All other rules are **fully supported** by the trajectory.  
- Rules apply **independently of board boundaries** (e.g., right/down neighbors are ignored if out of bounds).
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Instance P02

## Glyph g1
**Rule**: When a cell with glyph `g1` is clicked and its value is `1`, it flips itself and the cell directly below it (if within bounds). If the clicked cell is `0`, the rule is **not observed** in this trajectory.

**Supporting Evidence**:
- **Step 1 (H19)**: Clicking `A` (g1, value `1`) flipped `A` (from `1` to `0`) and `D` (from `0` to `1`). `D` is directly below `A`.
- **Step 2 (H19)**: Clicking `H` (g1, value `1`) flipped `H` (from `1` to `0`). No cell below `H` exists, so only `H` changed.

**Application**: For any `g1` cell, if its value is `1`, flip itself and the cell below (if within bounds). If the value is `0`, the effect is **unknown** from this data.

---

## Glyph g2
**Rule**: **No observed transitions** for `g2` in this trajectory. No `g2` cell was clicked, so its rules cannot be determined from the provided data.

**Supporting Evidence**:
- No actions in the trajectory involved clicking `g2` cells (`D`, `E`, `F`). Changes to `g2` cells (e.g., `D` in Step 1) were caused by `g1` clicks, not by `g2` rules.

**Application**: Cannot infer transition rules for `g2` from this trajectory. Further observations are required.

---

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked and its value is `0`, it flips itself. If the value is `1`, the effect is **not observed** in this trajectory.

**Supporting Evidence**:
- **Step 3 (H19)**: Clicking `I` (g3, value `0`) flipped `I` (from `0` to `1`).
- **Step 4 (H19)**: Clicking `B` (g3, value `0`) flipped `B` (from `0` to `1`).

**Application**: For any `g3` cell, if its value is `0`, flip itself. If the value is `1`, the effect is **unknown** from this data.

---

## Summary
- **g1**: Flips itself and the cell below (if exists) when clicked on `1`.
- **g2**: No data; rules unknown.
- **g3**: Flips itself when clicked on `0`.  
**Unresolved Cases**: Effects of `g1` on `0`, `g2` in all cases, and `g3` on `1` remain undetermined.
</trajectory_skill>

<trajectory_skill id="H20">


# State-Transition Rules for Glyphs in Instance P02

## Glyph g1
**Evidence:**  
- Clicking **A (g1)** when it was **1** (before: `100010000`) caused it to flip to **0** and its **down neighbor D** (from **0** to **1**).  
- Clicking **F (g1)** when it was **0** (before: `010110100`) caused it to flip to **1** with no other changes.  

**Rule:**  
When a **g1** cell is clicked:  
- If the original value is **1**, it flips to **0**, and its **down neighbor** flips (if within bounds).  
- If the original value is **0**, it flips to **1** with no neighbor changes.  

**Application:**  
To apply this rule, check the original value of the clicked **g1** cell. If **1**, toggle itself and its **down neighbor**. If **0**, toggle only itself.  

---

## Glyph g2
**Evidence:**  
- Clicking **C (g2)** when it was **1** (before: `101010000`) caused it to flip to **0**.  
- Clicking **D (g2)** when it was **1** (before: `000110000`) caused it to flip to **0**.  
- Clicking **D (g2)** when it was **0** (before: `010010000`) caused it to flip to **1**.  

**Rule:**  
When a **g2** cell is clicked, it **toggles itself** regardless of its original value. No neighbors are affected.  

**Application:**  
To apply this rule, toggle the clicked **g2** cell's value. No changes to neighbors.  

---

## Glyph g3
**Evidence:**  
- Clicking **G (g3)** when it was **1** (before: `101010110`) caused it to flip to **0**.  
- Clicking **G (g3)** when it was **0** (before: `010110000`) caused it to flip to **1**.  
- Clicking **B (g3)** when it was **1** (before: `010010000`) caused **no change**.  

**Rule:**  
The rule for **g3** is **inconclusive** due to conflicting observations.  
- Clicking **g3** on **1** sometimes toggles the cell (e.g., G in step 1) and sometimes does not (e.g., B in step 5).  
- Clicking **g3** on **0** consistently toggles the cell (e.g., G in step 7).  

**Application:**  
Assume clicking **g3** toggles itself if the original value is **0**, but behavior for **1** is uncertain. Further data is needed to resolve this ambiguity.  

---

### Summary  
- **g1** toggles itself and its down neighbor if original value is **1**, otherwise toggles only itself.  
- **g2** toggles itself unconditionally.  
- **g3** toggles itself when original value is **0**, but behavior for **1** is inconsistent and requires further testing.  

**Unresolved Case:** The behavior of **g3** when clicked on **1** remains unclear due to conflicting observations (steps 1 and 5).
</trajectory_skill>