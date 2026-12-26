<trajectory_skill id="H01">


# Provisional Skill for Instance P02

## Glyph g1
**Observations:**
- Clicking **g1** on a **1** toggles the clicked cell and the cell **below** it.  
  - Example: Clicking **F** (row 2, column 3) on state `110101000` (F=1) toggles F (1→0) and I (0→1).  
  - Example: Clicking **A** (row 1, column 1) on state `010000001` (A=1) toggles A (1→0) and D (1→0).  

**Application:**  
When clicking a **g1** cell:  
- If the cell is **1**, toggle itself and the cell **below** (if within bounds).  
- If the cell is **0**, **untested** (no evidence in this trajectory).  

---

## Glyph g2
**Observations:**  
- Clicking **g2** on a **1** toggles **only the clicked cell**.  
  - Example: Clicking **E** (row 2, column 2) on state `110111111` (E=1) toggles E (1→0).  

**Application:**  
When clicking a **g2** cell:  
- If the cell is **1**, toggle **only itself**.  
- If the cell is **0**, **untested** (no evidence in this trajectory).  

---

## Glyph g3
**Observations:**  
- Clicking **g3** on a **1** toggles the clicked cell and the cell **to the right** (if within bounds).  
  - Example: Clicking **I** (row 3, column 3) on state `110101111` (I=1) toggles I (1→0).  
  - Example: Clicking **G** (row 3, column 1) on state `110101110` (G=1) toggles G (1→0) and H (1→0).  
- Clicking **g3** on a **0** toggles **only the clicked cell**.  
  - Example: Clicking **G** (row 3, column 1) on state `010000001` (G=0) toggles G (0→1).  

**Application:**  
When clicking a **g3** cell:  
- If the cell is **1**, toggle itself and the cell **to the right** (if within bounds).  
- If the cell is **0**, toggle **only itself**.  

---

## Notes on Uncertainty
- **g1** and **g2** rules for **0** are **untested** in this trajectory.  
- **g3** rules for **0** are **supported** by the final step (H01, step 6).  
- All changes are applied **simultaneously** using the **original board state**.  
- **Boundary clipping** is enforced (e.g., no cell below row 3 or right of column 3).
</trajectory_skill>

<trajectory_skill id="H02">


# Provisional Skill for Instance P02

## Glyph g1
**Evidence:**  
- **Trajectory H02, Step 1:** Clicking F (g1, value 0) toggled it to 1. No other cells changed.  
- **Trajectory H02, Step 2:** Clicking A (g1, value 0) toggled it to 1. No other cells changed.  

**Rule:**  
When a **g1** cell is clicked and its value is **0**, it toggles to **1**. No other cells are affected.  
**Unresolved:** Effects of clicking a **g1** cell with value **1** are untested.  

---

## Glyph g3
**Evidence:**  
- **Trajectory H02, Step 3:** Clicking G (g3, value 1) toggled it to **0** and its right neighbor (H) from **1** to **0**.  

**Rule:**  
When a **g3** cell is clicked and its value is **1**, it toggles to **0** and its **right neighbor** (if within bounds) also toggles to **0**.  
**Unresolved:** Effects of clicking a **g3** cell with value **0** are untested.  

---

## Glyph g2
**Evidence:**  
- **Trajectory H02, Step 4:** Clicking D (g2, value 1) toggled it to **0**. No other cells changed.  

**Rule:**  
When a **g2** cell is clicked and its value is **1**, it toggles to **0**. No other cells are affected.  
**Unresolved:** Effects of clicking a **g2** cell with value **0** are untested.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check its value** (0 or 1) before the click using the original board state.  
3. **Apply the rule** for that glyph and value:  
   - **g1 (0 → 1):** Toggle only the clicked cell.  
   - **g3 (1 → 0):** Toggle the clicked cell and its right neighbor (if within bounds).  
   - **g2 (1 → 0):** Toggle only the clicked cell.  
4. **Update the board** with all changes applied simultaneously.  

**Note:** Rules are based on observed transitions. Unobserved cases (e.g., clicking a 1 for g1/g3 or 0 for g2/g3) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H03">


# Provisional Skill for Instance P02

## Glyph g1 (Buttons A, F, H)
**Rule:**  
- Clicking a `g1` cell toggles its value:  
  - If the cell is **0**, it becomes **1** (no other changes).  
  - If the cell is **1**, it becomes **0**, and the **cell directly below** (same column, next row) is toggled **if in bounds**.  

**Evidence:**  
- **Step 2 (click A, 0 → 1):** A changed from 0 to 1, no other changes.  
- **Step 4 (click A, 1 → 0):** A changed from 1 to 0, and D (below A) toggled from 0 to 1.  
- **Step 6 (click H, 0 → 1):** H changed from 0 to 1, no other changes (no cell below H).  

**Unresolved Cases:**  
- No evidence for clicking a `g1` cell that is **1** in a position with no cell below (e.g., row 3).  

---

## Glyph g2 (Buttons C, D, E)
**Rule:**  
- Clicking a `g2` cell toggles its value (0 → 1 or 1 → 0).  
- **No effect on neighboring cells.**  

