<trajectory_skill id="H01">


# Skill for Instance P01

## Glyph g1
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1) regardless of its original state. No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicking H (g1, 0) flipped it to 1 (no other changes).  
- **Step 2:** Clicking A (g1, 1) flipped it to 0 (no other changes).  
**Application:** When a g1 cell is clicked, toggle its value alone.  

---

## Glyph g2  
**Rule:** Clicking a g2 cell with value 0 toggles it to 1. The effect when the cell is 1 is untested.  
**Evidence:**  
- **Step 3:** Clicking E (g2, 0) flipped it to 1 (no other changes).  
**Application:** If a g2 cell is 0 when clicked, flip it to 1. No changes to neighbors. For cells with value 1, the effect is unknown based on available data.  

---

## Glyph g3  
**Rule:** Clicking a g3 cell with value 1 toggles it to 0 and also toggles its immediate left neighbor (if within bounds). The effect when the cell is 0 is untested.  
**Evidence:**  
- **Step 4:** Clicking D (g3, 1) flipped it to 0 (no left neighbor to affect).  
- **Step 5:** Clicking B (g3, 1) flipped it to 0 and its left neighbor A (0 → 1).  
**Application:** When a g3 cell is clicked and is 1, flip the cell and its left neighbor (if exists). For cells with value 0, the effect is unknown.  

---

## Unresolved Cases  
- **g2 (0):** No observations of g2 cells being clicked when they are 0.  
- **g3 (0):** No observations of g3 cells being clicked when they are 0.  
- **g2 (1):** No observations of g2 cells being clicked when they are 1.  

The rules for glyphs **g2** and **g3** when clicked on 0 are untested. The rule for **g2** when clicked on 1 is also untested. These cases require further observation to confirm.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance P01

#### Glyph g1
**Rule:**  
When a **g1** cell is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Evidence:**  
- In trajectory H10, clicking **I** (g1, value 0) flipped it to 1 (from `110101000` → `110101001`).  
- Clicking **H** (g1, value 0) flipped it to 1 (from `000001001` → `000001011`).  
**Unresolved:**  
- No observations of clicking a **g1** cell with original value **1** (e.g., if it were 1 and clicked, would it flip to 0?).

**Application:**  
Check the clicked cell's original value. If **0**, flip it to **1**. Ignore neighbors.

---

#### Glyph g3
**Rule:**  
When a **g3** cell is clicked and its original value is **1**, it flips to **0**, and its **left neighbor** (if it exists) also flips.  
**Evidence:**  
- Clicking **B** (g3, value 1) flipped **B** and **A** (from `110001001` → `000001001`).  
- Clicking **D** (g3, value 1) flipped **D** only (from `110101001` → `110001001`).  
**Unresolved:**  
- No observations of clicking a **g3** cell with original value **0** (e.g., would it flip itself and the right neighbor?).

**Application:**  
Check the clicked cell's original value. If **1**, flip it to **0** and flip the **left neighbor** (if within bounds).

---

#### Glyph g2
**Rule:**  
When a **g2** cell is clicked and its original value is **1**, it flips to **0**. No neighboring cells are affected.  
**Evidence:**  
- Clicking **F** (g2, value 1) flipped it to **0** (from `000001011` → `000000011`).  
**Unresolved:**  
- No observations of clicking a **g2** cell with original value **0** (e.g., would it flip itself?).

**Application:**  
Check the clicked cell's original value. If **1**, flip it to **0**. Ignore neighbors.

---

### Summary
- **g1** and **g2** rules are supported by single-flip observations when the clicked cell was **0** or **1**, respectively.  
- **g3** exhibits position-dependent neighbor effects when clicked with value **1** (left neighbor).  
- All rules are conditional on the **original value** of the clicked cell.  
- **Unresolved cases** involve clicking **g1**, **g2**, or **g3** cells with unobserved original values (e.g., **1** for g1, **0** for g3/g2).  

Use this skill to predict board transitions for new clicks, applying the above rules while acknowledging uncertainty in untested scenarios.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P01

#### Glyph g1
**Evidence**:  
- Clicking **I** (g1) when it was `0` flipped it to `1` (Trajectory H12, step 5).  
- No other observations of g1 being clicked when it was `1`.  

**Rule**:  
- When a **g1** cell is `0`, clicking it **flips it to `1`**.  
- **Unresolved**: The effect of clicking a **g1** cell that is `1` is not observed in the trajectory.  

---

#### Glyph g2  
**Evidence**:  
- Clicking **E** (g2) when it was `0` flipped it to `1` (Trajectory H12, step 1).  
- No other observations of g2 being clicked when it was `1`.  

**Rule**:  
- When a **g2** cell is `0`, clicking it **flips it to `1`**.  
- **Unresolved**: The effect of clicking a **g2** cell that is `1` is not observed in the trajectory.  

---

#### Glyph g3  
**Evidence**:  
1. **Clicking C (g3) when it was `0`**:  
   - Flipped **C** from `0` to `1` (Trajectory H12, step 3).  
2. **Clicking C (g3) when it was `1`**:  
   - Flipped **C** from `1` to `0` and **B** from `1` to `0` (Trajectory H12, step 4).  
