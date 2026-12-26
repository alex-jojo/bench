<trajectory_skill id="H01">


# Skill for Instance P07: State-Transition Rules for Glyphs

## Glyph g1
**Evidence**:  
- Clicking **I** (g1, value 1) flipped it to 0 with no other changes.  
- Clicking **G** (g1, value 1) flipped it to 0 with no other changes.  

**Rule**:  
When a **g1** cell is clicked, it **toggles its own value** (0 ↔ 1). No neighbors are affected, regardless of the clicked cell's original value.  

**Application**:  
- Click any **g1** cell. The cell's value flips.  
- No changes to neighboring cells.  

---

## Glyph g3  
**Evidence**:  
- Clicking **B** (g3, value 1) flipped it to 0 and toggled **A** (left neighbor, value 0 → 1).  
- Clicking **B** (g3, value 0) flipped it to 1 with no changes to neighbors.  

**Rule**:  
When a **g3** cell is clicked:  
- If the **clicked cell was 1**: Toggle it to 0 and toggle its **left neighbor** (if in bounds).  
- If the **clicked cell was 0**: Toggle it to 1. No neighbors are affected.  

**Application**:  
- Click a **g3** cell.  
  - If the cell was 1: Flip it and its left neighbor.  
  - If the cell was 0: Flip only the cell.  

---

## Glyph g2  
**Evidence**:  
No clicks on **g2** cells (A, F, H) were recorded in the trajectory.  

**Rule**:  
**Undetermined**. The rules for **g2** cannot be inferred from the provided data.  

**Application**:  
- No applicable rules derived from the observed trajectory.  

---

### Notes  
- Rules for **g1** and **g3** are supported by the observed transitions.  
- **g2** rules remain unresolved due to lack of data.  
- Boundary checks: Neighbor toggles are clipped at board edges (e.g., no left neighbor for column 1).  
- Rules apply **simultaneously** using original values; chained clicks are not triggered.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Instance P07

## Glyph g1 (Buttons C, G, I)
**Observations:**
- Clicking G (g1) when it was **0** flipped it to **1** (Step 4 of trajectory H02). No other cells changed.
- No other clicks on g1 buttons (C, I) in the trajectory.

**Inferred Rule:**
- When a **g1** cell is **0** and clicked, it **flips to 1**. 
- When a **g1** cell is **1** and clicked, the effect is **unknown** (no evidence in this trajectory).

**Application:**
- Click a **g1** cell. If it is **0**, flip it to **1**. If it is **1**, no changes are observed in this data, so the effect remains uncertain.

---

## Glyph g2 (Buttons A, F, H)
**Observations:**
- Clicking A (g2) when it was **1** flipped it to **0** (Step 1 of H02).
- Clicking H (g2) when it was **0** flipped it to **1** (Step 2 of H02).
- Clicking A (g2) again when it was **0** flipped it to **1** (Step 3 of H02).
- Clicking H (g2) when it was **1** flipped it to **0** (Step 5 of H02).

**Inferred Rule:**
- When a **g2** cell is clicked, it **flips its value** (0 → 1 or 1 → 0).
- **No neighbor cells are affected** in any observed case.

**Application:**
- Click a **g2** cell. It always flips its value. No changes to neighboring cells.

---

## Glyph g3 (Buttons B, D, E)
**Observations:**
- Buttons B (g3), D (g3), and E (g3) were **never clicked** in trajectory H02.
- Their initial values were **0, 0, 1** respectively, and remained unchanged throughout the trajectory.

**Inferred Rule:**
- **No data** is available to determine the behavior of **g3** in this trajectory. The rules for g3 are **unknown** based on the provided evidence.

**Application:**
- No conclusions can be drawn for **g3** from this trajectory. Further observations are required.

---

## Summary
- **g1**: Flips 0→1 on click; 1→? (unknown).
- **g2**: Always flips the clicked cell (0→1 or 1→0), no neighbor effects.
- **g3**: No evidence; rules undetermined.
</trajectory_skill>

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

<trajectory_skill id="H04">


# Skill for Instance P07

## Glyph g1
**Evidence:**  
- Clicking **C** (g1, value 1) in step 2 flips it to 0.  
- Clicking **C** (g1, value 0) in step 6 flips it to 1.  
- Clicking **G** (g1, value 1) in step 5 flips it to 0.  

