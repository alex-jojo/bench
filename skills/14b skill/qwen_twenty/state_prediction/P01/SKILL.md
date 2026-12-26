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

<trajectory_skill id="H02">


### Skill for Instance P01

#### Glyph g1
**Evidence:**
- Clicking **H** (g1) when it was **1** flipped it to **0** (Trajectory H02, Step 1).
- Clicking **A** (g1) when it was **0** flipped it to **1** (Trajectory H02, Step 2).
- Clicking **H** again (g1) when it was **0** flipped it to **1** (Trajectory H02, Step 7).

**Rule:**  
When a **g1** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected. This applies regardless of the clicked cell's original value (0 or 1).  

**Application:**  
To apply the rule for **g1**, simply invert the value of the clicked cell. No changes propagate to neighbors.

---

#### Glyph g2
**Evidence:**
- Clicking **F** (g2) when it was **0** flipped it to **1** (Trajectory H02, Step 5).
- Clicking **G** (g2) when it was **0** flipped it to **1** (Trajectory H02, Step 7).
- Clicking **E** (g2) when it was **1** (not observed in this trajectory) would hypothetically flip it to **0**.

**Rule:**  
When a **g2** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected. This applies regardless of the clicked cell's original value (0 or 1).  

**Application:**  
To apply the rule for **g2**, simply invert the value of the clicked cell. No changes propagate to neighbors.

---

#### Glyph g3
**Evidence:**
- Clicking **B** (g3) when it was **0** flipped it to **1** (Trajectory H02, Step 3).
- Clicking **D** (g3) when it was **1** flipped it to **0** (Trajectory H02, Step 4).
- Clicking **C** (g3) when it was **1** would hypothetically flip it to **0**.

**Rule:**  
When a **g3** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected. This applies regardless of the clicked cell's original value (0 or 1).  

**Application:**  
To apply the rule for **g3**, simply invert the value of the clicked cell. No changes propagate to neighbors.

---

### Summary
All three glyphs (**g1**, **g2**, **g3**) follow the same transition rule: **clicking a cell flips its own value (0 ↔ 1) without affecting neighbors**. This rule applies regardless of the clicked cell's original value (0 or 1) and is consistent across all observed steps in the trajectory. No evidence of neighbor interactions or differing rules for glyphs was found in this data.  

**Unresolved Cases:**  
- The problem statement implies differing rules for glyphs, but the observed data does not support this. Further observations with neighbor changes would be needed to confirm or refute this.  
- The rule for each glyph is currently indistinguishable from the others.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Instance P01

## Glyph g1
**Rule**: When a g1 button is clicked and its value is **0**, it flips to **1**. No other cells are affected.  
**Evidence**:  
- Trajectory H03, Step 2: Clicking A (g1, value 0) flipped A to 1, with no changes to neighbors.  
**Unresolved**: Behavior when g1 is clicked and its value is **1** is not observed in this trajectory.

---

## Glyph g2
**Rule**: When a g2 button is clicked and its value is **0**, it flips to **1**. No other cells are affected.  
**Evidence**:  
- Trajectory H03, Step 4: Clicking E (g2, value 0) flipped E to 1, with no changes to neighbors.  
**Unresolved**: Behavior when g2 is clicked and its value is **1** is not observed in this trajectory.

---

## Glyph g3
**Rule**: When a g3 button is clicked and its value is **1**, it flips to **0**. The **left neighbor** (if it exists) is also flipped.  
**Evidence**:  
- Trajectory H03, Step 1: Clicking D (g3, value 1) flipped D to 0 (no left neighbor, so no further changes).  
- Trajectory H03, Step 3: Clicking C (g3, value 1) flipped C to 0 and its left neighbor B (value 1) to 0.  
**Unresolved**: Behavior when g3 is clicked and its value is **0** is not observed in this trajectory.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell from the layout.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the rule** for that glyph and value:  
   - For **g1 or g2**, if the clicked cell was 0, flip it to 1 and leave all other cells unchanged.  
   - For **g3**, if the clicked cell was 1, flip it to 0 and also flip its **left neighbor** (if it exists).  
4. **Clip changes at board boundaries** (e.g., no left neighbor for leftmost column).  
5. **Apply all changes simultaneously** using the original board state.  

**Note**: Rules for g1, g2, and g3 when clicked cells are 1 (for g1/g2) or 0 (for g3) are not confirmed by this trajectory.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P01