3. **Clicking D (g3) when it was `1`**:  
   - Flipped **D** from `1` to `0` (no left neighbor, so no other changes) (Trajectory H12, step 2).  

**Rule**:  
- When a **g3** cell is `0`, clicking it **flips it to `1`**.  
- When a **g3** cell is `1`, clicking it **flips it to `0`** and **flips its left neighbor** (if it exists) to the opposite of its original value.  

---

### Application Procedure  
1. **For g1 or g2**:  
   - If the clicked cell is `0`, flip it to `1`.  
   - If the clicked cell is `1`, the effect is **unknown** (no evidence).  

2. **For g3**:  
   - If the clicked cell is `0`, flip it to `1`.  
   - If the clicked cell is `1`, flip it to `0` and flip its **left neighbor** (if it exists) to the opposite of its original value.  

**Note**: All changes are applied **simultaneously** using the original board state. Neighbors are clipped at board boundaries (e.g., column 1 has no left neighbor). No chained clicks are triggered.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P01

## Glyph g1
**Rule**:  
When a **g1** cell is clicked:
- If the cell's **original value is 0**, flip the **clicked cell** and its **down neighbor** (if within bounds).  
- If the cell's **original value is 1**, flip only the **clicked cell**.  

**Evidence**:  
- Clicking **H (g1, value 1)** flipped only H (from 1→0).  
- Clicking **A (g1, value 0)** flipped A (0→1) and its down neighbor **D (1→0)**.  

**Uncertainty**:  
No evidence for boundary cases (e.g., clicking a **g1** cell in row 3, column x).  

---

## Glyph g2
**Rule**:  
When a **g2** cell is clicked, **always flip the clicked cell** and its **right neighbor** (if within bounds).  

**Evidence**:  
- Clicking **G (g2, value 1)** flipped G (1→0) and its right neighbor **H (0→1)**.  
- Clicking **E (g2, value 1)** flipped E (1→0) and its right neighbor **F (0→1)**.  
- Clicking **E (g2, value 0)** flipped E (0→1) and its right neighbor **F (1→0)**.  

**Uncertainty**:  
No evidence for boundary cases (e.g., clicking a **g2** cell in column 3).  

---

## Glyph g3
**Rule**:  
When a **g3** cell is clicked, **always flip the clicked cell** and its **right neighbor** (if within bounds).  

**Evidence**:  
- Clicking **D (g3, value 1)** flipped D (1→0) and its right neighbor **E (1→0)**.  

**Uncertainty**:  
Only one observed click for **g3**. No evidence for boundary cases or interactions with 0-values.  

---

## Application Procedure
To predict the board after a click:  
1. Identify the **glyph** of the clicked cell.  
2. Check the **original value** of the clicked cell (0 or 1).  
3. Apply the **glyph-specific rule** (above), **clipping at boundaries**.  
4. Update **all affected cells simultaneously** using the **original board state**.  

**Example**:  
If a **g1** cell in row 2, column 1 (value 0) is clicked:  
- Flip the cell (0→1) and its down neighbor (row 3, column 1).  
- If the down neighbor is out of bounds (e.g., row 3, column 3), only the clicked cell flips.  

**Note**: This skill is derived from the trajectory **H18** and assumes consistency across boards.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P01

#### Glyph g1
**Supporting Evidence:**
- Clicking **H** (g1, value 0) flipped H to 1 (Trajectory H20, step 2).
- Clicking **I** (g1, value 0) flipped I to 1 (Trajectory H20, step 3).
- Clicking **B** (g1, value 0) flipped B to 1 (Trajectory H20, step 4).

**Rule:**
When a **g1** cell is clicked **and its original value is 0**, it flips the **clicked cell only**. The effect does not involve neighbors. No evidence of neighbor changes exists in this trajectory, so the rule for **g1** when the clicked cell is **1** remains **untested**.

**Application:**
If a **g1** cell is clicked and its original value is **0**, flip the cell. If the original value is **1**, the rule is **unknown** based on this data.

---

#### Glyph g2
**Supporting Evidence:**
- Clicking **E** (g2, value 0) flipped E to 1 (Trajectory H20, step 1).

**Rule:**
When a **g2** cell is clicked **and its original value is 0**, it flips the **clicked cell only**. No neighbor changes were observed in this trajectory. The rule for **g2** when the clicked cell is **1** is **untested**.

**Application:**
If a **g2** cell is clicked and its original value is **0**, flip the cell. If the original value is **1**, the effect is **unknown**.

---

#### Glyph g3
**Supporting Evidence:**
- Clicking **B** (g3, value 0) flipped B to 1 (Trajectory H20, step 4).

**Rule:**
When a **g3** cell is clicked **and its original value is 0**, it flips the **clicked cell only**. No neighbor changes were observed in this trajectory. The rule for **g3** when the clicked cell is **1** is **untested**.

**Application:**
If a **g3** cell is clicked and its original value is **0**, flip the cell. If the original value is **1**, the effect is **unknown**.

---

### Summary
All observed transitions involve flipping the **clicked cell only** when the original value is **0**. The rules for **g1**, **g2**, and **g3** are **identical** in this context: **flip the clicked cell when it is 0**. However, the behavior when the clicked cell is **1** is **not determined** by this trajectory. Future observations with **clicked cells of value 1** are needed to complete the rules.
</trajectory_skill>