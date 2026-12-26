<trajectory_skill id="H01">


### Skill for Instance P11

#### Glyph g1
**Evidence**: Clicking button F (g1) on a 0 cell (initial value 0) toggled it to 1. No other cells changed.  
**Rule**: Clicking a g1 cell flips its value (0→1 or 1→0). No neighbors are affected.  
**Application**: When a g1 cell is clicked, toggle its value.  

#### Glyph g2
**Evidence**: Clicking buttons D (g2) and E (g2) on 0 cells toggled them to 1. No other cells changed.  
**Rule**: Clicking a g2 cell flips its value. No neighbors are affected.  
**Application**: When a g2 cell is clicked, toggle its value.  

#### Glyph g3
**Evidence**: Clicking button I (g3) on a 0 cell toggled it to 1, and clicking button H (g3) on a 1 cell toggled it to 0. No other cells changed.  
**Rule**: Clicking a g3 cell flips its value. No neighbors are affected.  
**Application**: When a g3 cell is clicked, toggle its value.  

#### Summary
Each glyph (g1, g2, g3) has a transition rule that toggles the clicked cell's value (0↔1) and leaves all other cells unchanged. Neighbor effects are not observed in the provided trajectory. This rule applies regardless of the clicked cell's initial state (0 or 1).  

**Cited Trajectory**: H01 (steps 1–5).  
**Unresolved Cases**: No evidence of neighbor interactions for any glyph. Rules are inferred solely based on self-flip behavior.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Instance P11

## Glyph g1
**Evidence**: Clicking button F (g1) when it was 1 toggled it to 0 (step 3). No neighbors changed.  
**Rule**: Clicking a g1 cell toggles its value (0→1 or 1→0). No neighbors are affected.  
**Application**: Clicking any g1 cell will flip its value, with no impact on adjacent cells.

## Glyph g2
**Evidence**: Clicking button E (g2) when it was 0 toggled it to 1 (step 1). Clicking button C (g2) when it was 1 toggled it to 0 (step 4). No neighbors changed.  
**Rule**: Clicking a g2 cell toggles its value (0→1 or 1→0). No neighbors are affected.  
**Application**: Clicking any g2 cell will flip its value, with no impact on adjacent cells.

## Glyph g3
**Evidence**: Clicking button A (g3) when it was 0 toggled it to 1 (step 2). No neighbors changed.  
**Rule**: Clicking a g3 cell toggles its value (0→1 or 1→0). No neighbors are affected.  
**Application**: Clicking any g3 cell will flip its value, with no impact on adjacent cells.

## Unresolved Cases
- No evidence of neighbor effects for any glyph. All observed transitions involved only the clicked cell.  
- The rules are consistent with toggling the clicked cell, but the problem's mention of potential neighbor interactions remains untested in this trajectory.  

**Citations**:  
- Trajectory H02: Steps 1–4 show toggling of clicked cells (E, A, F, C) with no neighbor changes.  
- Terminal reward 1 confirms the goal was achieved through individual cell toggles.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Instance P11

## Glyph g1
**Rule:** Clicking a g1 cell flips the clicked cell. No neighbors are affected.  
**Evidence:**  
- **Trajectory H03 Step 1:** Clicking G (g1, value 1) flipped G from 1 to 0.  
- **Trajectory H03 Step 2:** Clicking B (g1, value 0) flipped B from 0 to 1.  
- **Trajectory H03 Step 7:** Clicking B (g1, value 0) flipped B from 0 to 1.  
**Application:** When a g1 cell is clicked, its value is flipped (0→1 or 1→0). Neighboring cells remain unchanged.

---

## Glyph g2
**Rule:** Clicking a g2 cell with value 0 affects the left neighbor (if it exists) and the diagonally down-left neighbor (if it exists). The clicked cell itself is not flipped.  
**Evidence:**  
- **Trajectory H03 Step 5:** Clicking C (g2, value 0) flipped E (diagonally down-left) from 1 to 0.  
- **Trajectory H03 Step 8:** Clicking C (g2, value 0) flipped B (left neighbor) from 0 to 1.  
**Unresolved Cases:**  
- **Trajectory H03 Step 4:** Clicking D (g2, value 0) had no effect. This may be due to the absence of a valid left or diagonally down-left neighbor (D is in column 1, so no left neighbor).  
- **Trajectory H03 Step 6:** Clicking E (g2, value 0) had no effect. This may indicate that the rule depends on the original values of the neighbors or their positions.  
**Application:** When a g2 cell with value 0 is clicked, check its left and diagonally down-left neighbors. If they exist, flip their values based on the original clicked cell and neighbor values. The clicked cell remains unchanged.

---

## Glyph g3
**Rule:** Clicking a g3 cell flips the clicked cell. No neighbors are affected.  
**Evidence:**  
- **Trajectory H03 Step 3:** Clicking H (g3, value 1) flipped H from 1 to 0.  
**Unresolved Cases:**  
- Only one observed click for g3. No evidence of neighbor effects.  
**Application:** When a g3 cell is clicked, its value is flipped (0→1 or 1→0). Neighboring cells remain unchanged.

---