#### Glyph g1
- **Rule**: Clicking a `g1` cell flips the clicked cell only. No neighbors are affected.
- **Evidence**: 
  - Clicking **I** (g1, value 0) flipped it to 1 (Trajectory H04, step 2).
  - Clicking **H** (g1, value 1) flipped it to 0 (Trajectory H04, step 3).
- **Application**: When a `g1` cell is clicked, its value toggles (0→1 or 1→0). Neighboring cells remain unchanged.

#### Glyph g2
- **Rule**: Clicking a `g2` cell flips the clicked cell and the **right neighbor**. The right neighbor is flipped if the clicked cell’s original value is 1; otherwise, it remains unchanged.
- **Evidence**: 
  - Clicking **G** (g2, value 1) flipped it to 0 and its right neighbor **H** (value 0) to 1 (Trajectory H04, step 1).
- **Application**: When a `g2` cell is clicked, the clicked cell toggles. If the clicked cell was 1, its right neighbor also toggles. If the right neighbor is out-of-bounds, it is ignored.

#### Glyph g3
- **Rule**: Clicking a `g3` cell flips the clicked cell only. No neighbors are affected.
- **Evidence**: 
  - Clicking **D** (g3, value 0) flipped it to 1 (Trajectory H04, step 4).
  - Clicking **C** (g3, value 0) flipped it to 1 (Trajectory H04, step 5).
- **Application**: When a `g3` cell is clicked, its value toggles. Neighboring cells remain unchanged.

#### Unresolved Cases
- **g2 with clicked value 0**: No observed case where a `g2` cell was clicked with a 0 value. The rule for `g2` assumes the right neighbor is flipped only if the clicked value is 1, but this remains untested.
- **g1/g3 with neighbor effects**: No evidence suggests `g1` or `g3` affect neighbors. These rules are inferred from the lack of observed neighbor changes during clicks. Alternative explanations (e.g., conditional neighbor effects) cannot be ruled out without further data.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Instance P01: Glyph Transition Rules

## Glyph g1
**Evidence**: Clicking g1 when the cell is 0 flips it to 1 (observed in steps H05.2 and H05.3).  
**Rule**: When a g1 cell is clicked and its original value is 0, it flips to 1. No neighbors are affected.  
**Uncertainty**: The effect of clicking a g1 cell with value 1 is not observed in this trajectory.

## Glyph g2
**Evidence**: Clicking g2 toggles its value regardless of original state (observed in steps H05.1 and H05.4).  
**Rule**: When a g2 cell is clicked, it flips (0→1 or 1→0). No neighbors are affected.  
**Uncertainty**: None—consistent behavior observed across two clicks.

## Glyph g3
**Evidence**: No clicks on g3 cells (B, C, D) in the provided trajectory.  
**Rule**: Insufficient data to determine transition rules for g3.  
**Uncertainty**: Cannot infer behavior for g3 from this trajectory.

## Application Procedure
- **g1**: Flip the clicked cell to 1 if it was 0. No neighbor changes.  
- **g2**: Flip the clicked cell (regardless of current value). No neighbor changes.  
- **g3**: Not applicable in this trajectory. Requires additional observations.  

**Trajectory Cited**: H05 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P01

#### Glyph g1
**Evidence:**  
- Clicking H (g1, value 0) flipped it to 1 (Step 2).  
- Clicking A (g1, value 1) flipped it to 0 (Step 4).  
- Clicking I (g1, value 0) flipped it to 1 (Step 7).  

**Rule:**  
When a **g1** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected.  

**Application:**  
For any **g1** button, clicking it toggles its state. For example, if a **g1** cell is 1, it becomes 0 after a click.  

---

#### Glyph g2
**Evidence:**  
- Clicking G (g2, value 1) flipped it to 0 (Step 3).  
- Clicking E (g2, value 1) would flip it to 0 (untested in this trajectory).  

**Rule:**  
When a **g2** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected.  

**Application:**  
For any **g2** button, clicking it toggles its state. For example, if a **g2** cell is 0, it becomes 1 after a click.  

---

#### Glyph g3
**Evidence:**  
- Clicking D (g3, value 1) flipped it to 0 (Step 1).  
- Clicking B (g3, value 0) flipped it to 1 (Step 5).  