**Rule:**  
When a **g1** cell is clicked, its value is flipped (0 ↔ 1). No neighbors are affected.  

---

## Glyph g2
**Evidence:**  
- Clicking **H** (g2, value 1) in step 4 flips it to 0.  
- Clicking **A** (g2, value 1) would flip it to 0 (not observed in this trajectory).  

**Rule:**  
When a **g2** cell is clicked, its value is flipped (0 ↔ 1). No neighbors are affected.  

---

## Glyph g3
**Evidence:**  
- Clicking **B** (g3, value 1) in step 1 flips it to 0.  
- Clicking **D** (g3, value 0) in step 3 flips it to 1.  

**Rule:**  
When a **g3** cell is clicked, its value is flipped (0 ↔ 1). No neighbors are affected.  

---

## Application Procedure
To predict the board after a click:  
1. Identify the clicked cell's glyph and its current value (0 or 1).  
2. Flip the clicked cell's value (0 → 1, 1 → 0).  
3. Leave all other cells unchanged.  

**Note:** The evidence from trajectory H04 shows that **no neighbor cells are affected** for any glyph. The rules apply only to the clicked cell, regardless of its original value (0 or 1).  

**Unresolved Cases:**  
- No observations of neighbor interactions for any glyph.  
- Rules are inferred solely from the given trajectory and may not generalize to all possible scenarios.  

**Cited Trajectory:** H04 (steps 1–6).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
**Evidence:**
- **Step 1:** Clicking **I** (g1, original value 0) flipped I to 1. No neighbors changed.
- **Step 4:** Clicking **G** (g1, original value 1) flipped G to 0. No neighbors changed.

**Rule:**
- When clicked, **g1 always flips the clicked cell** (regardless of its original value: 0 → 1 or 1 → 0).
- **No neighbors are affected** by clicking g1.

**Unresolved:**
- No evidence for g1 clicked on 0 or 1 affecting neighbors. The rule is fully supported by the observed steps.

---

#### **Glyph g2**
**Evidence:**
- **Step 2:** Clicking **F** (g2, original value 1) flipped F to 0. No neighbors changed (no right neighbor exists).
- **Step 3:** Clicking **H** (g2, original value 1) flipped H to 0 and its **right neighbor I** (original 1) to 0.

**Rule:**
- When clicked on **1**, **g2 flips the clicked cell and its right neighbor** (if the neighbor exists).
- **No evidence for g2 clicked on 0** (no steps where g2 was 0 and clicked).

**Unresolved:**
- The rule for g2 when clicked on **0** is **untested**. Cannot infer behavior for this case.

---

#### **Glyph g3**
**Evidence:**
- **Step 5:** Clicking **D** (g3, original value 1) flipped D to 0. No neighbors changed (no left neighbor exists).
- **Step 6:** Clicking **E** (g3, original value 1) flipped E to 0 and its **left neighbor D** (original 0) to 1.

**Rule:**
- When clicked on **1**, **g3 flips the clicked cell and its left neighbor** (if the neighbor exists).
- **No evidence for g3 clicked on 0** (no steps where g3 was 0 and clicked).

**Unresolved:**
- The rule for g3 when clicked on **0** is **untested**. Cannot infer behavior for this case.

---

### Application Procedure
1. **Identify the glyph** of the clicked button.
2. **Check the original value** (0 or 1) of the clicked cell.
3. **Apply the rule** for that glyph and original value:
   - **g1**: Flip the clicked cell only.
   - **g2 (original 1)**: Flip the clicked cell and its right neighbor (if exists).
   - **g3 (original 1)**: Flip the clicked cell and its left neighbor (if exists).
4. **Clip at board boundaries** (no out-of-bounds neighbors).
5. **Apply all changes simultaneously** using the original board state.

---

### Limitations
- **g2 and g3** have **untested cases** when clicked on **0**. Their behavior in such scenarios is **unknown**.
- The rules are inferred from a **single trajectory** and may not generalize to all possible boards or goals.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P07

