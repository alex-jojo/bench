<trajectory_skill id="H08">


# Skill for Instance P05: Glyph Transition Rules

## Glyph g1
**Evidence**:  
- Clicked on **H** (g1) when its value was **1**. Result: **H** flipped to **0** (self only).  
- No observations for g1 when clicked on **0**.  

**Rule**:  
- If a **g1** cell is clicked and its original value is **1**, it flips **itself**.  
- **Uncertainty**: The rule for g1 when clicked on **0** is untested and unknown.  

**Application**:  
- Click a **g1** cell. If its original value is **1**, flip it. If **0**, no change (or unknown behavior).  

---

## Glyph g2
**Evidence**:  
- Clicked on **A** (g2) when its value was **1**. Result: **A** flipped to **0** (self only).  
- Clicked on **G** (g2) when its value was **0**. Result: **G** flipped to **1** (self only).  

**Rule**:  
- Regardless of original value (**0** or **1**), a **g2** cell flips **itself** when clicked.  

**Application**:  
- Click any **g2** cell. Flip it **unconditionally** (regardless of its original state).  

---

## Glyph g3
**Evidence**:  
- Clicked on **E** (g3) when its value was **1**. Result: **E** and **F** flipped (self and right neighbor).  
- Clicked on **I** (g3) when its value was **0**. Result: **I** flipped (self only).  

**Rule**:  
- If a **g3** cell is clicked:  
  - **When original value is 1**: Flip **itself** and the **right neighbor**.  
  - **When original value is 0**: Flip **itself** only.  

**Application**:  
- Click a **g3** cell. If its original value is **1**, flip it and the cell to its **right**. If **0**, flip it only. Clip at board boundaries (e.g., rightmost column has no right neighbor).  

---

## Summary of Rules  
- **g1**: Flip self only if clicked on **1** (untested for **0**).  
- **g2**: Always flip self.  
- **g3**: Flip self and right neighbor if clicked on **1**; flip self only if clicked on **0**.  

**Unresolved Case**: The behavior of **g1** when clicked on **0** is not determined by the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P05

#### Glyph g1
**Evidence:**
- Clicking g1 when it was **1** (step 2: H) flipped the clicked cell to **0** with no neighbor changes.
- Clicking g1 when it was **0** (step 5: F) flipped the clicked cell to **1** and the **down neighbor** (I) from **1 → 0**.
- Clicking g1 when it was **0** (step 4: B) showed **no change**, contradicting the pattern. This may indicate an untested case or a boundary condition.

**Rule:**
- **When clicked is 1**: Flip the clicked cell (self).
- **When clicked is 0**: Flip the clicked cell and the **down neighbor** (if it exists).

**Application:**
- Identify the clicked cell's value.
- If **1**, flip the cell.
- If **0**, flip the cell and its **down neighbor** (clip at boundaries).

---

#### Glyph g2
**Evidence:**
- Clicking g2 when it was **0** (step 1: C) flipped it to **1**.
- Clicking g2 when it was **0** (step 3: C) showed **no change**, conflicting with the prior pattern.

**Rule:**
- **When clicked is 0**: Flip the clicked cell (self).
- **When clicked is 1**: Unclear (no evidence provided).

**Application:**
- If the clicked cell is **0**, flip it.
- If the clicked cell is **1**, no rule is confirmed (unresolved case).

---

#### Glyph g3
**Evidence:**
- Clicking g3 when it was **1** (step 6: D) flipped it to **0** and the **right neighbor** (E) from **1 → 0**.

**Rule:**
- **When clicked is 1**: Flip the clicked cell and the **right neighbor** (if it exists).

**Application:**
- Identify the clicked cell's value.
- If **1**, flip the cell and its **right neighbor** (clip at boundaries).

---

### Summary
- **g1**: Flip self on **1**, self + down neighbor on **0** (step 4 may be an exception).
- **g2**: Flip self on **0** (step 3 contradiction unresolved).
- **g3**: Flip self + right neighbor on **1**.

**Unresolved Cases:**
- g2's behavior when clicked is **1**.
- g1's behavior in step 4 (no change on 0-click).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance P05

#### Glyph g1
**Evidence:**
- Clicking **F** (g1, value 0) in step 3 flipped **F** (self) and **I** (down neighbor) from 0 to 1.  
- The clicked cell was 0, and the down neighbor (I) was 0. The effect was:  
  - **Self**: 0 → 1 (flip).  
  - **Down neighbor**: 0 → 1 (flip).  

**Rule:**  
When a **g1** cell is clicked and its original value is **0**, it flips **self** and the **down neighbor** (if within bounds). The neighbor’s final value is the inverse of its original value.  

**Application:**  
- Identify the clicked g1 cell.  
- If the clicked cell is **0**, flip it to **1**.  
- Flip the **down neighbor** (row +1, same column) to the inverse of its original value.  

**Uncertainty:**  
No observations exist for g1 clicked on **1**. The rule for this case is untested.

---

#### Glyph g2
**Evidence:**
- Clicking **G** (g2, value 1) in step 1 flipped **G** from 1 → 0.  
- Clicking **A** (g2, value 1) in step 2 flipped **A** from 1 → 0.  

**Rule:**  
When a **g2** cell is clicked and its original value is **1**, it flips **self** only. No neighbors are affected.  

