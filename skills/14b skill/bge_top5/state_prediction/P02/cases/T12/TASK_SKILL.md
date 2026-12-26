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