**Rule:**  
When a **g3** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected.  

**Application:**  
For any **g3** button, clicking it toggles its state. For example, if a **g3** cell is 1, it becomes 0 after a click.  

---

### Notes on Uncertainty  
- The rules **do not involve neighbors** based on the provided trajectory. All observed changes only affect the clicked cell.  
- The problem statement allows for neighbor effects, but **no evidence of such behavior** is present in the given data.  
- The rules apply **independently of the goal** and remaining clicks.  

**Example Prediction:**  
If a new board has a **g2** cell at position E (value 1) and it is clicked, the board will update to have E = 0, with all other cells unchanged.
</trajectory_skill>

<trajectory_skill id="H07">


# Transition Rules for Glyphs in Instance P01

## Glyph g1
**Rule:**  
When a cell with glyph `g1` is clicked:
- If the cell's original value is **0**, flip the **clicked cell** only.
- If the cell's original value is **1**, flip the **clicked cell and its right neighbor** (clip at boundaries).

**Evidence:**  
- Clicking `I` (g1, value 0) flipped only `I` from 0 → 1.  
- Clicking `H` (g1, value 0) flipped only `H` from 0 → 1.  
- No observations for `g1` clicked with value 1 (rule for this case is **untested**).

## Glyph g2
**Rule:**  
When a cell with glyph `g2` is clicked:
- If the cell's original value is **1**, flip the **clicked cell and its right neighbor** (clip at boundaries).
- If the cell's original value is **0**, no change occurs (untested).

**Evidence:**  
- Clicking `G` (g2, value 1) flipped `G` (1 → 0) and its right neighbor `H` (1 → 0).  
- No observations for `g2` clicked with value 0 (rule for this case is **untested**).

## Glyph g3
**Rule:**  
When a cell with glyph `g3` is clicked:
- If the cell's original value is **1**, flip the **clicked cell and its left neighbor** (clip at boundaries).
- If the cell's original value is **0**, no change occurs (untested).

**Evidence:**  
- Clicking `C` (g3, value 1) flipped `C` (1 → 0) and its left neighbor `B` (1 → 0).  
- No observations for `g3` clicked with value 0 (rule for this case is **untested**).

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the corresponding rule** for that glyph and value:  
   - For `g1`: Flip the clicked cell if 0; flip it and right neighbor if 1.  
   - For `g2`: Flip the clicked cell and right neighbor if 1.  
   - For `g3`: Flip the clicked cell and left neighbor if 1.  
4. **Clip changes at board boundaries** (e.g., no neighbor beyond edges).  
5. **Apply all changes simultaneously** using the original board state.  

**Uncertainty:**  
Rules for glyphs when clicked with value 0 (g2, g3) and value 1 (g1) are **untested** in this trajectory. Additional observations are needed to confirm these cases.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P01

#### Glyph g1
**Evidence:**
- Trajectory H08, step 3: Clicking I (g1) when it was 1 flipped only I (from 1 to 0). No other cells changed.
- No observed clicks on g1 when it was 0.

**Rule:**
- When a g1 cell is clicked and its original value is **1**, it flips to **0**. No neighboring cells are affected.
- **Uncertainty:** No evidence for g1 behavior when clicked on 0.

#### Glyph g2
**Evidence:**
- Trajectory H08, step 1: Clicking E (g2) when it was 0 flipped only E (from 0 to 1). No neighbors changed.
- Trajectory H08, step 2: Clicking E (g2) when it was 1 flipped E (from 1 to 0) and its **left (D)** and **right (F)** neighbors (from 1 to 0).

**Rule:**
- When a g2 cell is clicked and its original value is **0**, it flips to **1**. No neighbors are affected.
- When a g2 cell is clicked and its original value is **1**, it flips to **0**, and its **left and right** neighbors also flip.

#### Glyph g3
**Evidence:**
- Trajectory H08, step 5: Clicking C (g3) when it was 0 flipped only C (from 0 to 1). No neighbors changed.
- Trajectory H08, step 6: Clicking C (g3) when it was 1 flipped C (from 1 to 0) and its **left neighbor (B)** (from 0 to 1).
- Trajectory H08, step 4: Clicking D (g3) when it was 0 had **no effect**, contradicting the rule derived from step 5.