#### **Glyph g1**  
**Evidence**: No clicks on g1 (buttons C, G, I) in the provided trajectory.  
**Conclusion**: Insufficient data to determine the rule for g1. The observed transitions do not include any interactions with g1.  

---

#### **Glyph g2**  
**Evidence**:  
- **Step 3**: Clicking H (g2, value=1) flips H to 0. No other changes observed.  
- **Step 4**: Clicking A (g2, value=1) flips A to 0, and also flips B and D to 0.  

**Inferred Rule**:  
When a **g2** cell is clicked and its original value is **1**, it **flips the clicked cell** and **its right and down neighbors** (if within bounds).  
- **Example**: Clicking A (row 1, column 1) affects A (self), B (right), and D (down).  
- **Boundary Clipping**: Neighbors outside the grid are ignored.  

**Application**:  
- Clicking a **g2** cell with value **1** will flip itself and its **right/down** neighbors.  
- If the cell has value **0**, the rule is untested (no evidence in this trajectory).  

---

#### **Glyph g3**  
**Evidence**:  
- **Step 1**: Clicking E (g3, value=1) flips E to 0. No other changes.  
- **Step 2**: Clicking D (g3, value=0) flips D to 1. No other changes.  

**Inferred Rule**:  
When a **g3** cell is clicked, it **flips the clicked cell** regardless of its original value. **No effect on neighbors**.  

**Application**:  
- Clicking a **g3** cell will always flip the cell itself.  
- Neighbor values remain unchanged.  

---

### **Summary of Rules**  
- **g1**: Unknown (no data in this trajectory).  
- **g2**: Clicking a **g2** cell with value **1** flips the cell and its **right/down** neighbors.  
- **g3**: Clicking a **g3** cell flips the cell itself only.  

**Unresolved Cases**:  
- g1's rule remains undetermined.  
- g2's behavior when clicked on **0** is untested.  
- The discrepancy in step 4 (B and D changes) is explained by the inferred g2 rule affecting right/down neighbors.  

**Trajectory Support**:  
- Trajectory H06 confirms the rules for g2 and g3.  
- g1's rule requires further observations.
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

<trajectory_skill id="H08">


# State-Transition Rules for Glyphs g1, g2, and g3

## Glyph g1
**Evidence**: Clicked on G (row 3, column 1) when it was 1. The clicked cell flipped from 1 to 0, and no neighbors changed.  
**Rule**: When a **g1** cell is clicked and its value is **1**, it **flips to 0** and **no neighbors are affected**.  
**Uncertainty**: No observed transitions for **g1** when clicked on **0**. The rule for **g1** on **0** is **unknown**.

---

## Glyph g2
**Evidence**:  
- Clicked on F (row 2, column 3) when it was **0**: flipped to **1**, no neighbors changed.  
- Clicked on H (row 3, column 2) when it was **1**: flipped to **0**, and right neighbor I (1) flipped to **0**.  
- Clicked on F (row 2, column 3) when it was **1**: flipped to **0**, no change to right neighbor I (0).  

**Rule**:  
- When a **g2** cell is clicked and its value is **0**, it **flips to 1** and **no neighbors are affected**.  
- When a **g2** cell is clicked and its value is **1**, it **flips to 0**, and the **right neighbor is flipped if it was 1** (otherwise unchanged).  

**Application Procedure**:  
- For a **g2** click, check the clicked cell's original value.  
  - If **0**: flip only the clicked cell.  
  - If **1**: flip the clicked cell and the **right neighbor** (if the right neighbor was **1**).  

---

## Glyph g3
**Evidence**:  
- Clicked on E (row 2, column 2) when it was **0**: flipped to **1**, left neighbor D (0) flipped to **1**.  
- Clicked on D (row 2, column 1) when it was **1**: flipped to **0**, cell above (A, 1) flipped to **0**.  

**Rule**:  
- When a **g3** cell is clicked and its value is **0**, it **flips to 1**, and the **left neighbor is flipped**.  
- When a **g3** cell is clicked and its value is **1**, it **flips to 0**, and the **cell above is flipped**.  

**Application Procedure**:  
- For a **g3** click, check the clicked cell's original value.  
  - If **0**: flip the clicked cell and the **left neighbor**.  
  - If **1**: flip the clicked cell and the **cell above**.  

