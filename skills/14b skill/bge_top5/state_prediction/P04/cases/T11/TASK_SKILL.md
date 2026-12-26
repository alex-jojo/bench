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