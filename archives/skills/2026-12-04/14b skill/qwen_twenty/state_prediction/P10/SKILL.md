<trajectory_skill id="H01">


# Provisional Skill for Instance P10

## Glyph g1 (Buttons B, D, H)
**Observations**: No clicks on g1 buttons (B, D, H) are recorded in the trajectory.  
**Conclusion**: Insufficient evidence to determine the transition rule for g1. The rule remains **untested** and could involve toggling, neighbor effects, or other behaviors not observed here.

---

## Glyph g2 (Buttons E, F, G)
**Observations**:
- **Step 3**: Clicking E (value 1) → toggles E to 0. No other cells change.
- **Step 5**: Clicking F (value 1) → toggles F to 0. No other cells change.

**Rule**: Clicking a g2 cell **toggles its own value** (0 ↔ 1) **without affecting neighbors**.  
**Application**: When a g2 cell is clicked, its value flips, and all other cells remain unchanged.  
**Uncertainty**: The rule is inferred from two instances where the cell was 1. If a g2 cell were clicked when its value was 0, neighbor effects (if any) would need further observation to confirm.

---

## Glyph g3 (Buttons A, C, I)
**Observations**:
- **Step 1**: Clicking I (value 1) → toggles I to 0. No other cells change.
- **Step 2**: Clicking I (value 0) → toggles I to 1. No other cells change.
- **Step 4**: Clicking I (value 1) → toggles I to 0. No other cells change.

**Rule**: Clicking a g3 cell **toggles its own value** (0 ↔ 1) **without affecting neighbors**.  
**Application**: When a g3 cell is clicked, its value flips, and all other cells remain unchanged.  
**Uncertainty**: The rule is inferred from toggling a 1 to 0 and vice versa. Neighbor effects (if any) are not observed in this trajectory and remain **untested**.

---

## Summary
- **g1**: No evidence; rule unknown.
- **g2**: Toggles cell value only.
- **g3**: Toggles cell value only.
- **Unresolved Cases**: Neighbor effects for g2/g3 are untested; further data would be needed to confirm or rule them out.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Instance P10

## Glyph g1 Transition Rule
**Observation**: Clicking g1 toggles its cell state (0→1 or 1→0) regardless of its value.  
**Evidence**:  
- Trajectory H02:  
  - Clicking H (g1, value 1) → changed to 0.  
  - Clicking B (g1, value 0) → changed to 1.  
**Application**: Toggle the clicked g1 cell's value. No neighbor changes.  

---

## Glyph g2 Transition Rule  
**Observation**:  
- If the clicked g2 cell is **1**, toggle itself and its **right neighbor** (if in bounds).  
- If the clicked g2 cell is **0**, toggle only itself.  
**Evidence**:  
- Trajectory H02:  
  - Clicking E (g2, value 1) → toggled E (1→0) and F (0→1).  
  - Clicking G (g2, value 0) → toggled G (0→1), no neighbor changes.  
**Application**:  
- Check the clicked g2 cell's value:  
  - If 1: Toggle itself and right neighbor (if exists).  
  - If 0: Toggle only itself.  

---

## Glyph g3 Transition Rule  
**Observation**:  
- If the clicked g3 cell is **1**, toggle itself and its **left neighbor** (if in bounds).  
- If the clicked g3 cell is **0**, toggle only itself.  
**Evidence**:  
- Trajectory H02:  
  - Clicking C (g3, value 1) → toggled C (1→0) and B (1→0).  
  - Clicking A (g3, value 1) → toggled A (1→0), no left neighbor (edge case).  
**Application**:  
- Check the clicked g3 cell's value:  
  - If 1: Toggle itself and left neighbor (if exists).  
  - If 0: Toggle only itself.  

---

## Unresolved Cases  
- **g2 on right edge**: No evidence for toggling right neighbor (e.g., clicking I).  
- **g3 on left edge**: No evidence for toggling left neighbor (e.g., clicking A).  
- **g1 with chained effects**: No evidence of neighbor changes, but rules are consistent with observed toggles.  

**Note**: Rules are inferred from trajectory H02. Further testing is required to confirm edge cases and ensure no chained interactions.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Instance P10

## Glyph g1
**Observed Behavior**:  
- Clicking a **0** on g1 toggles the cell to **1** (e.g., steps 1 and 3).  
- Clicking a **0** on g1 in step 5 had **no effect**, contradicting the earlier pattern. This inconsistency suggests either an untested edge case (e.g., proximity to other 1s) or a potential error in the trajectory.  

**Application Rule**:  
- When clicking a **0** on g1, toggle the cell to **1**.  
- **Unresolved**: The lack of effect in step 5 (B=0) remains unexplained. Further data is needed to confirm whether this is a rule exception or an observation error.

---

## Glyph g2  
**Observed Behavior**:  
- Clicking toggles the cell’s value regardless of its state (0→1 or 1→0).  
  - Example: Step 2 (G=0→1), step 7 (G=1→0).  

**Application Rule**:  
- Clicking any cell with glyph **g2** toggles its value (0↔1).  
- **No exceptions observed** in the trajectory.

---