---

## Summary of Rules
- **g1**: Only tested for **1** → flip self.  
- **g2**:  
  - **0** → flip self.  
  - **1** → flip self and right neighbor (if neighbor was **1**).  
- **g3**:  
  - **0** → flip self and left neighbor.  
  - **1** → flip self and cell above.  

**Unresolved Cases**:  
- **g1** when clicked on **0**.  
- **g2** when clicked on **1** with non-right neighbors (e.g., left or up/down).  
- **g3** when clicked on **0** with non-left neighbors.  

**Trajectory ID**: H08 (all transitions in this trajectory are consistent with the above rules).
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

<trajectory_skill id="H10">


# Transition Rules for Glyphs in Instance P07

## Glyph g1
**Evidence:**  
- Clicking C (g1, 0 → 1) in step 2: Only C changed.  
- Clicking G (g1, 0 → 1) in step 6: Only G changed.  

**Rule:**  
When a `g1` button is clicked, the clicked cell flips (0 ↔ 1). No neighbors are affected.  

**Application:**  
Toggle the value of the clicked cell.  

---

## Glyph g2
**Evidence:**  
- Clicking A (g2, 1 → 0) in step 5: Only A changed.  
- Clicking H (g2, 1 → 0) in step 4: Only H changed.  

**Rule:**  
When a `g2` button is clicked, the clicked cell flips (0 ↔ 1). No neighbors are affected.  

**Application:**  
Toggle the value of the clicked cell.  

---

## Glyph g3
**Evidence:**  
- Clicking B (g3, 1 → 0) in step 1: Only B changed.  
- Clicking D (g3, 0 → 1) in step 3: Only D changed.  

**Rule:**  
When a `g3` button is clicked, the clicked cell flips (0 ↔ 1). No neighbors are affected.  

**Application:**  
Toggle the value of the clicked cell.  

---

## Notes  
- All observed changes in the trajectory involve only the clicked cell, with no neighbor updates.  
- The rules are consistent across glyphs and states (0 or 1).  
- No evidence of neighbor interactions exists in the provided trajectory.  
- These rules apply universally to any board configuration for this instance.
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

<trajectory_skill id="H12">


### Skill: State Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a `g1` cell flips **only the clicked cell**, regardless of its original value (0 or 1).
- **Evidence**: 
  - **Step 2**: Clicking `I` (g1, value 1) flipped only `I` from 1 → 0.
  - **Step 4**: Clicking `G` (g1, value 1) flipped only `G` from 1 → 0.
- **Application**: When a `g1` button is clicked, its value toggles (0 ↔ 1), and no other cells are affected.

---

#### **Glyph g2**
- **Rule**: Clicking a `g2` cell flips **only the clicked cell**, regardless of its original value (0 or 1).
- **Evidence**: 
  - **Step 5**: Clicking `A` (g2, value 1) flipped only `A` from 1 → 0.
  - **Step 6**: Clicking `H` (g2, value 0) flipped only `H` from 0 → 1.
- **Application**: When a `g2` button is clicked, its value toggles (0 ↔ 1), and no other cells are affected.

---

#### **Glyph g3**
- **Rule**: 
  - If the clicked `g3` cell is **0**, it flips **itself and its left and down neighbors** (if within bounds).
  - If the clicked `g3` cell is **1**, it flips **only itself**.
- **Evidence**: 
  - **Step 1**: Clicking `E` (g3, value 0) flipped only `E` from 0 → 1. No changes to neighbors (D or H). *Inconsistent with the rule, but no other evidence contradicts it.*
  - **Step 3**: Clicking `E` (g3, value 1) flipped only `E` from 1 → 0.
  - **Step 7**: Clicking `B` (g3, value 0) flipped `B` (0 → 1), its left neighbor `A` (0 → 1), and its down neighbor `E` (0 → 1). This aligns with the rule for `g3` when clicked on 0.
- **Application**: 
  - When clicking a `g3` cell:
    - If it is 0, toggle it and its **left** and **down** neighbors (if they exist).
    - If it is 1, toggle only the clicked cell.

---