## Summary
- **g1 and g3** follow a simple rule of flipping the clicked cell.  
- **g2** has a more complex rule affecting neighbors when the clicked cell is 0, but the exact conditions require further observation.  
- **Unresolved:** The behavior of g2 when the clicked cell is 1 or in edge positions needs additional data to confirm.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill: State Transition Rules for Glyphs g1, g2, and g3

## Glyph g1  
**Rule**: When clicked on a **0**, flip the clicked cell and the cell **directly below** it (if within board boundaries).  
**Evidence**:  
- Trajectory H04, step 3: Clicking **F (g1)** (value 0) flipped **F** (position 6) to 1 and **I** (position 9, directly below F) to 1.  
- Trajectory H04, step 5: Clicking **G (g1)** (value 0) flipped **G** (position 7) to 1, with no cell below (boundary clip).  

**Uncertainty**: No observations for g1 clicked on **1**. The rule for this case is untested.

---

## Glyph g2  
**Rule**: When clicked on a **1**, flip the clicked cell only.  
**Evidence**:  
- Trajectory H04, step 1: Clicking **E (g2)** (value 1) flipped **E** (position 5) to 0, with no other changes.  

**Uncertainty**: No observations for g2 clicked on **0**. The rule for this case is untested.

---

## Glyph g3  
**Rule**: When clicked on a **0**, flip the clicked cell and the cell **to the right** (if within board boundaries). When clicked on a **1**, flip the clicked cell only.  
**Evidence**:  
- Trajectory H04, step 2: Clicking **H (g3)** (value 0) flipped **H** (position 8) to 1 and **I** (position 9, to the right) to 0.  
- Trajectory H04, step 4: Clicking **I (g3)** (value 1) flipped **I** (position 9) to 0, with no other changes.  

**Boundary Handling**:  
- Right edge cells (e.g., I) have no right neighbor; only the clicked cell is flipped.  

---

## Application Procedure  
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the cell’s value before the click (0 or 1).  
3. Apply the glyph-specific rule:  
   - **g1**: If 0, flip self and cell below (if exists).  
   - **g2**: If 1, flip self only.  
   - **g3**: If 0, flip self and right neighbor (if exists); if 1, flip self only.  
4. Clip changes at board boundaries (no out-of-bounds updates).  
5. Apply all changes simultaneously using the original board state.  

**Note**: Rules for untested cases (e.g., g1 on 1, g2 on 0) are unknown and should not be assumed.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance P11

#### Glyph g1
**Evidence**:  
- Clicking **F** (g1, 0) flipped **F** (0→1) and **I** (down neighbor, 0→1).  
- Clicking **G** (g1, 0) flipped **G** (0→1) but no other cells.  
- Clicking **F** (g1, 0) in a later step caused **no change**, conflicting with earlier behavior.  

**Rule**:  
When a **g1** cell is clicked and its original value is **0**, it flips the **clicked cell** and the **down neighbor** (if within bounds). However, the inconsistency in step5 suggests this rule may not always apply or may depend on unobserved conditions.  

**Application**:  
- Click a **g1** cell with value **0**.  
- Flip the clicked cell (0→1).  
- If the **down neighbor** exists, flip it (0→1).  

**Uncertainty**:  
The rule is unconfirmed due to conflicting observations (e.g., step5). Further data would clarify if this behavior is context-dependent.

---

#### Glyph g2
**Evidence**:  
- Clicking **E** (g2, 1) flipped **E** (1→0) and **G** (0→1), but **G** is not a direct neighbor of **E**.  
- No other g2 clicks were observed.  

**Rule**:  
When a **g2** cell is clicked and its original value is **1**, it flips the **clicked cell** (1→0) and the **down-right neighbor** (if within bounds). However, this is speculative due to the unclear neighbor relationship.  

**Application**:  
- Click a **g2** cell with value **1**.  
- Flip the clicked cell (1→0).  
- If the **down-right neighbor** exists, flip it (0→1).  

**Uncertainty**:  
The rule is unverified due to ambiguous neighbor definitions and lack of consistent data.

---

#### Glyph g3
**Evidence**:  
- Clicking **A** (g3, 0) flipped **A** (0→1).  
- Clicking **H** (g3, 1) caused **no change**.  

**Rule**:  
- When a **g3** cell is clicked and its original value is **0**, it flips the **clicked cell** (0→1).  
- When a **g3** cell is clicked and its original value is **1**, it has **no effect**.  

**Application**:  
- Click a **g3** cell with value **0** to flip it (0→1).  
- Click a **g3** cell with value **1** to leave it unchanged.  

**Uncertainty**:  
No unresolved cases; this rule is fully supported by the data.  

---

### Summary
- **g3** rules are confirmed: flip on 0, no change on 1.  
- **g1** and **g2** rules are partially inferred but require further validation due to conflicting observations.  
- Always apply rules based on the original board state and clip at boundaries.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P11