## Glyph g3  
**Observed Behavior**:  
- Clicking a **0** on g3 toggles the **cell and its left neighbor** (e.g., step 4: C=0→1, B=0→1).  
- Clicking a **1** on g3 toggles the **cell and its up neighbor** (e.g., step 6: I=1→1, G=1→0). However, this does not align with the expected up neighbor (F=1→1). The change in G (column 1) suggests an alternative pattern, possibly **cell and the cell two positions to the left** (I→G). This is speculative and requires further validation.  

**Application Rule**:  
- When clicking a **0** on g3, toggle the **cell and its left neighbor**.  
- When clicking a **1** on g3, toggle the **cell and the cell two positions to the left** (e.g., I→G).  
- **Unresolved**: The step 6 behavior may indicate a boundary rule or a different neighbor pattern (e.g., diagonal or row-specific). This remains unconfirmed.

---

## Summary  
- **g1**: Toggle cell on 0 (inconsistent step 5).  
- **g2**: Toggle cell on any state.  
- **g3**: Toggle cell and left neighbor (0) or possibly two-left neighbor (1).  

**Unresolved Cases**:  
- g1’s behavior in step 5.  
- g3’s rule for clicking 1 (step 6).  

**Trajectory Evidence**:  
- g1: H03 steps 1, 3.  
- g2: H03 steps 2, 7.  
- g3: H03 steps 4, 6.
</trajectory_skill>

<trajectory_skill id="H04">


# Transition Rules for Glyphs in Instance P10

## Glyph g1
**Rule**: When a g1 cell is **0**, clicking it toggles **itself and the cell to the right**. If the cell is in the rightmost column, only itself is toggled.  
**Evidence**:  
- **Step 3 (click D)**: Initial state `000000011` → D=0, E=0. After clicking, D=1, E=1.  
- **Step 4 (click B)**: Initial state `000100101` → B=0, C=0. After clicking, B=1, C=1.  
**Unresolved**: No observations for g1 cells with value **1**. The rule for clicking a **1** is unknown.

---

## Glyph g2
**Rule**: When a g2 cell is **0**, clicking it toggles **itself and the cell to the right**. If the cell is in the rightmost column, only itself is toggled.  
**Evidence**:  
- **Step 2 (click G)**: Initial state `100000011` → G=0, H=1. After clicking, G=1, H=0.  
**Unresolved**: No observations for g2 cells with value **1**. The rule for clicking a **1** is unknown.

---

## Glyph g3
**Rule**: Clicking a g3 cell always toggles **itself**, regardless of its value (**0** or **1**).  
**Evidence**:  
- **Step 1 (click A)**: Initial state `100000011` → A=1. After clicking, A=0.  
- **Step 5 (click C)**: Initial state `010100101` → C=0. After clicking, C=1.  
**Unresolved**: None. Both **0** and **1** cases are observed and follow the same rule.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule** for the glyph:  
   - **g1 or g2**: If the cell is **0**, toggle itself and the cell to the right (if in bounds).  
   - **g3**: Toggle itself regardless of its value.  
4. **Update the board** simultaneously using the original state before the click.  

**Note**: Rules for g1 and g2 when the cell is **1** are not observed and require further testing.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for Instance P10: Glyph Transition Rules

## Glyph g1
**Rule**: Clicking a `g1` cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Supporting Evidence**:  
- **Step 1**: Clicking `D` (g1, 1) → toggled to 0 (from `111101000` → `111001000`).  
- **Step 2**: Clicking `B` (g1, 1) → toggled to 0 (from `111001000` → `001001000`).  
- **Step 8**: Clicking `H` (g1, 0) → toggled to 1 (from `011010000` → `011010010`).  

**Application**: Toggle the clicked cell’s value. No other cells change.  

---

## Glyph g2
**Rule**: Clicking a `g2` cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Supporting Evidence**:  
- **Step 4**: Clicking `F` (g2, 1) → toggled to 0 (from `001001000` → `001000000`).  
- **Step 7**: Clicking `E` (g2, 0) → toggled to 1 (from `000000000` → `000010000`).  

**Application**: Toggle the clicked cell’s value. No other cells change.  

---

## Glyph g3
**Rule**:  
- If the clicked `g3` cell is **1**, toggle it to **0**. No other cells change.  
- If the clicked `g3` cell is **0**, toggle it to **1** **and** toggle the cell to its **left** (if it exists).  

**Supporting Evidence**:  
- **Step 3**: Clicking `A` (g3, 1) → toggled to 0 (from `111001000` → `011001000`).  
- **Step 5**: Clicking `C` (g3, 1) → toggled to 0 (from `001000000` → `000000000`).  
- **Step 6**: Clicking `C` (g3, 0) → toggled to 1 and toggled `B` (from `000000000` → `011000000`).  

**Application**:  
1. If the cell is 1: Toggle it to 0.  
2. If the cell is 0: Toggle it to 1 **and** toggle the cell immediately to the left (if within bounds).  

---

## Unresolved Cases  
- **g3**: Only one example of a 0-click (on `C`). No evidence of clicking a `g3` cell in column 1 (e.g., `A`) when it is 0.  
- **g1/g2**: No evidence of chained effects (e.g., clicking a 0 toggling neighbors). Rules inferred from single-cell changes.  

**Note**: Rules apply to the original board state before the click. Changes are applied simultaneously and do not trigger further clicks.
</trajectory_skill>

<trajectory_skill id="H06">