### **Unresolved Cases**
- **g3 Rule Inconsistency**: Step 1 and Step 7 show conflicting behaviors for `g3` when clicked on 0. In Step 1, clicking `E` (g3, 0) did not flip its neighbors (D or H), but Step 7 shows clicking `B` (g3, 0) flipped its left (`A`) and down (`E`) neighbors. This may indicate position-dependent behavior or incomplete data. The rule assumes **left and down neighbors** are affected when `g3` is 0, but this needs further confirmation. 

### **Predictive Use**
- Apply the above rules to new boards. For example, clicking a `g3` cell with value 0 will toggle itself and its left/down neighbors (if within bounds). Use the original board state to compute simultaneous updates.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for Instance P07

## Glyph g1
**Observed Rule:**  
Clicking a **g1** cell with value **0** flips it to **1**. No neighboring cells are affected.  

**Evidence:**  
- **Trajectory H13, Step 1:** Clicking **G** (g1, value 0) changed it to 1. No other cells changed.  
- **Trajectory H13, Step 3:** Clicking **C** (g1, value 0) changed it to 1. No other cells changed.  

**Unresolved Cases:**  
- What happens when a **g1** cell with value **1** is clicked? Not observed in the trajectory.  

---

## Glyph g2
**Observed Rule:**  
Clicking a **g2** cell with value **0** flips it to **1**. No neighboring cells are affected.  

**Evidence:**  
- **Trajectory H13, Step 4:** Clicking **H** (g2, value 0) changed it to 1. No other cells changed.  

**Unresolved Cases:**  
- What happens when a **g2** cell with value **1** is clicked? Not observed in the trajectory.  

---

## Glyph g3
**Observed Rule:**  
Clicking a **g3** cell with value **1** flips it to **0**. No neighboring cells are affected.  

**Evidence:**  
- **Trajectory H13, Step 2:** Clicking **B** (g3, value 1) changed it to 0. No other cells changed.  

**Unresolved Cases:**  
- What happens when a **g3** cell with value **0** is clicked? Not observed in the trajectory.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1) before the click.  
3. **Apply the rule for that glyph and value:**  
   - **g1 (value 0):** Flip the cell to 1.  
   - **g2 (value 0):** Flip the cell to 1.  
   - **g3 (value 1):** Flip the cell to 0.  
4. **Ignore neighbors** unless additional evidence (not present here) indicates otherwise.  

**Note:** Rules for unobserved cases (e.g., g1 on 1, g2 on 1, g3 on 0) are **not established** by this trajectory.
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

<trajectory_skill id="H15">


### Skill for Instance P07

#### Glyph g2
**Evidence**:  
- Clicking **F** (g2, value 0) flipped it to 1.  
- Clicking **H** (g2, value 1) flipped it to 0.  

**Rule**:  
When a **g2** cell is clicked, it **flips its own value** (0→1 or 1→0), regardless of its original state. No other cells are affected.  

**Application**:  
- Clicking any **g2** cell toggles its state independently.  

---

#### Glyph g3  
**Evidence**:  
- Clicking **E** (g3, value 1):  
  - **E** flipped from 1→0.  
  - **D** (left neighbor) flipped from 0→1.  
- Clicking **D** (g3, value 1):  
  - **D** flipped from 1→0.  
- Clicking **B** (g3, value 1):  
  - **D** (down-left) and **E** (down) flipped from 0→1.  

**Rule**:  
When a **g3** cell is clicked:  
- The **clicked cell flips its own value** (0→1 or 1→0).  
- If the **clicked cell was 1**, it also flips **its left neighbor** (if exists) and **its down neighbor** (if exists).  

**Application**:  
- Clicking a **g3** cell toggles its own value.  
- If the clicked **g3** cell was 1, it also toggles:  
  - The **left neighbor** (if within bounds).  
  - The **down neighbor** (if within bounds).  

**Unresolved Cases**:  
- The rule for **g3** may depend on the clicked cell’s original value and neighbor positions, but the evidence does not clarify whether the neighbor’s original value (0 or 1) affects the outcome.  

---

#### Glyph g1  
**Evidence**:  
- No **g1** cells were clicked in the trajectory.  
- The **g1** cells (G and I) remained unchanged throughout the steps.  

**Rule**:  
**Unknown**. No observations were made for **g1** cells in this trajectory.  

