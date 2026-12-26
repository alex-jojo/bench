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

<trajectory_skill id="H07">


# Skill for Instance P07

## Glyph g1  
**Evidence**:  
- Clicking **I** (g1, value 0) flipped **I** to 1.  
- Clicking **G** (g1, value 0) flipped **G** to 1.  

**Rule**:  
When a **g1** cell is clicked:  
- If the clicked cell is **0**, it **flips to 1**.  
- If the clicked cell is **1**, the behavior is **untested** (no observations).  

**Application**:  
- Check the clicked cell’s value.  
- If **0**, flip it.  
- Ignore neighbors.  

---

## Glyph g2  
**Evidence**:  
- Clicking **F** (g2, value 0) flipped **F** to 1.  

**Rule**:  
When a **g2** cell is clicked:  
- If the clicked cell is **0**, it **flips to 1**.  
- If the clicked cell is **1**, the behavior is **untested** (no observations).  

**Application**:  
- Check the clicked cell’s value.  
- If **0**, flip it.  
- Ignore neighbors.  

---

## Glyph g3  
**Evidence**:  
- Clicking **B** (g3, value 1) flipped **B** to 0 and **A** (left neighbor) to 1.  
- Clicking **E** (g3, value 0) flipped **E** to 1 and **D** (left neighbor) to 1.  

**Rule**:  
When a **g3** cell is clicked:  
- **Always flip the clicked cell**.  
- **Always flip its left neighbor** (if it exists).  

**Application**:  
- Check the clicked cell’s value and its left neighbor (if any).  
- Flip both the clicked cell and its left neighbor **regardless of their original values**.  
- If the clicked cell is in the **leftmost column**, only flip the clicked cell.  

---

## Unresolved Cases  
- **g1** and **g2** rules for **clicked value 1** are **untested**.  
- **g3** behavior for other stencils (e.g., up/down/right) is **not observed**.  

**Trajectory Cited**: H07 (steps 1–5).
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

<trajectory_skill id="H14">


# Transition Rules for Glyphs in Instance P07

## Glyph g1
**Evidence**:  
- **Step 2**: Clicking **I** (g1) when it was `0` flipped it to `1`. No other cells changed.  
- **Observation**: No neighbor changes occurred when clicking g1.  

**Rule**:  
Clicking a `g1` cell toggles its state (0 ↔ 1). **No effect on neighbors**.  

**Uncertainty**:  
No evidence exists for clicking a `g1` cell that is `1`. However, the toggle behavior is inferred from the observed `0 → 1` change.  

---

## Glyph g2  
**Evidence**:  
- **Step 1**: Clicking **F** (g2) when it was `0` flipped it to `1`. No other cells changed.  

**Rule**:  
Clicking a `g2` cell toggles its state (0 ↔ 1). **No effect on neighbors**.  

**Uncertainty**:  
No evidence exists for clicking a `g2` cell that is `1`. The toggle behavior is inferred from the observed `0 → 1` change.  

---

## Glyph g3  
**Evidence**:  
- **Step 3**: Clicking **E** (g3) when it was `0` flipped it to `1`. Neighbors **D** and **H** (both `0`) also flipped to `1`.  
- **Step 4**: Clicking **E** (g3) when it was `1` flipped it to `0`. No neighbors changed.  
- **Step 5**: Clicking **B** (g3) when it was `1` flipped it to `0`. No neighbors changed.  

**Rule**:  
Clicking a `g3` cell toggles its state (0 ↔ 1).  
- **If the clicked cell is `0`**: Flip all **neighbors** that are `0` to `1`.  
- **If the clicked cell is `1`**: No effect on neighbors.  

**Application Procedure**:  
1. Toggle the clicked cell (0 ↔ 1).  
2. If the clicked cell was `0`, check each neighbor:  
   - If the neighbor was `0`, flip it to `1`.  
   - If the neighbor was `1`, leave it unchanged.  
3. Apply changes **simultaneously** using the original board state.  

**Uncertainty**:  
No evidence exists for clicking a `g3` cell that is `0` with neighbors in other states (e.g., `1`). The rule assumes only `0` neighbors are flipped.  

---

## Summary  
- **g1** and **g2** toggle themselves only.  
- **g3** toggles itself and flips `0` neighbors when clicked while `0`.  
- All rules apply **independently of the goal** and **without chained clicks**.  
- Trajectory **H14** provides direct evidence for these rules.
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