# Provisional Skill for Instance P10

## Glyph g1
**Observations**:  
- Clicking g1 cells toggles their value (0 ↔ 1).  
  - Example: Step 2 (click B, value 0 → 1), Step 6 (click D, value 1 → 0), Step 7 (click B, value 0 → 1), Step 8 (click D, value 0 → 1).  

**Rule**:  
When a g1 cell is clicked, it flips its own value (0 → 1 or 1 → 0). No other cells are affected.  

**Unresolved Cases**:  
- No evidence for chained effects or boundary behavior (e.g., clicking edge cells).  

---

## Glyph g2  
**Observations**:  
- Clicking g2 cells toggles their value (0 ↔ 1).  
  - Example: Step 1 (click F, value 1 → 0), Step 5 (click E, value 0 → 1).  

**Rule**:  
When a g2 cell is clicked, it flips its own value (0 → 1 or 1 → 0). No other cells are affected.  

**Unresolved Cases**:  
- No evidence for neighbor effects or boundary interactions.  

---

## Glyph g3  
**Observations**:  
- Clicking a g3 cell with value **1** toggles itself and the cell to its **left** (if within bounds).  
  - Example: Step 3 (click A, value 1 → 0; no left neighbor).  
  - Example: Step 4 (click C, value 1 → 0; toggles B from 1 → 0).  

**Rule**:  
When a g3 cell is clicked:  
- If its value is **1**, toggle itself and the cell **immediately to the left** (if within bounds).  
- If its value is **0**, no changes occur.  

**Unresolved Cases**:  
- No evidence for toggling other directions (e.g., right, down, up) or boundary behavior (e.g., clicking the rightmost column).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) **before** the click.  
3. **Apply the glyph-specific rule** (see above).  
4. **Clip changes at board boundaries** (e.g., no left neighbor for leftmost column).  
5. **Apply all changes simultaneously** using the original board state.  

**Note**: These rules are derived from the provided trajectory (H06). Unobserved scenarios (e.g., g3 toggling right, g1/g2 effects on neighbors) remain untested.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for Instance P10

## Glyph g1
**Evidence**:  
- Clicking B (g1, value 0) toggles itself from 0→1.  
- Clicking H (g1, value 1) toggles itself from 1→0.  

**Rule**:  
Clicking a **g1** cell toggles its value (0→1 or 1→0) **regardless of its initial state**. No neighboring cells are affected.  

**Application**:  
When a **g1** cell is clicked, flip its value (0→1 or 1→0).  

---

## Glyph g2
**Evidence**:  
- Clicking G (g2, value 1) toggles itself from 1→0.  
- Clicking E (g2, value 1) toggles itself from 1→0.  

**Rule**:  
Clicking a **g2** cell toggles its value (0→1 or 1→0) **regardless of its initial state**. No neighboring cells are affected.  

**Application**:  
When a **g2** cell is clicked, flip its value (0→1 or 1→0).  

---

## Glyph g3
**Evidence**:  
- Clicking C (g3, value 1) toggles itself and A (two positions to the left) from 1→0.  
- Clicking C (g3, value 0) toggles itself and A from 0→1.  
- Clicking A (g3, value 1) toggles itself from 1→0.  
- Clicking I (g3, value 1) toggles itself from 1→0.  

**Rule**:  
Clicking a **g3** cell toggles its value (0→1 or 1→0). **Additionally**, if the cell is in **column 3** (e.g., C or I), it toggles the cell **two positions to the left in the same row** (e.g., A for C, G for I). This effect **does not occur** for I in this trajectory (e.g., G remains unchanged in step H07-8), suggesting **inconsistent or untested behavior**.  

**Application**:  
When a **g3** cell is clicked:  
1. Toggle its own value (0→1 or 1→0).  
2. If the cell is in **column 3**, toggle the cell **two positions to the left in the same row** (e.g., A for C, G for I).  

**Uncertainty**:  
The rule for **g3** is **partially supported** by steps H07-3 and H07-7 (C toggles A and itself), but **not confirmed** for I (H07-8). This may indicate a **position-dependent rule** or an **untested scenario**. Further data is needed to confirm if the "two-left" toggle applies universally to column 3 cells.  

--- 

**Summary**:  
- **g1** and **g2** always toggle their own value on click.  
- **g3** toggles its own value and (possibly) the cell two positions to the left in the same row if in column 3. The latter effect is **unconfirmed** for I in this trajectory.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P10

#### **g1 (Glyph g1)**  
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1) **regardless** of its current state. No other cells are affected.  
**Evidence:**  
- In trajectory H08, clicking **B (g1)** when it was **1** (step 2) changed it to **0**.  
- Clicking **B (g1)** again when it was **0** (step 4) changed it to **1**.  
- Clicking **D (g1)** when it was **1** (step 7) changed it to **0**.  
**Application:**  
- For any g1 cell, clicking it flips its value **only**.  

---

#### **g2 (Glyph g2)**  
**Rule:** Clicking a g2 cell toggles its value **only if it is 0**. If the cell is **1**, the effect is **untested** (no evidence in the trajectory).  
**Evidence:**  
- In trajectory H08, clicking **F (g2)** when it was **0** (step 5) changed it to **1**.  
**Application:**  
- For a g2 cell, clicking it **flips its value if it is 0**. If it is **1**, the behavior is **unknown** (no observed transitions for g2=1).  