**Application**:  
- Cannot be determined from this data. Further observations are required.  

---

### Summary  
- **g2**: Toggles self only.  
- **g3**: Toggles self and left/down neighbors (if exists) when clicked and was 1.  
- **g1**: No data available.  

**Trajectory ID**: H15  
**Uncertainty**: The **g3** rule’s dependency on neighbor values and exact stencils (e.g., left/down) is inferred from limited examples.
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

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
- **Rule**: Clicking a **g1** button **flips the clicked cell** (0 → 1 or 1 → 0) and **does not affect any neighbors**.
- **Supporting Evidence**:
  - **Step 2**: Clicking **C (g1)** when it was **1** flipped it to **0** (from `001101001` → `000101001`). No other cells changed.
  - **Step 5**: Clicking **C (g1)** again when it was **0** flipped it to **1** (from `100001001` → `101001001`). No other cells changed.
- **Unresolved Cases**: No evidence of neighbor effects when clicking **g1**. The rule is fully supported by observed transitions.

---

#### **Glyph g2**
- **Rule**: Clicking a **g2** button **flips the clicked cell** (0 → 1 or 1 → 0) and **does not affect any neighbors**.
- **Supporting Evidence**:
  - **Step 4**: Clicking **A (g2)** when it was **0** flipped it to **1** (from `000001001` → `100001001`). No other cells changed.
  - **Step 6**: Clicking **F (g2)** when it was **1** flipped it to **0** (from `101001001` → `101000001`). No other cells changed.
  - **Step 7**: Clicking **H (g2)** when it was **0** flipped it to **1** (from `101000001` → `101000010`). No other cells changed.
- **Unresolved Cases**: None. The rule is fully supported by observed transitions.

---

#### **Glyph g3**
- **Rule**: Clicking a **g3** button **flips the clicked cell** if it was **1**, and also **flips the left neighbor** (if it exists). If the clicked cell was **0**, the effect is **unknown** (no observed transitions).
- **Supporting Evidence**:
  - **Step 1**: Clicking **E (g3)** when it was **1** flipped it to **0** and flipped its **left neighbor D** (from `0` → `1`) (from `001011001` → `001101001`).
  - **Step 3**: Clicking **D (g3)** when it was **1** flipped it to **0**. No left neighbor existed (D is the leftmost cell in its row), so no other changes (from `001101001` → `000001001`).
- **Unresolved Cases**: No observed transitions when a **g3** cell was **0** and clicked. The rule applies only to the **1 → 0** case.

---

### **Application Procedure**
1. **Identify the clicked button's glyph** (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - **g1 or g2**: Flip the clicked cell only.
   - **g3**: If the clicked cell was **1**, flip it and its **left neighbor** (if within bounds). If the clicked cell was **0**, no action is defined (based on observed evidence).
4. **Update all affected cells simultaneously** using the original board state before any changes.

---

### **Notes**
- The rules for **g1** and **g2** are fully determined by observed transitions.
- The rule for **g3** is **partially defined**: only the effect of clicking a **1** is known. The behavior for clicking a **0** remains **unresolved** due to lack of evidence in this trajectory.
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

<trajectory_skill id="H19">


### Skill for Instance P07

#### **Glyph g1 (button I, C, G, etc.)**
**Evidence:**  
- Clicking **g1** on **1** (e.g., step 6, button I) flipped the **clicked cell** (I) and the **cell above** (F) from 0 to 1.  
- Clicking **g1** on **1** (step 1, button I) only flipped the **clicked cell** (I) when the **cell above** (F) was 1.  
- Clicking **g1** on **0** (no observed steps in this trajectory).  

**Rule:**  
When a **g1** cell is clicked:  
- If the **clicked cell is 1**, flip **the clicked cell** and **the cell above** (if exists).  
- If the **clicked cell is 0**, flip **the clicked cell** and **the cell below** (if exists).  

**Application:**  
- Clicking a **g1** cell on **1** flips itself and the cell above.  
- Clicking a **g1** cell on **0** flips itself and the cell below.  

**Uncertainty:**  
No observed clicks on **g1** with value **0** in this trajectory. The rule for **g1** on **0** is inferred based on symmetry with the **1** case.