**Evidence:**  
- **Step 3 (click E, 1 → 0):** E changed from 1 to 0, no other changes.  
- **Step 7 (click C, 0 → 1):** C changed from 0 to 1, no other changes.  

**Unresolved Cases:**  
- No evidence for clicking a `g2` cell that is **1** in a position adjacent to other `g2` cells (e.g., clicking D or E when they are 1).  

---

## Glyph g3 (Buttons B, G, I)
**Rule:**  
- Clicking a `g3` cell toggles its value:  
  - If the cell is **1**, it becomes **0** (no other changes).  
  - If the cell is **0**, it becomes **1** (untested).  

**Evidence:**  
- **Step 1 (click G, 1 → 0):** G changed from 1 to 0, no other changes.  

**Unresolved Cases:**  
- No evidence for clicking a `g3` cell that is **0** (e.g., clicking B or I when they are 0).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1) before the click.  
3. Apply the corresponding rule for the glyph:  
   - For `g1`: Toggle the cell and (if applicable) the cell below.  
   - For `g2`: Toggle the cell only.  
   - For `g3`: Toggle the cell (only confirmed for 1 → 0).  
4. **Clip changes at board boundaries** (e.g., no cell below row 3).  
5. **Apply all changes simultaneously** using the original board state.  

**Note:** Rules apply independently of the goal or remaining clicks. Unresolved cases (e.g., `g3` on 0, `g1` on row 3) require further testing.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill: State Transition Rules for Glyphs in Instance P02

## Glyph g1  
**Rule**: Clicking a `g1` cell with value `0` flips it to `1`. No other cells are affected.  
**Evidence**:  
- Trajectory H04: Clicking **A** (g1) when it was `0` (initial state `010000111`) changed it to `1` (state `110000111`). No other cells changed.  
**Application**:  
- When a `g1` cell is `0`, clicking it toggles it to `1`. If the cell is `1`, the effect is untested.  

---

## Glyph g2  
**Rule**: Clicking a `g2` cell with value `0` flips it to `1`. No other cells are affected.  
**Evidence**:  
- Trajectory H04:  
  - Clicking **E** (g2) when it was `0` (state `110000111`) changed it to `1` (state `110010111`).  
  - Clicking **C** (g2) when it was `0` (state `110010001`) changed it to `1` (state `111010001`).  
**Application**:  
- When a `g2` cell is `0`, clicking it toggles it to `1`. If the cell is `1`, the effect is untested.  

---

## Glyph g3  
**Rule**: Clicking a `g3` cell with value `1` flips it to `0` and toggles the **right neighbor** (if it exists). If the cell is `0`, the effect is untested.  
**Evidence**:  
- Trajectory H04: Clicking **G** (g3) when it was `1` (state `110010111`) flipped it to `0` and toggled **H** (right neighbor) from `1` to `0` (state `110010001`).  
**Application**:  
- When a `g3` cell is `1`, clicking it toggles itself to `0` and toggles the **right neighbor** (if within bounds).  
- If the cell is `0`, the effect is unknown (no observations).  
- At board boundaries (e.g., rightmost column), the right neighbor is ignored.  

---

## Unresolved Cases  
- **g3 on `0`**: No observed examples of clicking a `g3` cell with value `0`.  
- **g1/g2 on `1`**: No observed examples of clicking `g1` or `g2` cells with value `1`.  
- **g3 on leftmost column**: Clicking a `g3` cell in column 1 (e.g., **G**) with value `1` toggles the right neighbor. If the cell is in column 3 (e.g., **I**), the right neighbor is out of bounds and unaffected.  

**Note**: Rules apply to the original board state before the click. Changes are applied simultaneously.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Instance P02

## Glyph g1 (Transition Rules)
**Supporting Evidence**:
- Clicking **F (g1)** when it was **1** (state `111111001`) flipped **F → 0** and **I → 0** (state `111110000`).
- Clicking **A (g1)** when it was **0** (state `011101000`) flipped **A → 1** (state `111101000`).

**Rule**:
- If the clicked cell is **0**, flip it to **1** and leave neighbors unchanged.
- If the clicked cell is **1**, flip it to **0** and also flip the **cell directly below** (if within bounds). 

**Application**:
For any g1 cell:
- Check its current value.
- If **0**, flip to **1**.
- If **1**, flip to **0** and flip the cell **directly below** (row +1, same column), if it exists.

---

## Glyph g2 (Transition Rules)
**Supporting Evidence**:
- Clicking **D (g2)** when it was **0** (state `011001000`) flipped **D → 1** (state `011101000`).
- Clicking **E (g2)** when it was **0** (state `111101000`) flipped **E → 1** (state `111111000`).
- Clicking **D (g2)** when it was **1** (state `110110001`) flipped **D → 0** (state `110010001`).

**Rule**:
- Regardless of current value (**0** or **1**), flip the clicked cell to the opposite value. Neighbors remain unchanged.

**Application**:
For any g2 cell:
- Flip its value (**0 → 1** or **1 → 0**) without affecting neighbors.

---

## Glyph g3 (Transition Rules)
**Supporting Evidence**:
- Clicking **I (g3)** when it was **0** (state `111111000`) flipped **I → 1** (state `111111001`).
- No observations exist for g3 when it is **1** (e.g., no recorded click on G or H when they were 1).