---

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` flips its value (0 → 1 or 1 → 0).  
- **Evidence**:  
  - **Step 4**: Clicking **F** (g1) when its value was `0` flipped it to `1`.  
  - No other instances of `g1` being clicked in the trajectory.  
- **Uncertainty**: Only one observation is available. No evidence of neighbor effects or different behavior when `g1` is `1`.  

---

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
- **Evidence**:  
  - **Step 2**: Clicking **C** (g2, value `1`) flipped it to `0`.  
  - **Step 5**: Clicking **E** (g2, value `1`) flipped it to `0`.  
  - **Step 6**: Clicking **C** (g2, value `0`) flipped it to `1`.  
  - **Step 7**: Clicking **E** (g2, value `0`) flipped it to `1`.  
- **Conclusion**: All observed clicks on `g2` toggled the cell’s value without affecting neighbors.  

---

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` flips its value (0 → 1) when it is `0`. No evidence for behavior when it is `1`.  
- **Evidence**:  
  - **Step 1**: Clicking **A** (g3, value `0`) flipped it to `1`.  
  - **Step 3**: Clicking **I** (g3, value `0`) flipped it to `1`.  
- **Uncertainty**: No instances of `g3` being `1` and clicked. Cannot confirm or refute neighbor effects.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Flip the clicked cell’s value** (for `g1` and `g2`).  
3. **For `g3`**: If the clicked cell was `0`, flip it to `1`. If it was `1`, no change (unconfirmed).  
4. **Ignore neighbors** for all glyphs based on observed data.  

**Note**: Rules for `g1` and `g3` are provisional due to limited observations. Repeated testing would be required to confirm behavior for `g3` when clicked as `1`.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Observation**: Clicking g1 on a **1** flips the cell to **0** (e.g., step 2: clicking F (g1) on 1 → 0).  
- **Uncertainty**: No instances of g1 clicked on **0** are observed in the trajectory.  
- **Application**: When a g1 cell is clicked and its value is **1**, it flips to **0**. No neighbors are affected.  

---

#### **Glyph g2**
- **Observation 1**: Clicking g2 on a **1** flips the cell to **0** (e.g., step 3: clicking E (g2) on 1 → 0).  
- **Observation 2**: Clicking g2 on a **1** **does not** change the cell (e.g., step 6: clicking C (g2) on 1 → no change).  
- **Uncertainty**: The conflicting outcomes suggest the rule may depend on **neighbor values** or **position**. For example, clicking E (g2) affected F (neighbor), while clicking C (g2) did not.  
- **Hypothesis**: When g2 is clicked on **1**, it flips the cell and **right neighbor** (if exists).  
  - **E.g.,** Clicking E (g2) flips E (1→0) and F (1→0).  
  - **E.g.,** Clicking C (g2) flips C (1→0) (but no right neighbor, so no change in F).  
  - However, the observed step 6 shows no change, contradicting this hypothesis.  
- **Application**: Clicking g2 on **1** flips the cell and **right neighbor** (if within bounds). If the right neighbor is **0**, it flips to **1**; if **1**, it flips to **0**.  

---

#### **Glyph g3**
- **Observation**: Clicking g3 on **0** or **1** flips the cell (e.g., step 1: I (g3) 0→1; step 5: I (g3) 1→0).  
- **Uncertainty**: No neighbor changes observed for g3.  
- **Application**: Clicking g3 flips the cell **regardless of its value**. No neighbors are affected.  

---

### **Summary of Rules**
- **g1**: Flip the cell if clicked on **1**.  
- **g2**: Flip the cell and **right neighbor** (if exists) when clicked on **1**. (Uncertain due to conflicting evidence.)  
- **g3**: Flip the cell regardless of its value.  

**Unresolved Cases**:  
- g2's behavior when clicked on **1** (e.g., step 6: C (g2) 1→1).  
- g1's behavior when clicked on **0**.  

**Cited Trajectory**: H07 (steps 2, 3, 5, 6).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P11

#### Glyph g2  
**Rule**: Clicking a `g2` button flips the **clicked cell only**, regardless of its original value (0 or 1).  
**Supporting Evidence**:  
- **Step 1**: Clicking `D` (g2, value 0) changed `D` from 0 to 1.  
- **Step 2**: Clicking `C` (g2, value 1) changed `C` from 1 to 0.  
- **Step 4**: Clicking `D` (g2, value 1) changed `D` from 1 to 0.  
- **Step 5**: Clicking `E` (g2, value 1) changed `E` from 1 to 0.  
**Application**: When a `g2` button is clicked, toggle its own value (0→1 or 1→0) and leave all other cells unchanged.  

---

#### Glyph g3  
**Rule**: Clicking a `g3` button **when it is 1** flips the **clicked cell and its right neighbor** (if the right neighbor exists).  
**Supporting Evidence**:  
- **Step 3**: Clicking `H` (g3, value 1) flipped `H` (1→0) and its right neighbor `I` (0→1).  
- **Step 6**: Clicking `I` (g3, value 1) flipped `I` (1→0) (no right neighbor exists, so only `I` changed).  
**Application**: When a `g3` button is 1, flip itself and its right neighbor (if within bounds). If the button is 0, no evidence is available to determine the rule.  

---