**Rule:**
- When a g3 cell is clicked and its original value is **0**, it flips to **1**. No neighbors are affected.
- When a g3 cell is clicked and its original value is **1**, it flips to **0**, and its **left** neighbor flips.
- **Uncertainty:** Step 4 (clicking D, g3, 0 → no change) conflicts with step 5 (clicking C, g3, 0 → flip). This discrepancy may indicate a boundary condition or data inconsistency.

#### Application Procedure
- **g1:** Clicking a g1 cell when it is 1 flips it to 0. No neighbors are affected.
- **g2:** Clicking a g2 cell:
  - If it was 0: Flip only the cell.
  - If it was 1: Flip the cell and its left/right neighbors.
- **g3:** Clicking a g3 cell:
  - If it was 0: Flip only the cell.
  - If it was 1: Flip the cell and its left neighbor.
- **Boundary Handling:** Changes are clipped at board boundaries (no out-of-bounds cells). Neighbors are only affected if they exist.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P01

#### Glyph g1
**Observed Behavior:**
- Clicking a **g1** cell with value **0** flips it to **1**, with **no effect on neighbors**.
- No evidence for the effect of clicking a **g1** cell with value **1** (no such clicks in the trajectory).

**Application:**
- When clicking a **g1** cell:
  - If the cell is **0**, flip it to **1**.
  - If the cell is **1**, **unknown** effect (no data in this trajectory).

**Evidence:**
- Trajectory H09: Clicking **I** (g1, value 0) flipped it to 1 (no other changes).
- Trajectory H09: Clicking **H** (g1, value 0) flipped it to 1 (no other changes).

---

#### Glyph g3
**Observed Behavior:**
- Clicking a **g3** cell with value **0** flips it to **1**, with **no effect on neighbors**.
- Clicking a **g3** cell with value **1** flips it to **0** and also flips the **left neighbor** (if it exists) to the opposite value (0→1 or 1→0).

**Application:**
- When clicking a **g3** cell:
  - If the cell is **0**, flip it to **1**.
  - If the cell is **1**, flip it to **0** and flip the **left neighbor** (if it exists) to the opposite value.

**Evidence:**
- Trajectory H09: Clicking **C** (g3, value 0) flipped it to 1 (no other changes).
- Trajectory H09: Clicking **B** (g3, value 1) flipped it to 0 and flipped **A** (left neighbor) from 0→1.
- Trajectory H09: Clicking **C** (g3, value 1) flipped it to 0 and flipped **B** (left neighbor) from 0→1.
- Trajectory H09: Clicking **D** (g3, value 1) flipped it to 0 (no left neighbor, so no neighbor change).

---

#### Glyph g2
**Observed Behavior:**
- **No clicks on g2 cells** in the provided trajectory. No evidence for transition rules.

**Application:**
- **Insufficient data** to determine rules for **g2**. Cannot infer behavior from this trajectory.

**Evidence:**
- Trajectory H09: No clicks on **E**, **F**, or **G** (g2 cells). No observations for g2.

---

### Summary
- **g1**: Flips self on 0. No data for 1.
- **g3**: Flips self on 0; flips self and left neighbor on 1.
- **g2**: No data in this trajectory.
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

<trajectory_skill id="H11">


### Skill for Instance P01

#### Glyph g1  
**Observations**: No clicks on g1 buttons (A, H, I) in the provided trajectory.  
**Evidence**: No recorded interactions with g1.  
**Conclusion**: The transition rules for g1 are **not determined** by this trajectory. Further data is required to infer its behavior.

---

#### Glyph g2  
**Observations**:  
- **Step 5**: Clicking F (g2, value 1) flips F and its **left neighbor E** (from 1→0).  
- **Step 6**: Clicking G (g2, value 1) flips G and its **right neighbor H** (from 0→1).  

**Inferred Rule**:  
When a **g2 button is clicked while it is 1**, it flips itself and the **adjacent neighbor in the direction away from the board edge** (left if on the right edge, right if on the left edge).  

**Application**:  
- If a g2 cell is clicked and is 1, identify the direction of the nearest edge (left/right). Flip the clicked cell and its neighbor in the opposite direction.  
- If the cell is not on an edge, the rule is **not tested** (no data).  

---