**Rule**:
- If the clicked cell is **0**, flip it to **1** and leave neighbors unchanged.
- If the clicked cell is **1**, **no evidence** is available to determine the outcome. This case remains untested.

**Application**:
For any g3 cell:
- If **0**, flip to **1**.
- If **1**, the behavior is **unknown** (no data in the trajectory).

---

## Unresolved Cases
- **g3 when value is 1**: No observations exist to confirm or rule out any transition rule.
- **g1 when flipping a cell below at board boundaries**: The trajectory does not test clicking g1 in the bottom row (e.g., I), but the rule assumes the cell below is flipped if it exists. This behavior is inferred from the single observed case (F → I).
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for Instance P02

#### Glyph g1
**Evidence:**  
- Clicking **A** (g1) toggled its value from 1 → 0.  
- Clicking **H** (g1) toggled its value from 1 → 0.  
- No neighboring cells changed in these cases.  

**Rule:**  
When a **g1** cell is clicked, its value toggles (0 ↔ 1). No neighboring cells are affected.  

**Application:**  
Clicking a **g1** cell in any state (0 or 1) will invert its value. Neighboring cells remain unchanged.  

---

#### Glyph g2
**Evidence:**  
- Clicking **C** (g2) toggled its value from 1 → 0, then 0 → 1.  
- No neighboring cells changed in these cases.  

**Rule:**  
When a **g2** cell is clicked, its value toggles (0 ↔ 1). No neighboring cells are affected.  

**Application:**  
Clicking a **g2** cell in any state (0 or 1) will invert its value. Neighboring cells remain unchanged.  

---

#### Glyph g3
**Evidence:**  
- Clicking **B** (g3) toggled its value from 0 → 1, then 1 → 0.  
- Clicking **G** (g3) toggled its value from 1 → 0.  
- Clicking **I** (g3) toggled its value from 1 → 0.  
- No neighboring cells changed in these cases.  

**Rule:**  
When a **g3** cell is clicked, its value toggles (0 ↔ 1). No neighboring cells are affected.  

**Application:**  
Clicking a **g3** cell in any state (0 or 1) will invert its value. Neighboring cells remain unchanged.  

---

### Summary  
All three glyphs (**g1**, **g2**, **g3**) share the same transition rule: clicking a cell toggles its value (0 ↔ 1). No evidence supports differences in behavior between glyphs or effects on neighboring cells. The observed changes in trajectory **H06** are consistent with this rule.  

**Unresolved Cases:**  
- The problem statement mentions that glyphs may have distinct rules depending on the cell's state (0 or 1) and neighboring interactions. However, the provided trajectory does not include examples where clicking a cell affects neighbors or behaves differently based on the glyph. Further observations would be needed to confirm or refute such possibilities.  

**Application Procedure:**  
To predict the board after a click, invert the value of the clicked cell (0 ↔ 1). This applies to all glyphs. Neighboring cells are unaffected.
</trajectory_skill>

<trajectory_skill id="H07">


# Provisional Skill for Instance P02

## Glyph g1
**Observations:**  
- Clicking **H** (g1, value 0) in step 5 toggles it to 1.  
- Clicking **A** (g1, value 0) in step 6 toggles it to 1.  
- Clicking **H** (g1, value 1) in step 7 toggles it to 0.  

**Rule:**  
Clicking a **g1** cell toggles its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g1** cell is clicked, its state is flipped. This applies regardless of its initial value (0 or 1).  

---

## Glyph g2
**Observations:**  
- Clicking **C** (g2, value 1) in step 1 toggles it to 0.  
- Clicking **E** (g2, value 0) in step 4 toggles it to 1.  

**Rule:**  
Clicking a **g2** cell toggles its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g2** cell is clicked, its state is flipped. This applies regardless of its initial value (0 or 1).  

---

## Glyph g3
**Observations:**  
- Clicking **I** (g3, value 0) in step 2 toggles it to 1.  
- Clicking **B** (g3, value 1) in step 3 toggles it to 0.  

**Rule:**  
Clicking a **g3** cell toggles its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g3** cell is clicked, its state is flipped. This applies regardless of its initial value (0 or 1).  

---

## Summary and Uncertainties  
- **All three glyphs (g1, g2, g3) appear to follow the same transition rule:** clicking toggles the clicked cell's state.  
- **No evidence of neighbor effects** is observed in this trajectory, despite the problem statement suggesting such effects may exist for some glyphs.  
- **Unresolved cases:** The rules for neighbor interactions (if any) are not confirmed by this data. The observed behavior may be specific to this instance or the recorded steps.  

**Trajectory Reference:** H07 (steps 1–7).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P02

#### Glyph g1  
**Observations:**  
- **Step 1 (click F):** Initial value 0 → toggled to 1.  
- **Step 3 (click F):** Initial value 1 → toggled to 0.  
**Rule:** Clicking a `g1` cell toggles its value (0 ↔ 1).  
**Application:** When a `g1` cell is clicked, its value flips. No neighboring cells are affected.  
**Evidence:** Trajectory H08, steps 1 and 3.  

