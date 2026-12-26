<trajectory_skill id="H01">


# State-Transition Rules for Instance P03

## Glyph g1
**Evidence**: Clicking buttons with glyph g1 (B, H, I) in the trajectory only flips the clicked cell.  
- **Step 3**: Clicking I (g1, value 1) → I becomes 0.  
- **Step 5**: Clicking H (g1, value 1) → H becomes 0.  
**Rule**: Clicking a g1 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Glyph g2
**Evidence**: Clicking buttons with glyph g2 (A, C, F) only flips the clicked cell.  
- **Step 4**: Clicking C (g2, value 0) → C becomes 1.  
**Rule**: Clicking a g2 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Glyph g3
**Evidence**: Clicking buttons with glyph g3 (D, E, G) only flips the clicked cell.  
- **Step 1**: Clicking E (g3, value 1) → E becomes 0.  
- **Step 2**: Clicking G (g3, value 0) → G becomes 1.  
- **Step 7**: Clicking D (g3, value 1) → D becomes 0.  
**Rule**: Clicking a g3 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Application Procedure
For any button click:  
1. Identify the glyph of the clicked cell.  
2. Flip the value of the clicked cell (0 ↔ 1).  
3. No other cells are modified.  

**Uncertainty**: The observed data does not provide evidence of neighbor effects for any glyph. Rules involving neighbors remain untested.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill for Instance P03

## Glyph g1
**Evidence:**  
- **Click on 0 (Step 2):** Clicking B (g1, value 0) flipped only the clicked cell (B).  
- **Click on 1 (Step 3):** Clicking B (g1, value 1) flipped the clicked cell (B) and its right neighbor (C).  

**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **0**, flip only the clicked cell.  
- If the cell is **1**, flip the clicked cell and its **right neighbor**.  

**Application:**  
Identify the clicked cell's value. If 0, flip only it. If 1, flip it and the right neighbor.  

---

## Glyph g2
**Evidence:**  
- **Click on 1 (Step 4):** Clicking C (g2, value 1) flipped the clicked cell (C) and its **left neighbor** (B).  

**Rule:**  
When a **g2** cell is clicked:  
- If the cell is **1**, flip the clicked cell and its **left neighbor**.  

**Unresolved:**  
No observations for clicking a **g2** cell with value **0**.  

**Application:**  
If the clicked cell is **1**, flip it and the left neighbor. For **0**, the rule is unknown.  

---

## Glyph g3
**Evidence:**  
- **Click on 0 (Step 1):** Clicking E (g3, value 0) flipped only the clicked cell (E).  

**Rule:**  
When a **g3** cell is clicked:  
- If the cell is **0**, flip only the clicked cell.  

**Unresolved:**  
No observations for clicking a **g3** cell with value **1**.  

**Application:**  
If the clicked cell is **0**, flip only it. For **1**, the rule is unknown.  

---

**Summary:**  
Rules for **g1** and **g2** are partially determined from observed transitions. **g3** has only one observed case. Unresolved cases (e.g., g2 on 0, g3 on 1) cannot be confirmed with the provided data. Apply known rules strictly, and avoid assumptions for untested scenarios.  

**Trajectory Evidence:**  
- **g1:** H11 Steps 2–3.  
- **g2:** H11 Step 4.  
- **g3:** H11 Step 1.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P03

## Glyph g1
**Rule:** When a g1 cell is clicked and its original value is **1**, the **clicked cell flips** and its **down and right neighbors** also flip.  
**Evidence:**  
- Trajectory H15, Step 5: Clicking **B (g1)** (original value 1) flipped **B** (1→0), **E** (0→1), and **C** (1→0).  
- No data exists for g1 clicked on 0.  

**Application:**  
- If a g1 cell is **1**, flip the cell and its **down and right neighbors** (if within bounds).  
- If a g1 cell is **0**, the effect is **untested** and unknown.

---

## Glyph g2
**Rule:** When a g2 cell is clicked, the **clicked cell flips**. **No neighbors are affected**, regardless of the original value.  
**Evidence:**  
- Trajectory H15, Step 1: Clicking **A (g2)** (original 1) flipped **A** (1→0).  
- Step 3: Clicking **F (g2)** (original 0) flipped **F** (0→1).  
- Step 4: Clicking **C (g2)** (original 1) flipped **C** (1→0).  