#### Glyph g3  
**Observations**:  
- **Step 1**: Clicking D (g3, value 0) flips only D (from 0→1).  
- **Step 2**: Clicking C (g3, value 1) flips C and its **left neighbor B** (from 1→0).  
- **Step 3**: Clicking C (g3, value 0) flips only C (from 0→1).  
- **Step 4**: Clicking D (g3, value 1) flips D and its **right neighbor E** (from 1→0).  

**Inferred Rule**:  
When a **g3 button is clicked**:  
- If it is **0**, only the **clicked cell flips** (self).  
- If it is **1**, it flips itself and the **adjacent neighbor in the direction away from the board edge** (left if on the right edge, right if on the left edge).  

**Application**:  
- For a g3 cell:  
  - Clicking **0** → flip only the clicked cell.  
  - Clicking **1** → flip the clicked cell and the neighbor in the direction away from the edge (left/right).  
- If the cell is in the middle (e.g., column 2), the rule is **not tested** (no data).  

---

### Unresolved Cases  
- **g1**: No observations; rules remain unknown.  
- **g2 and g3**: Edge-based neighbor behavior is inferred, but middle-cell interactions are untested.  
- **Chained effects**: The problem states to apply changes simultaneously and avoid chained clicks, so rules are applied strictly per-click without cascading.  

**Cited Trajectory**: H11 (steps 1–6).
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

<trajectory_skill id="H13">


### Skill for Instance P01

#### Glyph g1
**Evidence**:  
- Clicking A (g1, 0 → 1) flipped only A.  
- Clicking I (g1, 1 → 0) flipped only I.  
- Clicking H (g1, 0 → 1) flipped only H.  

**Rule**:  
When a g1 button is clicked, **flip the clicked cell** (0 ↔ 1). **No neighbors are affected**.  

**Application**:  
- For any g1 cell, clicking it toggles its value.  
- Example: If a g1 cell is 0, it becomes 1. If it is 1, it becomes 0.  

#### Glyph g2
**Evidence**:  
- Clicking E (g2, 0 → 1) flipped only E.  

**Rule**:  
When a g2 button is clicked, **flip the clicked cell** (0 ↔ 1). **No neighbors are affected**.  

**Application**:  
- For any g2 cell, clicking it toggles its value.  
- Example: If a g2 cell is 0, it becomes 1. If it is 1, it becomes 0.  

**Note**: Only one observed click for g2 (when it was 0). No evidence for behavior when g2 is 1.  

#### Glyph g3
**Evidence**:  
- Clicking B (g3, 0 → 1) flipped only B.  
- Clicking D (g3, 1 → 0) flipped only D.  

**Rule**:  
When a g3 button is clicked, **flip the clicked cell** (0 ↔ 1). **No neighbors are affected**.  

**Application**:  
- For any g3 cell, clicking it toggles its value.  
- Example: If a g3 cell is 0, it becomes 1. If it is 1, it becomes 0.  

#### Summary  
All three glyphs (g1, g2, g3) follow the same **self-only** transition rule: clicking a cell toggles its value. No neighbor changes are observed in the trajectory.  

**Uncertainty**:  
- For g2, only one click (when the cell was 0) was observed. The behavior when a g2 cell is 1 is untested.  
- The rules are inferred solely from the provided trajectory. No evidence of neighbor effects exists for any glyph.  

**Predictive Use**:  
To simulate a click on a new board, toggle the clicked cell's value. Apply all changes simultaneously using the original board state. Do not propagate changes to neighbors.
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

<trajectory_skill id="H15">


### Skill for Instance P01

#### Glyph g1
**Observations:**
- Clicking **A (g1)** when it was **1** flipped it to **0** (steps 1 and 8).
- Clicking **H (g1)** when it was **1** had **no effect** (step 3).
- Clicking **H (g1)** when it was **0** had **no effect** (step 6).

**Inferred Rule:**  
When a **g1** button is clicked:
- If the clicked cell is **1**, it flips to **0** (supported by steps 1 and 8).
- If the clicked cell is **0**, it **remains unchanged** (step 6).  
**Uncertainty:** Step 3 contradicts this rule (H=1, no flip). This may indicate boundary conditions or unobserved dependencies, but the evidence for flipping 1→0 is stronger.

#### Glyph g2
**Observations:**
- Clicking **E (g2)** when it was **1** flipped it to **0** (step 2).
- Clicking **F (g2)** when it was **1** flipped it to **0** (step 5).
- Clicking **F (g2)** when it was **1** had **no effect** (step 7).