#### Glyph g2  
**Observations:**  
- **Step 2 (click C):** Initial value 1 → toggled to 0.  
- **Step 4 (click D):** Initial value 1 → toggled to 0.  
**Rule:** Clicking a `g2` cell toggles its value (0 ↔ 1).  
**Application:** When a `g2` cell is clicked, its value flips. No neighboring cells are affected.  
**Evidence:** Trajectory H08, steps 2 and 4.  

#### Glyph g3  
**Observations:**  
- **Step 5 (click B):** Initial value 0 → toggled to 1.  
- **Step 6 (click G):** Initial value 0 → toggled to 1.  
**Rule:** Clicking a `g3` cell toggles its value (0 ↔ 1).  
**Application:** When a `g3` cell is clicked, its value flips. No neighboring cells are affected.  
**Evidence:** Trajectory H08, steps 5 and 6.  

#### Unresolved Cases  
- **g2 and g3:** No evidence of behavior when a `g2` or `g3` cell is clicked while its value is 1. The rule assumes toggling, but this is untested.  
- **Neighbor effects:** The data does not show any changes to neighboring cells for any glyph. The rules are limited to self-toggling.  

#### Summary  
All glyphs (`g1`, `g2`, `g3`) share a transition rule: clicking a cell toggles its value (0 ↔ 1). Changes are applied simultaneously based on the original board state, and no other cells are affected. This rule is supported by trajectory H08. Unresolved cases include testing toggling behavior for 1-values and neighbor interactions, which are not observed in the provided data.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance P02

---

#### **Glyph g1**  
**Evidence**:  
- Clicking **H** (g1, value 0) in step 4 toggled it to **1**.  
- No neighboring cells changed (neighbors G, I, E remained unchanged).  

**Rule**:  
Clicking a **g1** cell toggles its own value (0 → 1, 1 → 0). No neighboring cells are affected.  

**Application**:  
When a **g1** cell is clicked, its value flips. This rule is supported by the observed behavior in step 4 of trajectory H09.  

---

#### **Glyph g2**  
**Evidence**:  
- Clicking **E** (g2, value 1) in step 1 toggled it to **0**.  
- No neighboring cells changed (neighbors B, D, F, H remained unchanged).  

**Rule**:  
Clicking a **g2** cell toggles its own value (0 → 1, 1 → 0). No neighboring cells are affected.  

**Application**:  
When a **g2** cell is clicked, its value flips. This is inferred from the single observed example (step 1 of H09). However, the rule for g2 is **not conclusively confirmed** due to lack of additional examples (e.g., clicking a g2 cell with value 0).  

---

#### **Glyph g3**  
**Evidence**:  
- Clicking **B** (g3, value 0) in step 2 toggled it to **1**.  
- Clicking **B** (g3, value 1) in step 3 toggled it to **0**.  
- Clicking **G** (g3, value 1) in step 5 toggled it to **0**.  
- No neighboring cells changed in any of these steps.  

**Rule**:  
Clicking a **g3** cell toggles its own value (0 → 1, 1 → 0). No neighboring cells are affected.  

**Application**:  
When a **g3** cell is clicked, its value flips. This is supported by multiple examples in trajectory H09 (steps 2, 3, 5).  

---

### **Unresolved Cases**  
- **g2**: The rule is inferred from a single example (clicking a g2 cell with value 1). No evidence exists for clicking a g2 cell with value 0.  
- **Boundary Effects**: The rules do not mention boundary clipping, but no out-of-bound cases were observed in this trajectory.  

### **Application Procedure**  
To predict the board after a click:  
1. Identify the clicked cell’s glyph and its current value (0 or 1).  
2. Toggle the cell’s value (0 → 1, 1 → 0).  
3. Leave all other cells unchanged.  

This skill applies to all three glyphs based on observed behavior, but **g2’s rule requires further testing** to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H10">


# Provisional Skill for Instance P02

This skill describes the observed state-transition rules for glyphs **g1**, **g2**, and **g3** based on trajectory **H10**. Rules apply to all boards and goals, but uncertainty is noted where evidence is incomplete.

---

## **Glyph g1**

**Evidence:**  
- **Step 2:** Clicked **F** (g1, value 0) → toggled to 1.  
- **Step 4:** Clicked **H** (g1, value 1) → toggled to 0.  

**Rule:**  
Clicking a **g1** cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected.  

**Application:**  
When a **g1** button is clicked, its current value is flipped. This applies regardless of its position on the board or neighboring cells.  

---

## **Glyph g2**

**Evidence:**  
- **Step 1:** Clicked **D** (g2, value 1) → toggled to 0.  
- **Step 3:** Clicked **D** (g2, value 0) → toggled to 1.  

**Rule:**  
Clicking a **g2** cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected.  

**Application:**  
When a **g2** button is clicked, its current value is flipped. This applies regardless of its position on the board or neighboring cells.  

---

## **Glyph g3**

**Evidence:**  
No **g3** buttons were clicked in trajectory **H10**. Initial values for **B** (g3, 0), **G** (g3, 1), and **I** (g3, 1) are observed, but no transitions are recorded.  

**Rule:**  
**Untested.** No evidence from this trajectory establishes a transition rule for **g3**.  

**Application:**  
The behavior of **g3** buttons remains unknown based on this data. Further observations are required to infer their rules.  

