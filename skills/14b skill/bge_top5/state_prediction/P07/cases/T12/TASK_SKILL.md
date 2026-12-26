<trajectory_skill id="H03">


# Skill for Instance P07

## Glyph g1
**Evidence**:  
- Clicking **G** (g1, value 0) flipped it to 1 (step 2).  
- Clicking **I** (g1, value 1) flipped it to 0 (step 3).  

**Rule**:  
Clicking a **g1** cell **flips its value** (0→1 or 1→0), regardless of its original state. No neighbors are affected.  

**Application**:  
When a **g1** button is clicked, the cell itself toggles its value. Neighboring cells remain unchanged.

---

## Glyph g2
**Evidence**:  
- Clicking **F** (g2, value 1) flipped it to 0 (step 1).  
- Clicking **A** (g2, value 1) flipped it to 0 (step 4).  

**Rule**:  
Clicking a **g2** cell **flips its value** (0→1 or 1→0), regardless of its original state. No neighbors are affected.  

**Application**:  
When a **g2** button is clicked, the cell itself toggles its value. Neighboring cells remain unchanged.

---

## Glyph g3
**Evidence**:  
No recorded clicks on **g3** buttons (B, D, E) in the trajectory. All g3 buttons in the initial state had value 0.  

**Rule**:  
**Unknown**. No observations in the trajectory provide data to infer the transition rule for **g3**.  

**Application**:  
Cannot be determined from the given data. Further experimentation with **g3** buttons is required to identify their behavior.

---

### Summary  
- **g1** and **g2** toggle their own value on click, with no neighbor effects.  
- **g3** rules are **untested** in this trajectory.  
- **Terminal Reward**: The final state (001000110) did not match the goal (001110010), so the reward was 0.  

**Note**: The rules for **g1** and **g2** are consistent with observed transitions. **g3** requires additional data.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill for Instance P07

## Glyph g1
**Rule:** Clicking a `g1` cell flips the clicked cell **regardless of its value** (0→1 or 1→0). No neighbors are affected.  
**Supporting Evidence:**  
- In trajectory H09, clicking `C` (g1, value 0) flipped it to 1. No other cells changed.  
- No other observations of `g1` clicks, but the single example supports a rule of self-flip only.  

**Unresolved Cases:**  
- Only one observed click on `g1`. No evidence for neighbor effects or conditional behavior (e.g., 0 vs. 1).  

---

## Glyph g2
**Rule:** Clicking a `g2` cell flips the clicked cell **regardless of its value** (0→1 or 1→0). No neighbors are affected.  
**Supporting Evidence:**  
- Clicking `F` (g2, value 0) flipped it to 1 (step 1 of H09).  
- Clicking `A` (g2, value 1) flipped it to 0 (step 3 of H09).  
- No neighbor changes in either case.  

**Unresolved Cases:**  
- No evidence of neighbor effects, even for 0 or 1 values.  

---

## Glyph g3
**Rule:**  
- If the clicked `g3` cell is **1**, it flips itself and its **left neighbor** (if within bounds).  
- If the clicked `g3` cell is **0**, it flips only itself.  

**Supporting Evidence:**  
- Clicking `B` (g3, value 1) flipped itself to 0 and its left neighbor `A` (value 1) to 0 (step 2 of H09).  
- Clicking `D` (g3, value 0) flipped only itself to 1 (step 4 of H09).  

**Unresolved Cases:**  
- No evidence for other neighbor interactions (e.g., up, down, right).  
- No examples of clicking `g3` on the leftmost column (e.g., column 1) with value 1 (would left neighbor exist?).  

---

## Application Procedure
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check its value (0 or 1) **before** the click.  
3. Apply the rule for its glyph:  
   - **g1/g2:** Flip only the clicked cell.  
   - **g3:** Flip the clicked cell and its left neighbor (if exists) **only if** the clicked cell was 1.  
4. Update the board **simultaneously** using the original values.  

**Example:**  
If clicking `B` (g3, value 1) on a board with `A=1`, the result is `B=0` and `A=0`.  

**Note:** Rules apply to all boards, but edge cases (e.g., leftmost column for g3) require boundary checks.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P07

#### **Glyph g1 Rules**  
- **Action**: Clicking a **g1** cell **always flips the clicked cell** (0→1 or 1→0).  
- **Neighbors**: No neighboring cells are affected.  
- **Evidence**:  
  - Clicking **G** (g1, 0) flipped it to 1 (Trajectory H11 Step 1).  
  - Clicking **C** (g1, 1) flipped it to 0 (Trajectory H11 Step 3).  
  - Clicking **I** (g1, 0) flipped it to 1 (Trajectory H11 Step 4).  

---

#### **Glyph g2 Rules**  
- **Action**:  
  - If the **clicked cell is 0**, flip the clicked cell and its **right neighbor**.  
  - If the **clicked cell is 1**, flip the clicked cell only.  
- **Neighbors**:  
  - Right neighbor is affected only when the clicked cell is 0.  
- **Evidence**:  
  - Clicking **A** (g2, 1) flipped it to 0 (Trajectory H11 Step 5).  
  - Clicking **H** (g2, 0) flipped it to 1 and its right neighbor **I** from 1 to 0 (Trajectory H11 Step 6).  

---

#### **Glyph g3 Rules**  
- **Action**:  
  - If the **clicked cell is 0**, flip the clicked cell and its **up neighbor**.  
  - If the **clicked cell is 1**, flip the clicked cell and its **left neighbor**.  
- **Neighbors**:  
  - Up or left neighbor is affected only if they exist (i.e., not at board boundaries).  