---

#### **g3 (Glyph g3)**  
**Rule:**  
- If the clicked g3 cell is **0**, it toggles **itself and the cell to its immediate left** (if within bounds).  
- If the clicked g3 cell is **1**, it toggles **only itself**.  
**Evidence:**  
- Clicking **C (g3)** when it was **0** (step 1) toggled **B (left neighbor)** and **C**.  
- Clicking **I (g3)** when it was **1** (step 3) toggled **I only**.  
**Application:**  
- For a g3 cell, check its value before clicking:  
  - If **0**, toggle itself and the cell to the **left** (e.g., C → B and C).  
  - If **1**, toggle only itself (e.g., I → I).  
- At **board boundaries** (e.g., leftmost column), only the clicked cell is toggled.  

---

### Unresolved Cases  
- **g2 (1 → ?):** No observed transitions for g2 cells with value **1**.  
- **g3 (edge cases):** No test for g3 cells on the **left edge** (e.g., A) when value is **0**.  

This skill applies to all boards with the same glyph rules. Use the above rules to predict transitions for new boards.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance P10

#### Glyph g1
**Evidence:**  
- Clicking **B (g1)** when its value was **0** (initial observation: `101111011`) changed it to **1** (after: `111111011`). No other cells changed.  
- No other instances of g1 being clicked with value **1** in the trajectory.  

**Rule:**  
When a **g1** cell is clicked and its value is **0**, it flips to **1**. No other cells are affected.  
**Uncertainty:** The behavior for g1 when clicked on a **1** is untested.  

---

#### Glyph g2
**Evidence:**  
- Clicking **E (g2)** when its value was **1** (before: `111111011`) changed it to **0** (after: `111101011`). No other cells changed.  
- Clicking **F (g2)** when its value was **1** (before: `111101000`) changed it to **0** and also changed **H (row 3, column 2)** from **1** to **0** (after: `111100000`).  

**Rule:**  
When a **g2** cell is clicked:  
- If its value is **1**, it flips to **0**.  
- Additionally, if the cell is in **column 3** (e.g., F), it also flips the cell in **row 3, column 2** (H).  
**Uncertainty:**  
- The pattern for g2 is inconsistent. Clicking **E (column 2)** did not affect other cells, but clicking **F (column 3)** did. This suggests position-dependent behavior, but further data is needed to confirm.  

---

#### Glyph g3
**Evidence:**  
- Clicking **I (g3)** when its value was **1** (before: `111101011`) changed it to **0** (after: `111101000`). No other cells changed.  
- No other instances of g3 being clicked with value **0** in the trajectory.  

**Rule:**  
When a **g3** cell is clicked and its value is **1**, it flips to **0**. No other cells are affected.  
**Uncertainty:** The behavior for g3 when clicked on a **0** is untested.  

---

### Application Procedure
1. **For g1:**  
   - If the clicked cell is **g1** and its value is **0**, flip it to **1**. Ignore all other cells.  

2. **For g2:**  
   - If the clicked cell is **g2** and its value is **1**, flip it to **0**.  
   - If the cell is in **column 3**, also flip the cell in **row 3, column 2** (H).  
   - Note: This positional rule is inferred from limited evidence and may require further validation.  

3. **For g3:**  
   - If the clicked cell is **g3** and its value is **1**, flip it to **0**. Ignore all other cells.  

**Unresolved Cases:**  
- g1 and g3 behavior when clicked on **1**.  
- g2 behavior when clicked on **0** or when not in column 3.  

**Trajectory Cited:** H09 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H10">


# Skill for Instance P10: Glyph Transition Rules

## Glyph g1  
**Observed Rule**: Clicking a g1 cell toggles its value (0→1 or 1→0) **regardless of its previous state**.  
**Evidence**:  
- Step 3: Clicking B (g1, value 1) changed it to 0.  
- Step 4: Clicking H (g1, value 0) changed it to 1.  
**Unconfirmed Possibility**: No neighbor changes were observed in these steps, but the rules might involve neighbors if triggered by other conditions (not tested here).  

---

## Glyph g2  
**Observed Rule**: Clicking a g2 cell toggles its value (0→1 or 1→0) **regardless of its previous state**.  
**Evidence**:  
- Step 1: Clicking F (g2, value 1) changed it to 0.  
**Unconfirmed Possibility**: No neighbor changes were observed, but the rules might involve neighbors if triggered by other conditions (not tested here).  

---

## Glyph g3  
**Observed Rule**: Clicking a g3 cell with value **0** toggles its value and the **down neighbor** (if in bounds).  
**Evidence**:  
- Step 2: Clicking A (g3, value 0) changed A to 1 and toggled D (down neighbor) from 0→1.  
**Unconfirmed Possibility**: The rule for g3 when clicking a **1** is unknown (not tested in this trajectory).  

---

## Application Procedure  
1. **Identify the clicked cell's glyph and its value (0 or 1)** before the click.  
2. **Apply the glyph-specific rule**:  
   - **g1/g2**: Toggle the clicked cell's value.  
   - **g3**: If the cell was 0, toggle itself and its down neighbor (if in bounds).  
3. **Clip changes at board boundaries** (e.g., no down neighbor for bottom row cells).  
4. **Apply all changes simultaneously** using the original board state.  