---

## **Unresolved Cases**  
- **g3** rules are not determined by this trajectory.  
- The problem statement mentions that clicking a 0 or 1 may affect neighboring cells differently for the same glyph, but no such effects were observed in this trajectory for **g1** or **g2**.  

**Note:** This skill is provisional and applies to the observed behavior in trajectory **H10**. Rules may vary for other boards or goals not tested here.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P02

#### Glyph g1
**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **1** before the click, it **flips itself** and the **cell directly below** (if within bounds).  
- If the cell is **0**, no changes occur.  

**Evidence:**  
- **Step 1 (H11):** Clicking **A (g1)** (value 1) flipped **A** (1→0) and **D** (0→1).  
- **Step 5 (H11):** Clicking **F (g1)** (value 1) flipped **F** (1→0) and **I** (1→0).  

**Application:**  
To apply this rule:  
1. Check the value of the clicked **g1** cell.  
2. If it is **1**, flip the cell and the cell directly below (if in bounds).  

**Unresolved Cases:**  
No evidence of **g1** behavior when clicked on **0** (only observed when **1**).  

---

#### Glyph g3  
**Rule:**  
When a **g3** cell is clicked:  
- If the cell is **0** before the click, it **flips itself**.  
- If the cell is **1**, it **flips itself** and the **cell to the right** (if within bounds).  

**Evidence:**  
- **Step 2 (H11):** Clicking **B (g3)** (value 0) flipped **B** (0→1).  
- **Step 4 (H11):** Clicking **B (g3)** (value 1) flipped **B** (1→0) and **C** (1→0).  

**Application:**  
To apply this rule:  
1. Check the value of the clicked **g3** cell.  
2. If **0**, flip the cell.  
3. If **1**, flip the cell and the cell to the right (if in bounds).  

**Unresolved Cases:**  
No evidence of **g3** behavior when clicked on **0** at board edges (e.g., rightmost column).  

---

#### Glyph g2  
**Rule:**  
When a **g2** cell is clicked, it **flips itself** regardless of its value (0 or 1).  

**Evidence:**  
- **Step 3 (H11):** Clicking **D (g2)** (value 1) flipped **D** (1→0).  
- **Step 6 (H11):** Clicking **D (g2)** (value 0) flipped **D** (0→1).  

**Application:**  
To apply this rule:  
1. Click any **g2** cell.  
2. Toggle its value (0→1 or 1→0).  

**Unresolved Cases:**  
The problem states that same-glyph rules may depend on the cell’s value, but **g2** only shows **self-flip** in this data. No evidence of neighbor effects.  

---

### Summary  
- **g1** and **g3** have value-dependent rules (0 vs. 1).  
- **g2** toggles itself unconditionally.  
- Rules apply **simultaneously** using the **original board state**.  
- **Boundary clipping** is enforced (e.g., no flips beyond the grid).  

**Note:** This skill is derived from **trajectory H11** and may require further validation for edge cases.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Instance P02

## Glyph g1
**Observations**:  
- Clicking **F** (g1, value 1) toggles itself and the cell directly below (I).  
  - Before: F=1, I=1 → After: F=0, I=0 (Trajectory H12, Step 1).  

**Rule**:  
When a **g1** cell is clicked and its original value is **1**, toggle **itself** and the cell **directly below** (if within bounds).  

**Application**:  
- Check the clicked cell's original value.  
- If **1**, toggle the cell and the cell **directly below** (e.g., row 2 → row 3).  

**Unresolved Cases**:  
- No evidence for clicking **g1** cells with value **0**.

---

## Glyph g2
**Observations**:  
- Clicking **E** (g2, value 1) toggles itself.  
- Clicking **C** (g2, value 1) toggles itself.  
- Clicking **D** (g2, value 0) toggles itself.  
  - All steps (H12, Steps 2–5) show the clicked cell toggles regardless of its original value.  

**Rule**:  
When a **g2** cell is clicked, toggle **itself**, regardless of its original value (0 or 1).  

**Application**:  
- Toggle the clicked cell **always** when it is **g2**.  

**Unresolved Cases**:  
- None; all observed cases are consistent with the rule.

---

## Glyph g3
**Observations**:  
- Clicking **B** (g3, value 0) toggles itself.  
  - Before: B=0 → After: B=1 (Trajectory H12, Step 4).  

**Rule**:  
When a **g3** cell is clicked and its original value is **0**, toggle **itself**.  

**Application**:  
- Check the clicked cell's original value.  
- If **0**, toggle itself.  

**Unresolved Cases**:  
- No evidence for clicking **g3** cells with value **1**. The effect for this case is **untested**.  

---

## Summary of Rules
- **g1**: Toggle self and cell below (if exists) when clicked as **1**.  
- **g2**: Always toggle self.  
- **g3**: Toggle self when clicked as **0** (behavior for **1** unknown).  

**Note**: Rules apply to all boards and goals, per the task constraints. Unresolved cases (e.g., g1/0, g3/1) require further observation.
</trajectory_skill>

<trajectory_skill id="H13">


# Provisional Skill for Instance P02