- **Evidence**:  
  - Clicking **D** (g3, 1) flipped it to 0 (no left neighbor, so only D changed) (Trajectory H11 Step 2).  
  - Clicking **E** (g3, 1) flipped it to 0 and its left neighbor **D** from 0 to 1 (Trajectory H11 Step 7).  
  - Clicking **B** (g3, 0) flipped it to 1 and its up neighbor **A** from 0 to 1 (Trajectory H11 Step 8).  

---

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the value** of the clicked cell (0 or 1).  
3. **Apply the rule** for that glyph and value:  
   - **g1**: Flip the clicked cell only.  
   - **g2**: Flip the clicked cell and its right neighbor if the clicked cell is 0; flip the clicked cell only if it is 1.  
   - **g3**: Flip the clicked cell and its up neighbor if the clicked cell is 0; flip the clicked cell and its left neighbor if it is 1.  
   - **Boundary Handling**: Ignore non-existent neighbors (e.g., left of column 1, up of row 1).  

---

#### **Unresolved Cases**  
- **g3** when clicked on 0 in the top row (no up neighbor): Only the clicked cell is flipped.  
- **g2** when clicked on 0 in the rightmost column (no right neighbor): Only the clicked cell is flipped.  
- **g3** when clicked on 1 in the leftmost column (no left neighbor): Only the clicked cell is flipped.  

These cases are implied by the rules and observed behavior, but not explicitly tested in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance P07

#### **Glyph g1**
- **Observed Behavior**:  
  Clicking a `g1` cell with value **0** flips it to **1**. No other cells change.  
  - **Evidence**:  
    - In step 2 of trajectory H16, clicking `I` (g1, value 0) changed it to 1. No other cells changed.  
  - **Application**:  
    When a `g1` cell is clicked and its original value is **0**, flip it to **1**.  

#### **Glyph g2**
- **Observed Behavior**:  
  Clicking a `g2` cell with value **1** flips it to **0**. No other cells change.  
  - **Evidence**:  
    - In steps 7 and 8 of trajectory H16, clicking `H` and `F` (both g2, value 1) flipped them to 0. No other cells changed.  
  - **Application**:  
    When a `g2` cell is clicked and its original value is **1**, flip it to **0**.  

#### **Glyph g3**
- **Observed Behavior**:  
  - **When clicked on 1**:  
    - Flips the **clicked cell** from 1 to 0.  
    - Also flips the **left neighbor** (if it exists) to the opposite value.  
  - **When clicked on 0**:  
    - **Uncertain**: In one case (step 1), clicking a `g3` cell (value 0) flipped it to 1. In another (step 6), it had no effect. This suggests the rule depends on the **neighbors' original values**, but insufficient data exists to determine the exact condition.  
  - **Evidence**:  
    - **Step 3**: Clicking `B` (g3, value 1) flipped it to 0 and its left neighbor `A` (value 0) to 1.  
    - **Step 1**: Clicking `D` (g3, value 0) flipped it to 1.  
    - **Step 6**: Clicking `D` (g3, value 0) had no effect.  
  - **Application**:  
    - If a `g3` cell is clicked and its original value is **1**, flip it to 0 and flip the **left neighbor** (if it exists).  
    - If clicked on **0**, the effect is **uncertain** and depends on the neighbors' values (e.g., possibly requiring an odd number of 1s in neighbors, but this is speculative).  

---

### **Summary of Uncertainty**
- The rule for `g3` when clicked on **0** is **not fully determined** by the given trajectory. The conflicting results (flip vs. no flip) suggest the rule depends on the **neighbors' original values**, but further data is needed to define the exact condition.  
- All other rules (g1, g2) are supported by consistent observations.  

This skill applies to future tasks involving the same glyphs and board layout. For `g3` on **0**, proceed with caution and re-evaluate if additional observations are available.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance P07

#### **Glyph g1**  
**Evidence**:  
- Clicking **C** (g1) when it was **0** flipped only **C** (step 1 and step 5).  
- Clicking **C** (g1) when it was **1** flipped **C** and **G** (step 3).  
- Clicking **G** (g1) when it was **0** had no effect (step 4).  
- Clicking **I** (g1) when it was **0** flipped **I** (step 2 and step 7).  

**Rule**:  
When a **g1** cell is clicked:  
- If the clicked cell is **0**, flip it.  
- If the clicked cell is **1**, flip it and the cell **two rows below and two columns to the left** (if within bounds).  

**Application**:  
- For a clicked **g1** cell at position (row, col):  
  - If value is **0**, flip it.  
  - If value is **1**, flip it and the cell at (row+2, col-2) (if row+2 ≤ 3 and col-2 ≥ 1).  

---

#### **Glyph g2**  
**Evidence**:  
- Clicking **F** (g2) when it was **1** had no effect (step 6).  

**Rule**:  
When a **g2** cell is clicked:  
- If the clicked cell is **1**, no changes occur.  
- **No data** for when the clicked cell is **0**.  

**Application**:  
- For a clicked **g2** cell at position (row, col):  
  - If value is **1**, do nothing.  
  - If value is **0**, **unknown** behavior (not observed in this trajectory).  

---

#### **Glyph g3**  
**Evidence**:  
- No clicks on **g3** buttons (**B, D, E**) in the provided trajectory.  

**Rule**:  
- **No observed data** to infer rules for **g3**.  

**Application**:  
- Cannot determine transition rules for **g3** based on this trajectory.  

---

### Summary  
- **g1**: Flips itself on 0; flips itself and (row+2, col-2) on 1.  
- **g2**: No effect on 1; 0 behavior unknown.  
- **g3**: No data available.  

**Cited Trajectory**: H18 (steps 1–7).  
**Uncertainty**: Rules for **g2** (0 case) and **g3** are unresolved.
</trajectory_skill>