**Inferred Rule:**  
When a **g2** button is clicked:
- If the clicked cell is **1**, it flips to **0** (steps 2 and 5).  
**Uncertainty:** Step 7 contradicts this rule (F=1, no flip). This may suggest that the rule depends on unobserved factors (e.g., position or neighbor states), but the majority of evidence supports flipping 1→0.

#### Glyph g3
**Observations:**
- Clicking **B (g3)** when it was **0** had **no effect** (step 4).

**Inferred Rule:**  
When a **g3** button is clicked:
- If the clicked cell is **0**, it **remains unchanged**.  
**Uncertainty:** No other observations are available to determine behavior for **1** or neighbor effects. The rule is underdetermined.

---

### Application Procedure
1. **For g1:**  
   - Click a **g1** button. If the cell is **1**, flip it to **0**.  
   - If the cell is **0**, do nothing.  
   - *Note:* Inconsistent behavior observed for some g1 buttons (e.g., H=1, no flip). This may require further validation.

2. **For g2:**  
   - Click a **g2** button. If the cell is **1**, flip it to **0**.  
   - If the cell is **0**, do nothing.  
   - *Note:* Inconsistent behavior observed for some g2 buttons (e.g., F=1, no flip). This may require further validation.

3. **For g3:**  
   - Click a **g3** button. If the cell is **0**, do nothing.  
   - If the cell is **1**, the effect is **unknown** (no observations).  

---

### Summary
- **g1** and **g2** have partial rules based on flipping **1→0** when clicked, but inconsistencies in the data suggest further observations are needed.  
- **g3** has no actionable rule due to insufficient data.  
- **Terminal reward** is **0** in this trajectory, indicating the inferred rules may not align with the goal, but they are grounded in observed transitions.
</trajectory_skill>

<trajectory_skill id="H16">


# State-Transition Rules for Glyphs g1, g2, and g3

## **g1 Rule**
**Evidence:**  
- Clicking A (g1) when it was 1 (trajectory H16, step 4) flipped A from 1 → 0.  
- Clicking A (g1) when it was 0 (trajectory H16, step 6) flipped A from 0 → 1.  
- Clicking C (g3) when it was 0 (step 5) flipped C, but this is for g3, not g1.  

**Rule:**  
When a cell with glyph **g1** is clicked, it **flips itself** (0 ↔ 1) **regardless of its original value**. No neighboring cells are affected.  

**Application:**  
- Clicking any g1 cell toggles its value.  
- **No uncertainty** in this rule based on observed data.  

---

## **g2 Rule**  
**Evidence:**  
- Clicking E (g2) when it was 1 (step 2) flipped E (1 → 0) and its right neighbor F (0 → 1).  
- Clicking F (g2) when it was 1 (step 3) flipped F (1 → 0) but had **no effect on its right neighbor** (out of bounds).  

**Rule:**  
When a cell with glyph **g2** is clicked:  
- If the cell was **1** before the click:  
  - **Flip the clicked cell** (1 → 0).  
  - **Flip the right neighbor** (if it exists, i.e., column < 3 in a 3-column grid).  
- If the cell was **0** before the click:  
  - **Uncertain** (no observed data in this trajectory).  

**Application:**  
- Click a g2 cell:  
  - If it is 1, flip itself and its right neighbor (if in bounds).  
  - If it is 0, **behavior is unknown** (requires further testing).  

---

## **g3 Rule**  
**Evidence:**  
- Clicking D (g3) when it was 0 (step 1) flipped D (0 → 1).  
- Clicking C (g3) when it was 0 (step 5) flipped C (0 → 1).  

**Rule:**  
When a cell with glyph **g3** is clicked:  
- If the cell was **0** before the click:  
  - **Flip the clicked cell** (0 → 1).  
- If the cell was **1** before the click:  
  - **Uncertain** (no observed data in this trajectory).  

**Application:**  
- Click a g3 cell:  
  - If it is 0, flip itself.  
  - If it is 1, **behavior is unknown** (requires further testing).  

---

## **Unresolved Cases**  
- **g2 on 0**: No data in this trajectory.  
- **g3 on 1**: No data in this trajectory.  
- **Chained effects**: Rules apply **simultaneously** using original values; no chained clicks are triggered.  

**Note:** These rules are derived from the observed trajectory H16 and may not generalize without further testing.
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