## Glyph g1
**Observed Behavior:**  
- Clicking a cell with glyph `g1` that is **1** toggles the cell itself.  
  - *Evidence:* In trajectory H13, clicking H (g1, value 1) changed H from 1 → 0. No other instances of g1 clicks observed.  

**Unresolved Cases:**  
- No evidence for how `g1` behaves when clicked on a **0**.  

---

## Glyph g2  
**Observed Behavior:**  
- Clicking a cell with glyph `g2` toggles the cell itself, regardless of its value (0 or 1).  
  - *Evidence:*  
    - Clicking E (g2, value 0) toggled E from 0 → 1 (step 3 of H13).  
    - Clicking E (g2, value 1) toggled E from 1 → 0 (step 6 of H13).  

**Unresolved Cases:**  
- No evidence for how `g2` affects neighboring cells.  

---

## Glyph g3  
**Observed Behavior:**  
- Clicking a cell with glyph `g3` that is **1** toggles the cell itself and its **right neighbor**.  
  - *Evidence:*  
    - Clicking G (g3, value 1) toggled G (1 → 0) and H (0 → 1) (step 1 of H13).  
    - Clicking B (g3, value 1) toggled B (1 → 0) and C (0 → 1) (step 3 of H13).  
- Clicking a cell with glyph `g3` that is **0** toggles the cell itself.  
  - *Evidence:* Clicking G (g3, value 0) toggled G (0 → 1) (step 2 of H13).  

**Unresolved Cases:**  
- No evidence for how `g3` behaves when clicked on a **0** at board boundaries (e.g., rightmost column).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) **before** the click.  
3. **Apply the rule for that glyph and value:**  
   - **g1:** Toggle the cell itself (if value is 1).  
   - **g2:** Toggle the cell itself (regardless of value).  
   - **g3:** Toggle the cell itself and its right neighbor (if value is 1); toggle the cell itself (if value is 0).  
4. **Clip changes at board boundaries** (e.g., no right neighbor for rightmost column).  
5. **Apply all changes simultaneously** using the original board state.  

**Note:** Rules for g1 and g3 when clicked on **0** are **untested** in this trajectory.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P02

## Glyph g1
**Rule**: Clicking a g1 cell toggles its value (0 → 1 or 1 → 0).  
**Evidence**:  
- Clicking H (g1, 0 → 1) in step 3 (before: `000000000`, after: `000000010`).  
- Clicking F (g1, 0 → 1) in step 4 (before: `000000010`, after: `000001010`).  
- Clicking A (g1, 0 → 1) in step 5 (before: `000001010`, after: `100001010`).  
**Application**: Toggle the clicked cell's value. No other cells are affected.  
**Unresolved**: Behavior when a g1 cell is 1 is untested.

---

## Glyph g2
**Rule**: Clicking a g2 cell when it is 0 turns all cells to 0.  
**Evidence**:  
- Clicking E (g2, 0) in step 2 (before: `000010000`, after: `000000000`).  
**Application**: If the clicked g2 cell is 0, set all cells to 0.  
**Unresolved**: Behavior when a g2 cell is 1 is untested.

---

## Glyph g3
**Rule**: Clicking a g3 cell when it is 1 turns it to 0.  
**Evidence**:  
- Clicking I (g3, 1 → 0) in step 1 (before: `000010001`, after: `000010000`).  
**Application**: If the clicked g3 cell is 1, set it to 0.  
**Unresolved**: Behavior when a g3 cell is 0 is untested.

---

### Notes
- All changes are applied simultaneously using the original board state.  
- Rules are independent of the goal and remaining clicks.  
- Unobserved cases (e.g., g1/1, g2/1, g3/0) are not ruled out but remain untested.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P02

## Glyph g1
**Rule**: Clicking a `g1` button toggles the cell's value (0 ↔ 1).  
**Evidence**:  
- **Step 3**: Clicked `F` (g1) on value `0` → toggled to `1`.  
- **Step 8**: Clicked `F` (g1) on value `1` → toggled to `0`.  
**Application**: When a `g1` cell is clicked, its value flips. Changes occur simultaneously based on the original board state.  

---

## Glyph g2
**Rule**: Clicking a `g2` button toggles the cell's value **only if it is 0** (observed case). The effect when clicking a `1` is **untested**.  
**Evidence**:  
- **Step 5**: Clicked `D` (g2) on value `0` → toggled to `1`.  
**Application**: For `g2`, clicking a `0` toggles it to `1`. No evidence exists for clicking a `1` with `g2`.  

---

## Glyph g3
**Rule**: Clicking a `g3` button toggles the cell's value (0 ↔ 1).  
**Evidence**:  
- **Step 1**: Clicked `B` (g3) on `0` → toggled to `1`.  
- **Step 2**: Clicked `I` (g3) on `1` → toggled to `0`.  
- **Step 4**: Clicked `B` (g3) on `1` → toggled to `0`.  
- **Step 6**: Clicked `G` (g3) on `1` → toggled to `0`.  
- **Step 7**: Clicked `I` (g3) on `0` → toggled to `1`.  
**Application**: When a `g3` cell is clicked, its value flips.  

---

## Unresolved Cases
- **g2** clicking a `1`: No evidence in the trajectory. Cannot confirm if it toggles or has a different effect.  
- **g1/g3** neighboring cells: No observed changes to adjacent cells in the trajectory. The rules may involve only self-toggling.  