**Application:**  
- Flip the **clicked cell only** (no neighbor changes).  

---

## Glyph g3
**Rule:** When a g3 cell is clicked, the **clicked cell flips**. **No neighbors are affected**, regardless of the original value.  
**Evidence:**  
- Trajectory H15, Step 2: Clicking **E (g3)** (original 1) flipped **E** (1→0).  

**Application:**  
- Flip the **clicked cell only** (no neighbor changes).  

---

## Notes
- **Unresolved Cases:**  
  - g1's behavior when clicked on 0 is **untested**.  
  - g2 and g3's rules are **confirmed** for both 0 and 1 based on observed flips.  
- **Boundary Handling:** Neighbors outside the grid (e.g., top row, leftmost column) are **ignored**.  
- **Simultaneous Updates:** All changes are applied using the **original board state** before the click.  

This skill can be used to predict board states after a single click on any board with these glyphs.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance P03

#### Glyph g1
**Rule**: Clicking a `g1` cell flips the clicked cell and its **right neighbor** (if within bounds).  
**Evidence**: In trajectory H18, clicking **H** (g1) on a `1` flipped **H** and **I** from `1` to `0`.  
**Application**: When a `g1` cell is clicked, flip the cell itself and its right neighbor. If the right neighbor is out of bounds (e.g., rightmost column), only the clicked cell is flipped.  

#### Glyph g2
**Rule**: Clicking a `g2` cell flips the clicked cell and its **left neighbor** (if within bounds).  
**Evidence**: In trajectory H18, clicking **C** (g2) on a `1` flipped **B** and **C** from `1` to `0`.  
**Application**: When a `g2` cell is clicked, flip the cell itself and its left neighbor. If the left neighbor is out of bounds (e.g., leftmost column), only the clicked cell is flipped.  

#### Glyph g3
**Rule**: Clicking a `g3` cell flips **only the clicked cell**.  
**Evidence**: In trajectory H18, clicking **D** (g3) on a `1` flipped **D** to `0`, and clicking **G** (g3) on a `0` flipped **G** to `1`.  
**Application**: When a `g3` cell is clicked, flip the cell itself. Neighboring cells remain unchanged.  

#### Unresolved Cases
- **g1 and g2**: The rules are inferred from single observations (clicked cells were `1`). The behavior for clicking a `0` is **not confirmed** and may differ.  
- **Boundary Conditions**: Rules for `g1` and `g2` assume neighbors exist. For edge cells, only the clicked cell is flipped.  

#### Summary
Use the above rules to predict board updates. Apply changes simultaneously using the original board state. No chained clicks or boundary clipping beyond neighbor checks.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P03

#### Glyph g1
**Evidence:**  
In trajectory H19, clicking **H** (glyph g1) changed its value from **1 → 0**. No other cells changed.  
- **Rule:** Clicking a **g1** button toggles its own value (0 ↔ 1).  
- **Application:** When a g1 button is clicked, flip its current value. No neighbors are affected.  

#### Glyph g2
**Evidence:**  
In trajectory H19, clicking **A** (glyph g2) changed its value from **0 → 1**. No other cells changed.  
- **Rule:** Clicking a **g2** button toggles its own value (0 ↔ 1).  
- **Application:** When a g2 button is clicked, flip its current value. No neighbors are affected.  

#### Glyph g3
**Evidence:**  
In trajectory H19, clicking **E** (glyph g3) changed its value from **1 → 0**, and clicking **D** (glyph g3) changed its value from **1 → 0**. No other cells changed.  
- **Rule:** Clicking a **g3** button toggles its own value (0 ↔ 1).  
- **Application:** When a g3 button is clicked, flip its current value. No neighbors are affected.  

#### Unresolved Cases
- **Neighbor effects:** The rules for g1, g2, and g3 only involve the clicked cell. No evidence of neighbor interactions in the provided trajectory.  
- **0-click behavior:** No examples of clicking a 0-valued cell for any glyph in the trajectory. The rules for 0-clicks remain untested.  

#### Application Procedure
To predict the board after a click:  
1. Identify the clicked cell's glyph and its current value (0 or 1).  
2. Toggle the clicked cell's value (0 ↔ 1).  
3. Leave all other cells unchanged.  

This skill applies to all boards with glyphs g1, g2, and g3, based on observed transitions in trajectory H19.
</trajectory_skill>