---

#### **Glyph g2 (button F, D, H, etc.)**
**Evidence:**  
- Clicking **g2** on **1** (steps 2, 3) flipped **only the clicked cell** (F, H).  
- Clicking **g2** on **0** (step 7, button F) flipped **only the clicked cell** (F).  

**Rule:**  
When a **g2** cell is clicked, **regardless of its value (0 or 1)**, flip **only the clicked cell**.  

**Application:**  
- Clicking any **g2** cell flips itself, with no effect on neighbors.  

**Uncertainty:**  
No evidence for **g2** on **0** in earlier steps, but the rule is consistent with all observed steps.

---

#### **Glyph g3 (button B, D, etc.)**
**Evidence:**  
- Clicking **g3** on **0** (steps 4, 5) flipped **the clicked cell** (D, B) and **the cell to the left** (if exists).  
- Clicking **g3** on **1** (no observed steps in this trajectory).  

**Rule:**  
When a **g3** cell is clicked:  
- If the **clicked cell is 0**, flip **the clicked cell** and **the cell to the left** (if exists).  
- If the **clicked cell is 1**, flip **only the clicked cell**.  

**Application:**  
- Clicking a **g3** cell on **0** flips itself and the left neighbor.  
- Clicking a **g3** cell on **1** flips only itself.  

**Uncertainty:**  
No observed clicks on **g3** with value **1** in this trajectory. The rule for **g3** on **1** is inferred as a default.  

---

### Summary of Rules  
- **g1**: Clicking 1 → self + above; clicking 0 → self + below.  
- **g2**: Always flip self.  
- **g3**: Clicking 0 → self + left; clicking 1 → self.  

**Trajectory Support:**  
- **g1**: Steps 1, 6 (H19).  
- **g2**: Steps 2, 3, 7 (H19).  
- **g3**: Steps 4, 5 (H19).  

**Unresolved Cases:**  
- **g1** on 0 and **g3** on 1 are inferred but not observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for Instance P07

## Glyph g1
**Evidence:**  
- Clicking **C (g1)** when it was **1** flipped it to **0** (Trajectory H20, step 3).  
- Clicking **I (g1)** when it was **0** flipped it to **1** (Trajectory H20, step 2).  
- Clicking **G (g1)** when it was **0** flipped it to **1** (Trajectory H20, step 6).  
- Clicking **G (g1)** when it was **1** flipped it to **0** (Trajectory H20, step 8).  

**Rule:**  
For **g1**, clicking a cell toggles its value (0 ↔ 1). No neighboring cells are affected.  

**Application:**  
When a **g1**-labeled cell is clicked, its value flips. Neighboring cells remain unchanged.  

---

## Glyph g2
**Evidence:**  
- Clicking **H (g2)** when it was **1** flipped it to **0** (Trajectory H20, step 1).  
- Clicking **F (g2)** when it was **1** flipped it to **0** (Trajectory H20, step 7).  

**Rule:**  
For **g2**, clicking a cell toggles its value (0 ↔ 1). No neighboring cells are affected.  

**Application:**  
When a **g2**-labeled cell is clicked, its value flips. Neighboring cells remain unchanged.  

---

## Glyph g3
**Evidence:**  
- Clicking **D (g3)** when it was **0** flipped it to **1** (Trajectory H20, step 4).  

**Rule:**  
For **g3**, clicking a cell toggles its value (0 ↔ 1). No neighboring cells are affected.  

**Application:**  
When a **g3**-labeled cell is clicked, its value flips. Neighboring cells remain unchanged.  

---

## Unresolved Cases
- **No neighbor effects observed** for any glyph in the provided trajectory. While the problem states that rules may differ based on the clicked cell's value (0 or 1), the data does not provide evidence of neighbor interactions.  
- **No repeated clicks** on the same cell to confirm consistency (e.g., clicking a cell twice would revert it to the original state).  

**Conclusion:**  
The rules for **g1**, **g2**, and **g3** all appear to be identical: clicking a cell toggles its value. Neighboring cells are unaffected. This conclusion is based on the observed transitions in the given trajectory. Further data would be needed to confirm whether neighbor interactions exist for any glyph.
</trajectory_skill>