**Note**: The rules apply to the original board state before changes. All updates occur simultaneously.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance P02

#### Glyph g1
**Observations**:  
- Clicking **H** (g1, initial value 1) toggled it to 0 (Trajectory H16, Step 1).  
- Clicking **A** (g1, initial value 0) toggled it to 1 (Trajectory H16, Step 2).  
- Clicking **A** (g1, initial value 1) toggled it back to 0 (Trajectory H16, Step 3).  

**Rule**:  
When a **g1** cell is clicked, it toggles its own value (0 ↔ 1). No neighboring cells are affected.  

**Application**:  
To apply the rule for g1, check the cell’s current value. If it is 0, set it to 1; if it is 1, set it to 0. Changes are applied simultaneously using the original board state.  

---

#### Glyph g3  
**Observations**:  
- Clicking **B** (g3, initial value 0) toggled it to 1 (Trajectory H16, Step 4).  
- Clicking **B** (g3, initial value 1) toggled it back to 0 (Trajectory H16, Step 5).  

**Rule**:  
When a **g3** cell is clicked, it toggles its own value (0 ↔ 1). No neighboring cells are affected.  

**Application**:  
To apply the rule for g3, check the cell’s current value. If it is 0, set it to 1; if it is 1, set it to 0. Changes are applied simultaneously using the original board state.  

---

#### Glyph g2  
**Observations**:  
No **g2** cells were clicked in the provided trajectory (buttons **C**, **D**, and **E** are g2, but they were not interacted with).  

**Rule**:  
**No evidence** is available in this trajectory to determine the transition rule for **g2**. Further observations involving g2 clicks are required to infer its behavior.  

**Application**:  
Cannot be determined from the given data.  

---

### Summary  
- **g1** and **g3** toggle their own value on click.  
- **g2** remains undetermined due to lack of interaction in the provided trajectory.  
- The rules apply independently of the goal and remaining clicks, with changes applied simultaneously using the original board state.  

**Uncertainty**: The absence of g2 interactions means its rule cannot be confirmed. Other trajectories involving g2 clicks would be needed to establish its behavior.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P02

## Glyph g2 Transition Rule
**Observation**: Clicking a g2 cell toggles its value (0→1 or 1→0).  
**Supporting Evidence**:  
- **Trajectory H17, Step 1**: Clicking E (g2, value=1) → E becomes 0.  
- **Trajectory H17, Step 2**: Clicking D (g2, value=0) → D becomes 1.  
- **Trajectory H17, Step 3**: Clicking E (g2, value=0) → E becomes 1.  
- **Trajectory H17, Step 4**: Clicking C (g2, value=1) → C becomes 0.  
- **Trajectory H17, Step 5**: Clicking D (g2, value=1) → D becomes 0.  

**Application**: When a g2 cell is clicked, its value flips. Changes are applied simultaneously using the original board state.  

---

## Glyph g1 Transition Rule  
**Observation**: Clicking a g1 cell toggles its value (0→1).  
**Supporting Evidence**:  
- **Trajectory H17, Step 6**: Clicking F (g1, value=0) → F becomes 1.  

**Unresolved Cases**:  
- No observations of clicking a g1 cell with value=1. Cannot confirm if the rule applies to 1→0 toggles.  

**Application**: Tentatively assume toggling for g1, but further data is required to confirm.  

---

## Glyph g3 Transition Rule  
**Observation**: No clicks on g3 cells in the provided trajectory.  
**Supporting Evidence**: None.  

**Unresolved Cases**:  
- No data to infer rules for g3.  

**Application**: Insufficient evidence to determine transition rules.  

---

## Summary  
- **g2**: Confirmed toggle rule.  
- **g1**: Tentative toggle rule (1 example).  
- **g3**: No observed behavior.  

**Note**: Rules apply to the original board state. Changes are applied simultaneously, clipped at boundaries, and do not trigger chained clicks.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance P02

#### Glyph g1
**Observations:**
- Clicking **F** (g1, value 1) in the initial state (`000001110`) changes **F** to 0 and **I** (directly below F) to 1, resulting in `000000111`.  
- **Rule:** When a **g1** cell is **1**, clicking it flips itself and the cell directly **below** (if within bounds).  
- **Unobserved Cases:** No evidence for g1 when the cell is 0.  

#### Glyph g3
**Observations:**
- Clicking **B** (g3, 0) toggles it to 1 (`000001110` → `010000111`).  
- Clicking **I** (g3, 1) toggles it to 0 (`010000111` → `010000110`).  
- Clicking **G** (g3, 1) toggles it to 0 (`001000110` → `001000000`).  
- **Rule:** Clicking a **g3** cell toggles its value (0 ↔ 1), regardless of its current state.  
- **Unobserved Cases:** No evidence for chained effects or boundary interactions beyond toggling.  

#### Glyph g2
**Observations:**
- Clicking **E** (g2, 0) toggles it to 1 (`001000000` → `001010000`).  
- Clicking **C** (g2, 0) toggles it to 1 (`001010000` → `000010000`).  
- **Rule:** When a **g2** cell is **0**, clicking it toggles it to 1.  
- **Unobserved Cases:** No evidence for g2 when the cell is 1. The rule for g2 when the cell is 1 remains **unknown**.  