**Note**: This skill is based on the observed trajectory. Untested cases (e.g., g3 on 1, neighbor effects for g1/g2) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H11">


### Glyph Transition Rules (Instance P10)

#### **g1**
**Evidence:**  
- Clicking **D** (g1) in step 2:  
  - Before: D=1 → After: D=0 (toggled).  
- Clicking **D** (g1) in step 6:  
  - Before: D=0 → After: D=1 (toggled).  
- Clicking **H** (g1) is not observed in the trajectory, but the pattern holds for g1.  

**Rule:**  
Clicking a **g1** cell toggles its value (0 ↔ 1).  
**Application:**  
When a **g1** cell is clicked, its value is flipped. No neighboring cells are affected.  

---

#### **g2**  
**Evidence:**  
- Clicking **E** (g2) in step 1:  
  - Before: E=0 → After: E=1 (toggled).  
- Clicking **G** (g2) in step 3:  
  - Before: G=0 → After: G=1 (toggled).  
- Clicking **G** (g2) in step 5:  
  - Before: G=1 → After: G=0 (toggled).  

**Rule:**  
Clicking a **g2** cell toggles its value (0 ↔ 1).  
**Application:**  
When a **g2** cell is clicked, its value is flipped. No neighboring cells are affected.  

---

#### **g3**  
**Evidence:**  
- Clicking **A** (g3) in step 4:  
  - Before: A=1 → After: A=0 (toggled).  

**Rule:**  
Clicking a **g3** cell toggles its value (0 ↔ 1).  
**Application:**  
When a **g3** cell is clicked, its value is flipped. No neighboring cells are affected.  

---

### **Unresolved Cases**  
- **Neighboring Cell Effects:** The trajectory only shows toggling of the clicked cell. The problem statement notes that same-glyph rules might affect neighboring cells differently depending on the clicked cell's state (0 or 1). However, no such effects are observed in the provided data.  
- **Glyph-Specific Rules:** While the trajectory supports a uniform toggle rule for all glyphs, the problem implies that glyphs may have distinct rules. This remains untested due to limited observations.  

### **Conclusion**  
The observed behavior suggests that **all glyphs (g1, g2, g3)** toggle their own value upon being clicked. However, this may not capture glyph-specific or neighbor-affected rules, which are not evidenced in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P10

#### **Glyph g1**
**Observations:**
- Clicking g1 cells toggles their value (0→1 or 1→0) **without affecting neighboring cells**.
  - Example: Clicking **H** (g1, 0) changed H to 1 (Trajectory H12, Step 1).
  - Clicking **D** (g1, 0) changed D to 1 (Step 2).
  - Clicking **H** (g1, 1) changed H to 0 (Step 3).
  - Clicking **B** (g1, 0) changed B to 1 (Step 4).

**Application:**
- When clicking a g1 cell, **toggle its value** (0→1 or 1→0). No other cells are affected.

---

#### **Glyph g2**
**Observations:**
- Only one observed click on a g2 cell (**F**, 0→1 in Step 6). The cell toggled to 1 with **no changes to neighboring cells**.
- **Unconfirmed**: Whether clicking a g2 cell when it is 1 would toggle it back (no data).

**Application:**
- Clicking a g2 cell **toggles its value** (0→1 or 1→0). **No evidence** of neighbor effects. This rule is **provisional** and requires further validation.

---

#### **Glyph g3**
**Observations:**
- Clicking a g3 cell toggles **itself and the cell to its left** (if within bounds).
  - Example: Clicking **I** (g3, 0) toggled **I** and **H** to 1 (Step 5).
  - Clicking **I** (g3, 1) toggled **I** and **H** to 0 (Step 7).

**Application:**
- When clicking a g3 cell, **toggle its value and the cell to its left** (if within board boundaries). For example, clicking **C** (row 1, column 3) would toggle **C** and **B**.

---

### **Unresolved Cases**
- **g2**: Only one observation exists (F, 0→1). Cannot confirm whether clicking a g2 cell when it is 1 toggles it back or affects neighbors.
- **g1/g3**: No evidence of chained effects (e.g., toggling a g1 cell affecting neighbors). All observed changes were isolated to the clicked cell or its immediate left neighbor (g3).
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance P10

---

#### **Glyph g3**  
**Observations**:  
- **Step 1**: Clicking **I (g3)** on value `1` flipped it to `0`.  
- **Step 3**: Clicking **A (g3)** on value `0` flipped it to `1`.  

**Rule**:  
When a cell with glyph **g3** is clicked, it **flips its own value** (0 → 1 or 1 → 0). This applies regardless of the original value.  

**Application**:  
- Clicking any g3 cell toggles its state.  
- No neighboring cells are affected.  

---

#### **Glyph g2**  
**Observations**:  
- **Step 2**: Clicking **F (g2)** on value `0` flipped it to `1`. No other changes.  
- **Step 4**: Clicking **G (g2)** on value `1` flipped **G** to `0` and its right neighbor **H** to `1`.  

**Rule**:  
When a cell with glyph **g2** is clicked:  
- If the cell’s value is **0**, it flips to **1**.  
- If the cell’s value is **1**, it flips **itself** and its **right neighbor** (if within bounds).  

