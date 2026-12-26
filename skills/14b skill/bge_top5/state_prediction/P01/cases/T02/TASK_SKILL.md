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

<trajectory_skill id="H14">


# Skill for Instance P01

## Glyph g1
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1) and affects **no neighbors**.  
**Evidence:**  
- Clicking **I** (g1, value 0) in step 1 flipped I to 1 (no neighbor changes).  
- Clicking **H** (g1, value 1) in step 2 flipped H to 0 (no neighbor changes).  
- Clicking **I** (g1, value 1) in step 7 flipped I to 0 (no neighbor changes).  
- Clicking **H** (g1, value 1) in step 8 flipped H to 0 (no neighbor changes).  

**Application:** When a g1 cell is clicked, flip its value only.  

---

## Glyph g2
**Rule:** Clicking a g2 cell **with value 1** toggles its value and the **right neighbor** (cell to the immediate right). If the neighbor is at the board boundary, it is **not affected**.  
**Evidence:**  
- Clicking **G** (g2, value 1) in step 3 flipped G (1→0) and right neighbor **H** (0→1).  
- Clicking **E** (g2, value 1) in step 4 flipped E (1→0) and right neighbor **F** (1→0).  

**Unresolved Case:** No observations of g2 clicked on 0.  
**Application:** If a g2 cell is 1, flip it and its right neighbor. If the right neighbor is out-of-bounds, only flip the g2 cell.  

---

## Glyph g3
**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1) and affects **no neighbors**.  
**Evidence:**  
- Clicking **D** (g3, value 1) in step 5 flipped D (1→0) (no neighbor changes).  
- Clicking **C** (g3, value 0) in step 6 flipped C (0→1) (no neighbor changes).  

**Application:** When a g3 cell is clicked, flip its value only.  

---

## Summary
- **g1** and **g3** always toggle only the clicked cell.  
- **g2** toggles the clicked cell and its right neighbor **only when the clicked cell is 1**.  
- **Unresolved:** The effect of clicking g2 on 0 is not observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P01

## Glyph g1 Rules
**Observations:**
- Clicking g1 (A, H, I) on **0** flips the clicked cell and its **up neighbor** (if exists).  
  - Example: Clicking I (g1) on 0 flipped I (0→1) and its up neighbor E (1→0).  
  - Example: Clicking A (g1) on 0 flipped A (0→1) (no up neighbor, so only A changed).  
- Clicking g1 on **1** flips the clicked cell only.  
  - Example: Clicking A (g1) on 1 flipped A (1→0).  

**Application:**  
When clicking a g1 cell:  
- If the cell is **0**, flip it and its **up neighbor** (if within bounds).  
- If the cell is **1**, flip it only.  

---

## Glyph g2 Rules
**Observations:**
- Clicking g2 (E, F, G) on **0** has **no effect**.  
  - Example: Clicking G (g2) on 0 left the board unchanged.  
- Clicking g2 on **1** flips the clicked cell and its **right neighbor** (if exists).  
  - Example: Clicking E (g2) on 1 flipped E (1→0) and its right neighbor F (0→1).  

**Application:**  
When clicking a g2 cell:  
- If the cell is **0**, do nothing.  
- If the cell is **1**, flip it and its **right neighbor** (if within bounds).  

---

## Glyph g3 Rules
**Observations:**
- Clicking g3 (B, C, D) on **0** flips the clicked cell.  
  - Example: Clicking C (g3) on 0 flipped C (0→1).  
  - Example: Clicking B (g3) on 0 flipped B (0→1).  
- Clicking g3 on **1** has **no effect**.  
  - Example: Clicking B (g3) on 1 left the board unchanged.  

**Application:**  
When clicking a g3 cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, do nothing.  

---

## Unresolved Cases
- **g1's "up neighbor" rule** applies only to the observed positions (e.g., I→E, A→none). No data confirms other neighbor directions (e.g., left, right, down).  
- **g2's "right neighbor" rule** applies to E→F. No data confirms if other positions (e.g., G→none) behave similarly.  
- **g3's behavior** is fully confirmed for 0 and 1.  

**Note:** Rules apply to any board with the same glyph layout. Boundary clipping is enforced (e.g., no up neighbor for top row, no right neighbor for rightmost column).
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Instance P01

## Glyph g1
**Rule:** Clicking a g1 cell flips its value (0→1 or 1→0).  
**Supporting Evidence:**  
- **Trajectory H19, Step 2:** Clicking A (g1, value 1) flipped it to 0.  
- **Trajectory H19, Step 5:** Clicking H (g1, value 1) flipped it to 0.  
- **Trajectory H19, Step 6:** Clicking A (g1, value 0) flipped it to 1.  
- **Trajectory H19, Step 7:** Clicking I (g1, value 0) flipped it to 1.  
**Application:** When a g1 cell is clicked, its value is toggled regardless of its original state. No neighbor changes are affected.

---

## Glyph g2
**Rule:**  
- If a g2 cell is **0** when clicked, it flips to 1.  
- If a g2 cell is **1** when clicked, it flips to 0 and its **right neighbor** also flips to 0.  
**Supporting Evidence:**  
- **Trajectory H19, Step 3:** Clicking E (g2, value 1) flipped E to 0 and F (right neighbor) to 0.  
- **Trajectory H19, Step 8:** Clicking G (g2, value 0) flipped G to 1 (no neighbor changes).  
**Application:**  
- For a g2 cell:  
  - Check its original value.  
  - If 0: Flip the cell.  
  - If 1: Flip the cell and its right neighbor (if within bounds).  

---

## Glyph g3
**Rule:**  
- If a g3 cell is **0** when clicked, it flips to 1.  
- If a g3 cell is **1** when clicked, the effect is **unobserved** in the provided data.  
**Supporting Evidence:**  
- **Trajectory H19, Step 1:** Clicking B (g3, value 0) flipped it to 1.  
- **Trajectory H19, Step 4:** Clicking D (g3, value 0) flipped it to 1.  
**Application:**  
- For a g3 cell:  
  - If 0: Flip the cell.  
  - If 1: **Unknown** (no data available to determine behavior).  

---

**Unresolved Cases:**  
- The effect of clicking a g3 cell with value 1 remains undetermined due to lack of observed data.  
- All other rules are supported by the provided trajectory.
</trajectory_skill>