---

### Application Procedure
1. **For g1:**  
   - If a **g1** cell is **1**, flip it to 0 and the cell directly **below** (if within bounds).  
   - Example: Clicking F (row 2, col 3) flips F and I (row 3, col 3).  

2. **For g3:**  
   - Toggle the **g3** cell's value (0 ↔ 1).  
   - Example: Clicking B (0) becomes 1; clicking I (1) becomes 0.  

3. **For g2:**  
   - If a **g2** cell is **0**, flip it to 1.  
   - **Unresolved Case:** If a g2 cell is 1, the effect is not observed in the trajectory.  

---

### Notes on Uncertainty
- **g1** and **g3** rules are supported by direct observations.  
- **g2** has an incomplete rule (only observed for 0).  
- The trajectory does not test boundary cases for g1 (e.g., clicking a g1 cell in the bottom row) or g2 when the cell is 1.  
- No evidence of chained effects or interactions beyond immediate neighbors.
</trajectory_skill>

<trajectory_skill id="H19">


# Transition Skill for Instance P02

## Glyph g1
**Evidence**:  
- Clicking **A (g1)** when it was `1` flipped **A** to `0` and **D** (cell below) to `1` (Trajectory H19, Step 1).  
- Clicking **H (g1)** when it was `1` flipped **H** to `0` (no cell below, so only self-flip) (Trajectory H19, Step 2).  

**Rule**:  
When a `g1` cell is clicked **while it is `1`**, it flips itself to `0` and flips the cell **directly below** (if within bounds).  

**Application**:  
- Identify the clicked cell's row and column.  
- If the cell is `1`:  
  - Flip the cell to `0`.  
  - Flip the cell in the same column, row+1 (if it exists).  

**Unresolved Cases**:  
- No evidence for `g1` clicked on `0`.  
- No evidence for `g1` at board boundaries (e.g., bottom row).  

---

## Glyph g3  
**Evidence**:  
- Clicking **I (g3)** when it was `0` flipped **I** to `1` (Trajectory H19, Step 3).  
- Clicking **B (g3)** when it was `0` flipped **B** to `1` (Trajectory H19, Step 4).  

**Rule**:  
When a `g3` cell is clicked **while it is `0`**, it flips itself to `1`.  

**Application**:  
- If the clicked `g3` cell is `0`, flip it to `1`.  
- No other cells are affected.  

**Unresolved Cases**:  
- No evidence for `g3` clicked on `1`.  
- No evidence for neighbor interactions (e.g., adjacent cells).  

---

## Glyph g2  
**Evidence**:  
- No clicks on any `g2` cell in the trajectory (C, D, E).  

**Unresolved Cases**:  
- No observations to infer transition rules.  

**Application**:  
- Insufficient data to define rules for `g2`.  

---

## Summary  
- **g1** and **g3** have partial rules based on observed transitions.  
- **g2** remains undefined due to lack of interaction in this trajectory.  
- Rules apply to the original board state **before** the click, with simultaneous updates.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for Instance P02

## Glyph g1 (Button A, I, etc.)
**Rule:** When a g1 cell is clicked and its value is 1, it toggles itself and the cell directly below it (row+1, same column). If the cell is at the bottom row, only itself is toggled.  
**Evidence:**  
- Clicking A (value 1, g1) in state `000110000` toggled A (1→0) and D (0→1).  
**Application:**  
- Click a g1 cell with value 1. Toggle the cell itself and the cell directly below it (if within bounds).  

---

## Glyph g2 (Button C, D, etc.)
**Rule:** When a g2 cell is clicked and its value is 1, it toggles only itself.  
**Evidence:**  
- Clicking C (value 1, g2) in state `101010000` toggled C (1→0).  
- Clicking D (value 1, g2) in state `000110000` toggled D (1→0).  
**Unresolved Cases:**  
- No observed cases where a g2 cell with value 0 is clicked. The rule for 0-value clicks remains untested.  

---

## Glyph g3 (Button B, G, etc.)
**Rule:** When a g3 cell is clicked, it toggles itself and the cell to its right (column+1, same row). If the cell is in the rightmost column, only itself is toggled.  
**Evidence:**  
- Clicking G (value 1, g3) in state `101010110` toggled G (1→0) and H (1→0).  
- Clicking G (value 0, g3) in state `010110000` toggled G (0→1) and H (0→1).  
**Unresolved Cases:**  
- Clicking B (value 1, g3) in state `010010000` toggled B (1→0) and D (0→1). This contradicts the rightward toggle rule, suggesting a possible edge case or unobserved rule variant.  

---

## Summary
- **g1**: Toggle self and cell below (if in bounds) when value is 1.  
- **g2**: Toggle self when value is 1; behavior for 0 untested.  
- **g3**: Toggle self and right neighbor when value is 0 or 1; exception for B's click may indicate additional rules or edge cases.  

**Note:** The observed discrepancy in g3's behavior for B's click (toggling diagonally below-left) requires further data to resolve. Current rules are based on majority observed patterns.
</trajectory_skill>