**Application**:  
- For a g2 cell:  
  - **On 0**: Flip only the clicked cell.  
  - **On 1**: Flip the clicked cell and its right neighbor (e.g., G → H, but not I).  

---

#### **Glyph g1**  
**Observations**:  
- No clicks on g1 buttons (**B, D, H**) in the trajectory.  

**Rule**:  
**Unobserved**. The trajectory provides **no evidence** for g1’s behavior. Possible rules cannot be ruled out or confirmed.  

**Application**:  
- **Unknown**. Further data is required to determine how g1 affects the board.  

---

### Summary  
- **g3** and **g2** rules are inferred from the trajectory.  
- **g1** remains undetermined due to lack of observations.  
- Rules apply simultaneously using the original board state, clipping at boundaries.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P10

## Glyph g1
**Rule:** Clicking a g1 cell when its value is **0** toggles it to **1**.  
**Evidence:**  
- Clicking D (initial value 0) in step 3 of trajectory H14 changed D from 0 → 1.  
- Clicking H (initial value 0) in step 4 of H14 changed H from 0 → 1.  
**Unresolved:** No observations of g1 cells clicked when their value is **1**.  

**Application:**  
- If a g1 cell is **0**, toggle it to **1**.  
- If a g1 cell is **1**, the effect is **untested** and **unknown**.  

---

## Glyph g2
**Rule:** Clicking a g2 cell when its value is **1** toggles it to **0** and toggles the cell **immediately to the right** (if in bounds) to **1**.  
**Evidence:**  
- Clicking E (initial value 1) in step 1 of H14 changed E from 1 → 0 and F from 0 → 1.  
- Clicking F (initial value 1) in step 6 of H14 changed F from 1 → 0 (no cell to the right, so only F toggled).  
**Unresolved:** No observations of g2 cells clicked when their value is **0**.  

**Application:**  
- If a g2 cell is **1**, toggle it to **0** and toggle the cell to the right (if in bounds) to **1**.  
- If a g2 cell is **0**, the effect is **untested** and **unknown**.  

---

## Glyph g3
**Rule:** Clicking a g3 cell when its value is **0** toggles it to **1**.  
**Evidence:**  
- Clicking A (initial value 0) in step 2 of H14 changed A from 0 → 1.  
- Clicking I (initial value 0) in step 5 of H14 changed I from 0 → 1.  
**Unresolved:** No observations of g3 cells clicked when their value is **1**.  

**Application:**  
- If a g3 cell is **0**, toggle it to **1**.  
- If a g3 cell is **1**, the effect is **untested** and **unknown**.  

---

## Notes
- All changes are applied **simultaneously** using the **original board state** before the click.  
- **Boundary clipping** is enforced (e.g., no cell to the right of column 3).  
- Rules are **glyph-specific** and **value-dependent** (0 vs. 1).  
- **Unresolved cases** (e.g., g1/g2/g3 clicked on 1, 0) are **not ruled out** but **lack evidence**.  
- This skill is derived from **trajectory H14** and applies to **other boards** with the same glyphs.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Instance P10

## Glyph g1
**Rule:** Clicking a `g1` cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicking `B` (g1, value=1) changed it to 0. No other cells changed.  
- **Step 6:** Clicking `H` (g1, value=0) changed it to 1. No other cells changed.  
**Application:** When a `g1` cell is clicked, its value is flipped. This applies regardless of its initial state (0 or 1).  

---

## Glyph g2
**Rule:**  
- If the clicked `g2` cell is **1**, it toggles to **0**, and the **cell to the right** (if within bounds) toggles to **1**.  
- If the clicked `g2` cell is **0**, it toggles to **1**, and no other cells change.  
**Evidence:**  
- **Step 4:** Clicking `E` (g2, value=1) changed `E` to 0 and `F` (right neighbor) to 1.  
- **Step 5:** Clicking `G` (g2, value=0) changed `G` to 1. No other cells changed.  
**Application:**  
- For a `g2` cell with value **1**, toggle it to 0 and the cell to the right to 1 (if valid).  
- For a `g2` cell with value **0**, toggle it to 1.  

---

## Glyph g3
**Rule:** Clicking a `g3` cell with value **1** toggles it to **0**. The effect of clicking a `g3` cell with value **0** is **unobserved**.  
**Evidence:**  
- **Step 3:** Clicking `I` (g3, value=1) changed it to 0. No other cells changed.  
**Application:**  
- Clicking a `g3` cell with value **1** turns it to 0.  
- **Unresolved:** No evidence exists for clicking a `g3` cell with value 0. The rule for this case remains unknown.  

---

### Notes on Boundary Conditions
- For `g2` cells on the rightmost column (e.g., `I`), clicking them when value=1 would toggle themselves to 0 but **not** affect a nonexistent right neighbor.  
- All changes occur simultaneously based on the **original board state** before the click.  
- This skill applies to all boards with the same glyph definitions, assuming consistent rules across instances.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance P10

#### **Glyph g1**
- **Observed Behavior**: 
  - Clicking a **g1 cell with value 1** toggles **only itself** to 0. 
  - Example: In step 2 of trajectory H16, clicking **B (g1, value 1)** changed B from 1 to 0. Similarly, clicking **D (g1, value 1)** in step 3 changed D from 1 to 0.