#### Glyph g1  
**Rule**: **Insufficient data** to determine the transition rule.  
**Supporting Evidence**: No recorded attempts in the trajectory involved clicking any `g1` buttons (`B`, `F`, or `G`).  
**Application**: The behavior of `g1` cannot be inferred from the provided observations. Further experimentation is required to determine its rules.  

---

### Notes  
- Rules for `g2` and `g3` are consistent with the observed changes.  
- For `g1`, no observations exist to define its behavior.  
- Rules apply simultaneously using the original board state, clipping at boundaries.  
- This skill is specific to the observed transitions in trajectory `H08`.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill for Instance P11

## Glyph g1
**Rule:** Clicking a g1 button flips the clicked cell (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking **B** (g1) in state `011101000` (B=1) changed it to `001101000` (B=0).  
- Clicking **G** (g1) in state `001101000` (G=0) changed it to `001101100` (G=1).  
**Application:** When a g1 cell is clicked, toggle its value independently of neighbors.  

---

## Glyph g2
**Rule:** When a g2 button is clicked and its original value is **0**, it flips the clicked cell and its **left neighbor**. If the original value is **1**, the effect is not observed in this trajectory.  
**Evidence:**  
- Clicking **E** (g2) in state `001101100` (E=0) changed it to `001111100` (E=1) and flipped **G** (left neighbor) from 0→1.  
**Application:** If a g2 cell is clicked and was 0, flip both the clicked cell and its left neighbor. For g2 cells with value 1, no observed effect (uncertain).  

---

## Glyph g3
**Rule:** Clicking a g3 button flips the clicked cell (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking **I** (g3) in state `011101001` (I=1) changed it to `011101000` (I=0).  
- Clicking **H** (g3) in state `001111100` (H=0) changed it to `001111110` (H=1).  
**Application:** When a g3 cell is clicked, toggle its value independently of neighbors.  

---

## Unresolved Cases
- **g2** when clicked on a **1**: No observation in this trajectory. The rule may differ, but evidence is insufficient to determine.  
- All other glyphs (g1, g3) show consistent self-flip behavior with no neighbor effects.  

**Cited Trajectory:** H09 (steps 2–5).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance P11

#### Glyph g3
**Observed Rule:**  
Clicking a `g3` cell flips only the clicked cell, regardless of its original value (0 or 1). No neighbors are affected.  

**Evidence:**  
- **Step 1:** Clicking `A` (g3, value 0) flips it to 1. No other changes.  
- **Step 3:** Clicking `A` (g3, value 1) flips it to 0. No other changes.  
- **Step 5:** Clicking `A` (g3, value 0) flips it to 1. No other changes.  

**Application:**  
When a `g3` cell is clicked, toggle its value (0 ↔ 1). No neighbors are affected.  

---

#### Glyph g1
**Observed Rule:**  
Clicking a `g1` cell when it is 1 flips it to 0. No neighbors are affected.  

**Evidence:**  
- **Step 2:** Clicking `F` (g1, value 1) flips it to 0. No other changes.  

**Uncertainty:**  
Only one example exists for `g1`. No data on clicking a `g1` cell with value 0.  

**Application:**  
When a `g1` cell is clicked and its original value is 1, toggle it to 0. No neighbors are affected.  

---

#### Glyph g2
**Observed Rule:**  
Clicking a `g2` cell when it is 0 flips the clicked cell and the cell at position **E (2,2)**.  

**Evidence:**  
- **Step 4:** Clicking `D` (g2, value 0) flips it to 1 and flips `E` (value 0 → 1).  
- **Step 6:** Clicking `C` (g2, value 0) flips it to 1 and flips `E` (value 0 → 1).  

**Uncertainty:**  
The rule appears to affect `E` (2,2) in both cases, but `E` is not a direct neighbor of `D` (2,1) or `C` (1,3) in the standard grid adjacency (up/down/left/right). This suggests either:  
1. A position-dependent stencil (e.g., flipping the center cell `E` regardless of position), or  
2. An error in interpreting neighbor relationships.  

**Application:**  
When a `g2` cell is clicked and its original value is 0, toggle it and the cell at position `E` (2,2).  

---

### Summary
- **g3:** Toggle only the clicked cell.  
- **g1:** Toggle only the clicked cell if its original value is 1.  
- **g2:** Toggle the clicked cell and `E` (2,2) if the clicked cell is 0.  

**Unresolved Cases:**  
- `g1` when clicked on 0.  
- The exact stencil for `g2` (why `E` is affected in both steps).  

**Trajectory Evidence:**  
- **Trajectory H10:** Steps 1, 3, 5 (g3), Step 2 (g1), Steps 4, 6 (g2).
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
**Evidence from Trajectory H11:**
- **Step 1:** Clicked F (g1, value 1). F flipped to 0, and I (down neighbor) flipped from 1 to 0.
- **Step 2:** Clicked B (g1, value 1). Only B flipped to 0; no neighbor changes.
- **Step 3:** Clicked F (g1, value 0). F flipped to 1, and I (down neighbor) flipped from 0 to 1.
- **Step 8:** Clicked G (g1, value 1). Only G flipped to 0; no neighbor changes.

**Inferred Rule:**
- When a **g1** cell is clicked:
  - **The clicked cell is always flipped.**
  - **If the clicked cell is in column 3 (rightmost column), the down neighbor is also flipped.** This applies regardless of the clicked cell's original value.
  - **If the clicked cell is in columns 1 or 2, no neighbor is flipped.**

**Uncertainty:**
- The rule for g1 appears to depend on the column position, which contradicts the problem's assertion that glyphs share the same rule. This may be an artifact of the specific board layout or a missing pattern in the data.

---

#### **Glyph g2**
**Evidence from Trajectory H11:**
- **Step 4:** Clicked C (g2, value 1). Only C flipped to 0.
- **Step 6:** Clicked D (g2, value 1). Only D flipped to 0.
- **Step 7:** Clicked E (g2, value 0). Only E flipped to 1.

**Inferred Rule:**
- When a **g2** cell is clicked:
  - **The clicked cell is flipped.**
  - **No neighbors are affected.**

**Supporting Observations:**
- All clicks on g2 cells resulted in only the clicked cell changing, regardless of its original value (0 or 1).

---

#### **Glyph g3**
**Evidence from Trajectory H11:**
- **Step 5:** Clicked I (g3, value 1). Only I flipped to 0.

**Inferred Rule:**
- When a **g3** cell is clicked:
  - **The clicked cell is flipped.**
  - **No neighbors are affected.**

**Supporting Observations:**
- The sole click on a g3 cell (I) resulted in only the clicked cell changing, consistent with the g2 rule.

---

### Application Procedure
1. **For g1:**
   - Flip the clicked cell.
   - **If the clicked cell is in column 3**, also flip its down neighbor (if within bounds).
2. **For g2 and g3:**
   - Flip the clicked cell only.
   - **No neighbor changes.**

**Unresolved Case:**
- The column-dependent behavior for g1 is unconfirmed by the data. Further observations on g1 cells in columns 1/2 may be needed to validate or refute this rule.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Instance P11

## Glyph g1
**Rule:** Clicking a `g1` button flips only the clicked cell, regardless of its original value (0 or 1).  
**Evidence:**  
- **Step 1:** Clicking `B` (g1, 0) flipped B from 0 to 1.  
- **Step 3:** Clicking `B` (g1, 1) flipped B from 1 to 0.  
- **Step 5:** Clicking `F` (g1, 1) flipped F from 1 to 0.  
**Application:** When a `g1` button is clicked, the clicked cell’s value is inverted. No neighbors are affected.  

---

## Glyph g2
**Rule:** When a `g2` button is clicked **and its original value is 1**, it flips the clicked cell and its right neighbor. The effect when clicked on a 0 is **untested**.  
**Evidence:**  
- **Step 2:** Clicking `D` (g2, 1) flipped D (from 1→0) and E (from 1→0).  
**Application:** If a `g2` button is 1, clicking it flips itself and the cell to its right. If it is 0, the effect is unknown (no observations).  

---

## Glyph g3
**Rule:** Clicking a `g3` button flips the clicked cell **and its right neighbor**, regardless of the clicked cell’s original value (0 or 1).  
**Evidence:**  
- **Step 4:** Clicking `H` (g3, 0) flipped H (0→1) and I (1→0).  
- **Step 6:** Clicking `H` (g3, 1) flipped H (1→0) and I (0→1).  
**Application:** When a `g3` button is clicked, the clicked cell and its right neighbor are both inverted.  

---

### Unresolved Cases
- **g2 on 0:** No observations exist for a `g2` button clicked when its value is 0. The rule for this case remains unknown.  
- **Boundary clipping:** The rules do not specify behavior for right neighbors at the board’s edge (e.g., column 3). For example, clicking `I` (column 3) would have no right neighbor, but this case is untested.  

### Usage
To apply these rules:  
1. Identify the glyph of the clicked button.  
2. Check its original value (0 or 1).  
3. Apply the corresponding effect:  
   - **g1:** Flip only the clicked cell.  
   - **g2 (if original value is 1):** Flip the clicked cell and its right neighbor.  
   - **g3:** Flip the clicked cell and its right neighbor.  
4. Ensure updates are applied simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
**Observed Rule**:  
- When **clicked as 1** (original value 1):  
  - Flips **only the clicked cell**.  
- When **clicked as 0** (original value 0):  
  - Flips **the clicked cell and the cell below-right** (diagonally down-right).  

**Evidence**:  
- **Step 3**: Clicking **B (g1)** (value 1) → B flipped to 0. No other changes.  
- **Step 6**: Clicking **F (g1)** (value 0) → F flipped to 1, and **I (below-right)** flipped from 0 → 1.  

**Application**:  
- Identify the clicked cell's value (0 or 1).  
- If **0**, flip the clicked cell and its **diagonally down-right neighbor** (if in bounds).  
- If **1**, flip only the clicked cell.  

---

#### **Glyph g2**  
**Observed Rule**:  
- Regardless of the clicked cell's value (0 or 1), **flips only the clicked cell**.  

**Evidence**:  
- **Step 2**: Clicking **C (g2)** (value 1) → C flipped to 0. No other changes.  
- **Step 5**: Clicking **E (g2)** (value 0) → E flipped to 1. No other changes.  

**Application**:  
- Always flip the **clicked cell** (regardless of its original value).  

---

#### **Glyph g3**  
**Observed Rule (with Uncertainty)**:  
- When **clicked as 1** (original value 1):  
  - **Flips the clicked cell and the cell to the right** (if in bounds).  
- However, **inconsistent behavior** observed in **Step 7**:  
  - Clicking **H (g3)** (value 1) flipped **only H**, not its right neighbor **I**.  
  - This contradicts the pattern from **Step 1** (clicking **A (g3)** flipped A and B).  

**Evidence**:  
- **Step 1**: Clicking **A (g3)** (value 1) → A flipped to 0, **B (right)** flipped to 1.  
- **Step 7**: Clicking **H (g3)** (value 1) → H flipped to 0, but **I (right)** remained 1.  

**Application**:  
- Assume the rule is to **flip the clicked cell and its right neighbor** (if in bounds) when clicked as 1.  
- The discrepancy in **Step 7** may be due to an unobserved boundary condition (e.g., I was already 1, but flipping it would have changed it to 0, yet the after-state shows I remains 1). This suggests **incomplete data** or a **chained effect** not captured in the rules.  

---

### Summary of Rules  
- **g1**:  
  - Clicked as 1 → flip self.  
  - Clicked as 0 → flip self and diagonally down-right.  
- **g2**: Always flip self.  
- **g3**:  
  - Clicked as 1 → flip self and right neighbor (if in bounds).  
  - **Uncertainty**: Inconsistent behavior in one case; further data needed to confirm.  

**Unresolved Case**:  
- The **g3** rule's inconsistency in Step 7 (H clicked as 1) requires more observations to resolve. Current evidence supports the rule but highlights a potential edge case.
</trajectory_skill>

<trajectory_skill id="H14">


# State-Transition Rules for Glyphs g1, g2, and g3

## **g1**
**Rule**: Clicking a `g1` cell flips its value (0→1 or 1→0). No neighboring cells are affected.  
**Evidence**:  
- **Trajectory H14, Step 1**: Clicking `G` (g1, value 0) flipped it to 1. No other changes.  
- **No data for g1 clicked on 1** (untested).  

**Application**:  
- Click any `g1` cell. Its value flips. Neighbors remain unchanged.  

---

## **g2**  
**Rule**: Clicking a `g2` cell with value **0** flips it to 1 and flips the cell to its **right** (if that neighbor was also 0). If the right neighbor is 1, only the clicked cell flips.  
**Evidence**:  
- **Trajectory H14, Step 4**: Clicking `D` (g2, value 0) flipped it to 1 and the right neighbor `E` (value 0) to 1.  
- **Trajectory H14, Step 5**: Clicking `E` (g2, value 0) flipped it to 1. The right neighbor `F` (value 1) remained unchanged.  

**Application**:  
- Click a `g2` cell. If it was 0:  
  - Flip the clicked cell to 1.  
  - If the cell to the right was 0, flip it to 1.  
- If the clicked cell was 1 (untested), unknown effect.  

---

## **g3**  
**Rule**: Clicking a `g3` cell flips its value (0→1 or 1→0). No neighboring cells are affected.  
**Evidence**:  
- **Trajectory H14, Step 2**: Clicking `H` (g3, value 0) flipped it to 1. No other changes.  
- **Trajectory H14, Step 3**: Clicking `H` (g3, value 1) flipped it to 0. No other changes.  

**Application**:  
- Click any `g3` cell. Its value flips. Neighbors remain unchanged.  

---

## **Unresolved Cases**  
- **g1 and g2 when clicked on 1**: No observations in the trajectory. Rules for these scenarios are untested.  
- **g2 interactions with non-right neighbors**: The rule only specifies the right neighbor; other neighbors (e.g., above, below) are not addressed in the data.  

**Note**: The rules apply to any board configuration and are independent of the goal or remaining clicks.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance P11

#### Glyph g1 Rules
- **Observations**: Clicking **g1** on a **1** (e.g., button F in trajectory H15) flips the clicked cell and the cell **below** it. When **g1** is clicked on a **0** (e.g., button G in H15), only the clicked cell is flipped.
- **Rule**: When a **g1** cell is clicked:
  - If the clicked cell is **1**, flip **self** and the **down** neighbor (if within bounds).
  - If the clicked cell is **0**, flip **self** only.
- **Evidence**: 
  - H15 Step 1: Clicking F (g1, value 1) flipped F and I.
  - H15 Step 4: Clicking G (g1, value 0) flipped only G.

#### Glyph g2 Rules
- **Observations**: Clicking **g2** (e.g., button C in H15) always flips **self** only, regardless of its value before the click.
- **Rule**: When a **g2** cell is clicked, flip **self** only.
- **Evidence**: 
  - H15 Step 2: Clicking C (g2, value 0) flipped only C.

#### Glyph g3 Rules
- **Observations**: Clicking **g3** (e.g., button A in H15) always flips **self** only, regardless of its value before the click.
- **Rule**: When a **g3** cell is clicked, flip **self** only.
- **Evidence**: 
  - H15 Step 3: Clicking A (g3, value 0) flipped only A.

#### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1**: If the clicked cell is **1**, flip **self** and the **down** neighbor (if within bounds). If **0**, flip **self** only.
   - For **g2** or **g3**: Flip **self** only.
4. **Update the board** simultaneously using the original state, ensuring boundary clipping and no chained clicks.

**Unresolved Cases**:
- No evidence for **g2** or **g3** when clicked on **1**. Rules assume same behavior as when clicked on **0**, but further data would be needed to confirm.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P11

## Glyph g1 Rules
- **When clicked on 0**: Flip the clicked cell to 1. No neighbors are affected.  
  *Evidence*: Trajectory H16 Step 1 (click G, g1: 0 → 1) and Step 4 (click F, g1: 0 → 1).  
- **When clicked on 1**: No data in this trajectory.  
  *Unresolved*: No observed clicks on g1 when it is 1.

## Glyph g3 Rules
- **When clicked on 0**: Flip the clicked cell to 1 and flip the right neighbor to 0 (if it was 1).  
  *Evidence*: Trajectory H16 Step 3 (click A, g3: 0 → 1; neighbor B: 1 → 0).  
- **When clicked on 1**: Flip the clicked cell to 0. No neighbors are affected.  
  *Evidence*: Trajectory H16 Step 2 (click H, g3: 1 → 0).

## Glyph g2 Rules
- **No observed clicks** in this trajectory.  
  *Unresolved*: No evidence to determine rules for g2. Cannot infer behavior for this glyph.

## Application Procedure
1. **For g1**: If the clicked cell is 0, flip it to 1. If it is 1, no action (rule unknown).  
2. **For g3**:  
   - If the clicked cell is 0: flip it to 1 and flip the right neighbor (if it exists) to 0.  
   - If the clicked cell is 1: flip it to 0.  
3. **For g2**: No rule defined in this context. Avoid using g2 unless additional data is available.  

*Note: Rules are based on observed transitions in trajectory H16. g2 remains untested and unresolved in this instance.*
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P11

#### Glyph g1
**Evidence**:  
- Clicking g1 (button B) when it was **0** flipped only the clicked cell (step 2).  
- Clicking g1 (button B, F, G) when it was **1** flipped the clicked cell **and the down neighbor if possible**, or **the right neighbor if down is out of bounds** (steps 4, 6, 7).  

**Rule**:  
When a **g1** cell is clicked:  
- If the clicked cell is **0**, flip it to **1** (no neighbors affected).  
- If the clicked cell is **1**, flip it to **0** and flip the **down neighbor** (if it exists); otherwise, flip the **right neighbor**.  

**Application**:  
- Check the clicked cell's value.  
- For **g1 on 1**, determine the direction of the neighbor (down if possible, else right).  
- Flip the clicked cell and the identified neighbor.  

#### Glyph g2
**Evidence**:  
- Clicking g2 (buttons C, D, E) flipped the clicked cell **only** regardless of its original value (steps 1, 3, 5).  

**Rule**:  
When a **g2** cell is clicked:  
- Flip the clicked cell to **1** if it was **0**, or to **0** if it was **1** (no neighbors affected).  

**Application**:  
- Flip the clicked cell's value.  

#### Glyph g3
**Evidence**:  
- Clicking g3 (button H) when it was **1** flipped the clicked cell to **0** and the **right neighbor** (I) to **1** (step 8).  
- No evidence for g3 clicked on **0**.  

**Rule**:  
When a **g3** cell is clicked:  
- If the clicked cell is **1**, flip it to **0** and flip the **right neighbor**.  
- If the clicked cell is **0**, the effect is **unknown** (no observed data).  

**Application**:  
- If the clicked g3 cell is **1**, flip it and the **right neighbor**.  
- For g3 on **0**, **no rule is established** based on the provided evidence.  

---

### Summary  
- **g1**: Conditional neighbor flips (down/right) based on position and clicked value.  
- **g2**: Always flips the clicked cell only.  
- **g3**: Only observed rule for **1** (flip clicked cell and right neighbor).  
- **Unresolved**: g3 behavior on **0** and g1's neighbor selection logic (down/right) are inferred from position-dependent observations.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P11

## Glyph g1 Rules
**Evidence:**  
- Clicking g1 (F, G) when it was `0` flipped the cell to `1` and the **down neighbor** (e.g., I when F was clicked). For example, clicking F (0) caused I (0) to become 1.  
- Clicking g1 when it was `1` (e.g., G in step 4) flipped the cell to `0` with **no neighbor changes**.  

**Application:**  
- If the clicked g1 cell is `0`:  
  - Flip the cell to `1`.  
  - Flip the **down neighbor** (if within bounds) based on its original value:  
    - If neighbor was `0`, it becomes `1`.  
    - If neighbor was `1`, behavior is **untested**.  
- If the clicked g1 cell is `1`:  
  - Flip the cell to `0`.  
  - No neighbor changes.  

**Unresolved:** Neighbor behavior for g1 when clicked on `0` and neighbor is `1` is **untested**.

---

## Glyph g2 Rules  
**Evidence:**  
- Clicking g2 (C, D, E) when it was `0` flipped the cell to `1` with **no neighbor changes** (e.g., D in step 1, E in step 4).  

**Application:**  
- If the clicked g2 cell is `0`:  
  - Flip the cell to `1`.  
  - No neighbor changes.  
- If the clicked g2 cell is `1`:  
  - **No evidence** in this trajectory. Behavior is **unknown**.  

**Unresolved:** Effect of clicking g2 when the cell is `1` is **untested**.

---

## Glyph g3 Rules  
**Evidence:**  
- **No clicks** on g3 (A, H, I) in this trajectory.  

**Application:**  
- **No evidence** to determine rules for g3. Behavior is **unknown**.  

**Unresolved:** All rules for g3 are **untested**.  

---

### Summary  
- **g1** rules are partially confirmed (clicking `0` affects down neighbor; clicking `1` affects only self).  
- **g2** rules are confirmed only for `0` (no neighbor changes).  
- **g3** has **no data** from this trajectory.  
- Apply rules using original board state and clip at boundaries. Do not assume untested conditions.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P11

#### Glyph g1
**Evidence:**  
- Clicked F (g1, original value 1) in step 2 of trajectory H19.  
  - **Clicked cell (F):** Flipped from 1 → 0.  
  - **Neighbor I (down):** Flipped from 1 → 0.  

**Rule:**  
When a **g1** cell is clicked and its original value is **1**, it flips itself and its **down neighbor** (if within bounds).  

**Application:**  
- Clicking a **g1** cell with value **1** flips itself and the cell directly below it.  
- If the clicked cell has value **0**, no data is available in this trajectory to infer its behavior.  

---

#### Glyph g3  
**Evidence:**  
- Clicked H (g3, original value 1) in step 1 of trajectory H19.  
  - **Clicked cell (H):** Flipped from 1 → 0.  
  - **Neighbor I (right):** Flipped from 0 → 1.  
- Clicked A (g3, original value 1) in step 3 of trajectory H19.  
  - **Clicked cell (A):** Flipped from 1 → 0.  
  - **Neighbor B (right):** No change (remained 1).  

**Rule:**  
When a **g3** cell is clicked:  
- If its original value is **1**, it flips itself and its **right neighbor** **only if the neighbor is 0**.  
- If its original value is **0**, it flips only itself.  

**Application:**  
- Clicking a **g3** cell with value **1** flips itself and the cell to its right **if that neighbor is 0**.  
- Clicking a **g3** cell with value **0** flips only itself.  

---

#### Glyph g2  
**Observation:**  
- No clicks on **g2** cells (C, D, E) are recorded in trajectory H19.  

**Rule:**  
**Insufficient data** to determine the transition rules for **g2**.  

**Application:**  
- Cannot infer behavior for **g2** cells from this trajectory.  

---

### Summary  
- **g1** and **g3** rules are inferred from observed transitions.  
- **g2** remains unresolved due to lack of interaction data.  
- Rules apply **independently** of goals and remaining clicks, using original board state for simultaneous updates.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for Instance P11

## Glyph g1
**Rule:** When a `g1` cell is clicked and its value is **0**, it flips itself and its **down neighbor** (if the neighbor exists). If the clicked cell is **1**, the behavior is **unobserved** in this trajectory.

**Evidence:**
- **Step 1:** Clicked `F` (g1, 0) → `F` flipped to 1, and its down neighbor `I` flipped from 0 to 1.
- **Step 3:** Clicked `G` (g1, 0) → `G` flipped to 1. No down neighbor exists, so only the clicked cell changed.

**Application:** Identify the clicked `g1` cell. If its value is 0, flip itself and the down neighbor (if within bounds). If its value is 1, the effect is **unknown** based on this trajectory.

---

## Glyph g2
**Rule:** When a `g2` cell is clicked, it flips itself **regardless of its value**. Neighbor behavior is **unobserved** in this trajectory.

**Evidence:**
- **Step 6:** Clicked `E` (g2, 0) → `E` flipped to 1. No other cells changed.

**Application:** Clicking any `g2` cell flips it to the opposite value. Neighbor behavior is **not determined** by this trajectory.

---

## Glyph g3
**Rule:** When a `g3` cell is clicked, it flips itself **regardless of its value**. No neighbors are affected.

**Evidence:**
- **Step 2:** Clicked `H` (g3, 1) → `H` flipped to 0.
- **Step 4:** Clicked `H` (g3, 0) → `H` flipped to 1.
- **Step 5:** Clicked `A` (g3, 0) → `A` flipped to 1.
- **Step 7:** Clicked `A` (g3, 1) → `A` flipped to 0.

**Application:** Clicking any `g3` cell flips it to the opposite value. No neighbors are modified.

---

## Notes on Uncertainty
- **g1** and **g2** rules are based on **single or limited observations**. For `g1`, the effect of clicking a `1` is **unobserved**. For `g2`, neighbor behavior is **not tested**.
- **g3** rules are **well-supported** by multiple observations across different values (0 and 1).
</trajectory_skill>