**Application:**  
- Identify the clicked g2 cell.  
- If the clicked cell is **1**, flip it to **0**.  
- Leave all neighbors unchanged.  

**Uncertainty:**  
No observations exist for g2 clicked on **0**. The rule for this case is untested.

---

#### Glyph g3
**Evidence:**
- Clicking **I** (g3, value 1) in step 4 flipped **I** from 1 → 0.  

**Rule:**  
When a **g3** cell is clicked and its original value is **1**, it flips **self** only. No neighbors are affected.  

**Application:**  
- Identify the clicked g3 cell.  
- If the clicked cell is **1**, flip it to **0**.  
- Leave all neighbors unchanged.  

**Uncertainty:**  
No observations exist for g3 clicked on **0**. The rule for this case is untested.

---

### Summary
- **g1**: Flips self and down neighbor when clicked on **0** (observed in step 3).  
- **g2**: Flips self when clicked on **1** (observed in steps 1 and 2).  
- **g3**: Flips self when clicked on **1** (observed in step 4).  
- **Unresolved Cases**: Rules for glyphs clicked on **0** (g2, g3) and g1 clicked on **1** are untested in this trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P05

#### Glyph g1
**Observed Effects:**
- **Step 1 (click B, 0 → 1):** Clicked cell (B) flips from 0 to 1. Neighbor E (directly below B) flips from 1 to 0.
- **Step 3 (click F, 0 → 1):** Clicked cell (F) flips from 0 to 1. Neighbor E (left of F) flips from 0 to 1, and neighbor I (below F) flips from 0 to 1.
- **Step 5 (click H, 0 → 0):** No change. H was 0, and no neighbors flipped.

**Inferred Rule:**  
When a **g1** cell is clicked and its value is **0**, it flips **itself** and the **cell directly below** (if within bounds). However, in **Step 3**, clicking F (row 2, column 3) also flipped the **left neighbor (E)**, which contradicts this rule. This inconsistency suggests the rule may involve **left and below** neighbors when applicable, but further data is needed to confirm. The **no change in Step 5** (H at row 3, column 2) aligns with the "below" rule, as there is no cell below H.

**Application:**  
- Click a g1 cell with value 0.  
- Flip the clicked cell and the cell **directly below** (if within bounds).  
- If the clicked cell is in the bottom row, only the cell itself is flipped.  
- **Uncertainty:** Step 3's effect on E (left neighbor) may indicate additional neighbors are affected, but this is unconfirmed.

---

#### Glyph g2
**Observed Effect:**
- **Step 2 (click A, 0 → 1):** Clicked cell (A) flips from 0 to 1. No neighbors change.

**Inferred Rule:**  
When a **g2** cell is clicked and its value is **0**, it flips **only itself**. No neighbors are affected.

**Application:**  
- Click a g2 cell with value 0.  
- Flip the clicked cell only.  
- No changes to neighbors.  

---

#### Glyph g3
**Observed Effect:**
- **Step 4 (click D, 0 → 1):** Clicked cell (D) flips from 0 to 1. No neighbors change.

**Inferred Rule:**  
When a **g3** cell is clicked and its value is **0**, it flips **only itself**. No neighbors are affected.

**Application:**  
- Click a g3 cell with value 0.  
- Flip the clicked cell only.  
- No changes to neighbors.  

---

### Summary
- **g1** flips itself and the cell below (if within bounds) when clicked 0. Uncertainty remains about additional neighbors (e.g., left in Step 3).  
- **g2** and **g3** flip only the clicked cell when clicked 0.  
- **Unresolved Cases:** g1's effect on left neighbors (Step 3) and the lack of change in Step 5 (H) require further validation.  

**Cited Trajectory IDs:** H17 (Steps 1, 2, 3, 4, 5).
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P05

---

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked and its original value is **1**, it **flips to 0**. No neighboring cells are affected.  
- **Evidence**:  
  - In trajectory **H20**, clicking **H** (glyph `g1`, value 1) changed it to **0** (from `101010010` to `101010000`). No other cells changed.  
- **Unresolved Cases**:  
  - The effect of clicking a `g1` cell with value **0** is **untested** in this trajectory.  

---

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked, it **flips its value** (0 ↔ 1). No neighboring cells are affected.  
- **Evidence**:  
  - In trajectory **H20**, clicking **G** (glyph `g2`, value 0) changed it to **1** (from `101010000` to `101010100`).  
  - Clicking **C** (glyph `g2`, value 1) changed it to **0** (from `101010100` to `100010100`).  
  - Re-clicking **G** (glyph `g2`, value 1) changed it to **0** (from `100010100` to `100010000`).  
- **Application**: Flip the clicked cell’s value regardless of its original state.  

---

#### **Glyph g3**
- **Rule**: **No observations** are available in trajectory **H20** to infer the behavior of `g3`.  
- **Unresolved Cases**:  
  - No `g3` cells were clicked in the provided trajectory. Their rules cannot be determined from this data.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** for that glyph:  
   - For `g1`: If the original value is **1**, flip it to **0**.  
   - For `g2`: Flip the value (0 ↔ 1).  
   - For `g3`: **No rule** is known (requires further data).  
4. **Update the board** simultaneously using the original values of all cells.  

**Note**: Rules for `g1` and `g2` are supported by trajectory **H20**. The behavior of `g3` remains undefined in this context.
</trajectory_skill>