- **Unobserved Cases**: 
  - No evidence for **g1 cells with value 0**. The rule for clicking a 0 is **unknown**.
- **Application**: 
  - When clicking a **g1 cell**, check its value. If it is **1**, toggle only itself. If it is **0**, the rule is **not determined** by this trajectory.

#### **Glyph g2**
- **Observed Behavior**: 
  - **No clicks on g2 cells** in trajectory H16. No evidence for transition rules.
- **Unobserved Cases**: 
  - All possible scenarios (clicking g2 on 0 or 1) are **untested**.
- **Application**: 
  - **No rule inferred** for g2. Further data is required to determine its behavior.

#### **Glyph g3**
- **Observed Behavior**: 
  - Clicking a **g3 cell with value 0** toggles **itself and its left neighbor** to 1. 
    - Example: In step 1 of H16, clicking **C (g3, value 0)** changed C (0→1) and B (0→1).
  - Clicking a **g3 cell with value 1** toggles **only itself** to 0. 
    - Example: In step 4 of H16, clicking **I (g3, value 1)** changed I (1→0).
- **Unobserved Cases**: 
  - No evidence for **g3 cells with value 0 at the leftmost column** (e.g., A or D). Boundary behavior for such cases is **unknown**.
- **Application**: 
  - When clicking a **g3 cell**, check its value. If **0**, toggle itself and left neighbor (if within bounds). If **1**, toggle only itself.

---

### **Summary of Supported Rules**
- **g1**: Toggles itself when clicked on 1 (tested in H16). Rule for 0 is **undetermined**.
- **g2**: **No rules** inferred due to lack of interaction in H16.
- **g3**: Toggles itself and left neighbor (if present) when clicked on 0; toggles itself when clicked on 1 (tested in H16).

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check its pre-click value** (0 or 1).
3. **Apply the corresponding rule**:
   - **g1**: Toggle self if value was 1.
   - **g3**: Toggle self and left neighbor (if in bounds) if value was 0; toggle self if value was 1.
   - **g2**: **No rule**—requires additional data.
4. **Clip changes at board boundaries** and apply updates simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P10

## Glyph g1 Transition Rule
**Observations:**  
- Clicking button **B** (glyph g1) when it was `0` toggled it to `1`.  
- No other cells changed in this step.  

**Rule:**  
Clicking a **g1** button toggles its own state (0 ↔ 1), regardless of its current value.  

**Evidence:**  
Trajectory **H17**, step 1:  
- Before: `B=0`  
- After: `B=1`  
- No other changes.  

**Unresolved Cases:**  
- No evidence for clicking a **g1** button when it is `1`.  

---

## Glyph g2 Transition Rule  
**Observations:**  
- Clicking **F** (glyph g2) when it was `1` toggled it to `0`.  
- Clicking **G** (glyph g2) when it was `1` toggled it to `0` and also toggled **H** (cell to the right) from `0` to `1`.  

**Rule:**  
Clicking a **g2** button toggles:  
- Its own state (0 ↔ 1).  
- The cell to the **right** (if within bounds) **only if** the clicked cell was `1`.  

**Evidence:**  
Trajectory **H17**, steps 3–4:  
- Step 3: `F=1` → `F=0` (no right neighbor).  
- Step 4: `G=1` → `G=0`, and `H=0` → `H=1` (right neighbor exists).  

**Unresolved Cases:**  
- No evidence for clicking a **g2** button when it is `0`.  

---

## Glyph g3 Transition Rule  
**Observations:**  
- Clicking **C** (glyph g3) when it was `0` toggled it to `1`.  
- Clicking **I** (glyph g3) when it was `1` toggled it to `0` and also toggled **H** (cell to the left) from `1` to `0`.  

**Rule:**  
Clicking a **g3** button toggles:  
- Its own state (0 ↔ 1).  
- The cell to the **left** (if within bounds) **only if** the clicked cell was `1`.  

**Evidence:**  
Trajectory **H17**, steps 2–5:  
- Step 2: `C=0` → `C=1` (no left neighbor).  
- Step 5: `I=1` → `I=0`, and `H=1` → `H=0` (left neighbor exists).  

**Unresolved Cases:**  
- No evidence for clicking a **g3** button when it is `0` in a position with a left neighbor.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check its value (0 or 1)** before the click.  
3. **Apply the rule for that glyph**:  
   - **g1**: Toggle the clicked cell.  
   - **g2**: Toggle the clicked cell and the cell to the right (if within bounds) **only if** the clicked cell was `1`.  
   - **g3**: Toggle the clicked cell and the cell to the left (if within bounds) **only if** the clicked cell was `1`.  
4. **Clip changes at board boundaries** (e.g., no effect beyond edges).  
5. **Apply all changes simultaneously** using the original board state.  

**Limitations:**  
- Rules are inferred from a single trajectory.  
- No evidence for **g1** when it is `1` or **g2/g3** when they are `0` in positions with neighbors.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance P10

#### Glyph g1
**Observed Rule**:  
When a **g1** cell is clicked **and its value is 1**, it **flips itself** (0 ↔ 1).  

**Evidence**:  
- **Step 2**: Clicking **D (g1, value 1)** flipped **D** from 1 → 0.  
- **Step 5**: Clicking **B (g1, value 1)** flipped **B** from 1 → 0.  

**Unresolved Cases**:  
- No evidence for **g1 clicked on 0** (e.g., if a g1 cell is 0 and clicked, the effect is unknown).  

---

#### Glyph g2  
**Observed Rule**:  
When a **g2** cell is clicked **and its value is 1**, it **flips itself** and the **cell to its right** (if within bounds).  

**Evidence**:  
- **Step 1**: Clicking **E (g2, value 1)** flipped **E** (1 → 0) and **F** (0 → 1).  
- **Step 4**: Clicking **F (g2, value 1)** flipped **F** (1 → 0) (no cell to the right, so only F changes).  

**Unresolved Cases**:  
- No evidence for **g2 clicked on 0** (e.g., if a g2 cell is 0 and clicked, the effect is unknown).  

---

#### Glyph g3  
**Observed Rule**:  
When a **g3** cell is clicked **and its value is 0**, it **flips itself** and the **cell to its left** (if within bounds).  

**Evidence**:  
- **Step 3**: Clicking **C (g3, value 0)** flipped **C** (0 → 1) and **B** (0 → 1).  

**Unresolved Cases**:  
- No evidence for **g3 clicked on 1** (e.g., if a g3 cell is 1 and clicked, the effect is unknown).  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value before the click**:  
   - For **g1**: If value is **1**, flip the cell itself.  
   - For **g2**: If value is **1**, flip the cell and the cell to its **right** (if in bounds).  
   - For **g3**: If value is **0**, flip the cell and the cell to its **left** (if in bounds).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip changes at board boundaries** (e.g., no effect for out-of-bounds neighbors).  

**Note**: Rules are based on observed transitions. Unobserved scenarios (e.g., g1/0, g2/0, g3/1) are **not ruled out** but remain **untested**.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Instance P10

## Glyph g1 (observed in buttons B, D, H)
**Evidence**:  
- Clicking **g1 on 0** toggles itself (e.g., step 1: B=0 → 1).  
- Clicking **g1 on 1** toggles itself and the cell to the right (e.g., step 4: D=1 → 0 and E=1 → 0).  

**Application**:  
When a g1 cell is clicked:  
- If the cell is **0**, toggle it to **1**.  
- If the cell is **1**, toggle it to **0** and the cell to the right (if within bounds) to **0**.  

**Unresolved**:  
Step 5 (clicking B=0) shows no change, conflicting with the rule. This may indicate an edge case or data inconsistency.

---

## Glyph g3 (observed in buttons A, C, I)
**Evidence**:  
- Clicking **g3** toggles itself regardless of its value (e.g., step 2: A=0 → 1; step 6: C=1 → 0).  

**Application**:  
When a g3 cell is clicked, toggle it to **1 - current value**.  

**Unresolved**:  
No evidence of g3 affecting neighboring cells.

---

## Glyph g2 (observed in buttons E, F, G, H)
**Evidence**:  
- Clicking **g2 on 0** toggles itself (e.g., step 3: G=0 → 1).  

**Application**:  
When a g2 cell is clicked and is **0**, toggle it to **1**.  

**Unresolved**:  
No observations of g2 cells with value **1**. The rule for g2 when clicked on **1** remains unknown.  

---

## Summary of Rules
- **g1**: Toggle self on 0; toggle self and right neighbor on 1.  
- **g3**: Toggle self always.  
- **g2**: Toggle self only when 0 (no evidence for 1).  

**Note**: Rules apply to all boards, but unobserved cases (e.g., g2 on 1) require further testing.
</trajectory_skill>

<trajectory_skill id="H20">


# Provisional Skill for Instance P10

## Glyph g1
**Evidence**:  
- Clicking g1 cells toggles their value (0→1 or 1→0).  
  - **Step 1**: Clicking D (g1, value 1) changed it to 0.  
  - **Step 2**: Clicking H (g1, value 0) changed it to 1.  
  - **Step 3**: Clicking D (g1, value 0) changed it to 1.  

**Application**:  
When a g1 cell is clicked, its value flips (0→1 or 1→0). Neighboring cells are unaffected.  

---

## Glyph g2
**Evidence**:  
- Clicking a g2 cell with value **0** toggles itself and its **right neighbor**.  
  - **Step 4**: Clicking G (g2, value 0) toggled G (0→1) and H (1→0).  

**Unresolved Case**:  
- The effect of clicking a g2 cell with value **1** is untested. No observations in the trajectory show this scenario.  

**Application**:  
- If a g2 cell is **0**, clicking it toggles itself and the cell to its **right**.  
- If a g2 cell is **1**, the effect is **unknown** (not observed in this trajectory).  

---

## Glyph g3
**Evidence**:  
- Clicking g3 cells toggles their value (0→1 or 1→0).  
  - **Step 5**: Clicking A (g3, value 1) changed it to 0.  
  - **Step 8**: Clicking I (g3, value 0) changed it to 1.  

**Application**:  
When a g3 cell is clicked, its value flips (0→1 or 1→0). Neighboring cells are unaffected.  

---

### Notes on Uncertainty
- **g2** has an untested case: clicking a g2 cell with value 1.  
- All other glyphs (g1 and g3) show consistent toggling behavior.  
- Rules apply **only to the observed conditions**; unobserved scenarios remain speculative.
</trajectory_skill>