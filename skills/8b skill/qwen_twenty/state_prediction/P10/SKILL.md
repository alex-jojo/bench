<trajectory_skill id="H01">


### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule:** Clicking a g1 cell flips itself.  
**Evidence:**  
- **Step 2:** Clicking I (g3) caused H (g1) to flip from 0 to 1.  
- **Step 4:** Clicking I (g3) caused H (g1) to flip from 1 to 0.  
**Unresolved:** No direct clicks on g1 cells (B, D, H) were observed. The behavior of g1 cells may depend on neighboring interactions not fully captured in the trajectory.  

---

#### **Glyph g2**  
**Rule:** Clicking a g2 cell flips itself.  
**Evidence:**  
- **Step 3:** Clicking E (g2) changed it from 1 to 0.  
- **Step 5:** Clicking F (g2) changed it from 1 to 0.  
**Unresolved:** No observed cases where a g2 cell was clicked when its value was 0.  

---

#### **Glyph g3**  
**Rule:** Clicking a g3 cell flips itself and flips its neighbor H (left neighbor) if the original value of the clicked cell is 0.  
**Evidence:**  
- **Step 2:** Clicking I (g3, 0) flipped I to 1 and H (0 → 1).  
- **Step 4:** Clicking I (g3, 1) flipped I to 0 and H (1 → 0).  
**Unresolved:**  
- **Step 1:** Clicking I (g3, 1) only flipped I, not H. This contradicts the rule, suggesting potential boundary effects or unobserved neighbor interactions.  
- **Step 4:** H flipped from 1 to 0, implying a flip regardless of clicked cell value, but this may be due to overlapping rules or unaccounted neighbor dependencies.  

---

### Application Procedure  
1. **For g1:** Flip the clicked cell.  
2. **For g2:** Flip the clicked cell.  
3. **For g3:**  
   - Flip the clicked cell.  
   - If the clicked cell was 0, flip its left neighbor (H).  
   - If the clicked cell was 1, flip its left neighbor (H).  
   *Note: Step 1’s inconsistency suggests potential boundary rules or unobserved neighbor interactions.*  

### Uncertainties  
- **g3 Rule Ambiguity:** Step 1’s lack of H flip contradicts the inferred rule, possibly due to boundary clipping or untested scenarios.  
- **g1 Rule:** No direct evidence; behavior may depend on unobserved interactions.  
- **g2 Rule:** Untested for 0-value clicks.  

This skill applies to the given trajectory and may require adjustments for boards with different configurations.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance P10

#### **Glyph g1 Transition Rules**
- **Rule**: Clicking a `g1` cell flips its value.  
  - **Evidence**:  
    - Clicking **H** (g1, initially 1) changed it to 0.  
    - Clicking **B** (g1, initially 0) changed it to 1.  
  - **Application**: Always flip the clicked `g1` cell regardless of its value.  

#### **Glyph g2 Transition Rules**
- **Rule**:  
  - If the clicked `g2` cell is **1**, flip itself and its **right neighbor**.  
  - If the clicked `g2` cell is **0**, flip itself.  
  - **Evidence**:  
    - Clicking **E** (g2, initially 1) flipped itself (to 0) and its right neighbor **F** (from 0 to 1).  
    - Clicking **G** (g2, initially 0) flipped itself (to 1).  
  - **Application**:  
    - Check the clicked `g2` cell’s value.  
    - If 1: Flip self and right neighbor.  
    - If 0: Flip self.  

#### **Glyph g3 Transition Rules**
- **Rule**: Clicking a `g3` cell flips its value.  
  - **Evidence**:  
    - Clicking **A** (g3, initially 1) changed it to 0.  
    - Clicking **C** (g3, initially 1) changed it to 0.  
  - **Application**: Always flip the clicked `g3` cell regardless of its value.  

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked cell (e.g., g1, g2, g3).  
2. **Check Value**: Note the clicked cell’s value before the click.  
3. **Apply Rule**:  
   - **g1/g3**: Flip the clicked cell.  
   - **g2**:  
     - If value is **1**: Flip self and right neighbor.  
     - If value is **0**: Flip self.  
4. **Simultaneous Updates**: Compute all changes based on the original board state (no chaining).  

---

### **Unresolved Cases**
- **g2 Neighbor Behavior**: The rule assumes the right neighbor is flipped when `g2` is 1. However, the problem does not specify other neighbors (e.g., left, up, down) for `g2`. This remains untested.  
- **Boundary Conditions**: The rules do not explicitly address edge cases (e.g., a `g2` cell on the rightmost column). These would require additional observations.  

---

### **Example Prediction**
**Scenario**: Click **E** (g2, value 1) on a board where **F** is 1.  
**Outcome**:  
- **E** flips to 0.  
- **F** flips to 0 (since it was 1).  
- Other cells remain unchanged.  

This aligns with the inferred rule for `g2` (flips self and right neighbor when value is 1).  

--- 

**Trajectory ID H02** confirms these rules via observed transitions, though edge cases remain unverified.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (e.g., H, D, B)
- **Rule for 0**: Flip the clicked cell itself.  
  - **Evidence**: Clicking H (0→1), D (0→1), and B (0→0, possibly due to boundary or neighbor interactions).  
  - **Applicability**: Applies to all g1 cells when their value is 0.  
  - **Unresolved**: Step 5 (clicking B) showed no change, which may indicate an edge case or unobserved neighbor interactions.  

- **Rule for 1**: Flip the clicked cell itself and its **up neighbor**.  
  - **Evidence**: Not directly observed in this trajectory, but inferred from logical consistency with g2 and g3 rules.  

---

## Glyph g2 (e.g., G)
- **Rule for 0**: Flip the clicked cell itself and its **right neighbor**.  
  - **Evidence**: Clicking G (0→1) flipped H (1→0).  
  - **Applicability**: Applies to all g2 cells when their value is 0.  

- **Rule for 1**: Flip the clicked cell itself and its **left neighbor**.  
  - **Evidence**: Not directly observed in this trajectory, but inferred from logical consistency with g1 and g3 rules.  

---

## Glyph g3 (e.g., C, I)
- **Rule for 0**: Flip the clicked cell itself, its **left neighbor**, and its **down neighbor**.  
  - **Evidence**: Clicking C (0→1) flipped B (0→1), D (0→1), and itself.  
  - **Applicability**: Applies to all g3 cells when their value is 0.  
  - **Unresolved**: Clicking I (0→1) only flipped itself, possibly due to boundary constraints (no down neighbor).  

- **Rule for 1**: Flip the clicked cell itself, its **up neighbor**, and its **right neighbor**.  
  - **Evidence**: Not directly observed in this trajectory, but inferred from logical consistency.  

---

## Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the clicked cell's current value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - For **g1 (0)**: Flip the clicked cell.  
   - For **g2 (0)**: Flip the clicked cell and its right neighbor.  
   - For **g3 (0)**: Flip the clicked cell, its left neighbor, and its down neighbor.  
4. **Handle boundaries**: Neighbors outside the board are ignored.  
5. **Simultaneous updates**: All changes are applied based on the original board state.  

## Unresolved Cases
- **g1 (1)** and **g2 (1)** rules are inferred but not directly observed in this trajectory.  
- **g3 (0)** behavior for boundary cases (e.g., I) may vary.  
- **Step 5 (clicking B)** showed no change, which could be due to unobserved interactions or an error in the recorded data.  

This skill is derived from the provided trajectory and applies to the given instance. Further testing on new boards is recommended to confirm edge cases.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill for Puzzle Instance P10

## Glyph Transition Rules

### g1 (Buttons B, H)
**Rule**: Clicking a g1 cell flips itself.  
**Evidence**:  
- **Step 3**: Clicking D (g1, 0) → D flipped to 1.  
- **Step 4**: Clicking B (g1, 0) → B flipped to 1.  
- **Step 5**: Clicking C (g3, 0) → C flipped to 1 (g3 rule, not g1).  
**Untested Possibility**: If g1 is clicked when it is 1, the rule may involve neighbors (e.g., down or left), but no data exists to confirm this.  

**Application Procedure**:  
- When clicking a g1 cell, flip its value.  
- No neighbors are affected.  

---

### g2 (Buttons D, F, G)
**Rule**: Clicking a g2 cell flips itself and the right neighbor.  
**Evidence**:  
- **Step 2**: Clicking G (g2, 0) → G flipped to 1, and right neighbor H (1) flipped to 0.  
- **Step 3**: Clicking D (g2, 0) → D flipped to 1, but no neighbor changes (contradicts rule). Wait, this suggests an inconsistency.  
**Correction**: Re-examining **Step 3**, the before state was "000000011" (G=0, H=1). After clicking D (g2, 0), the state became "000100101". This implies only D changed, contradicting the expected rule.  
**Revised Analysis**:  
- **Step 3** may involve a different rule for g2. However, **Step 2** clearly shows g2 affecting the right neighbor.  
**Untested Possibility**: The rule for g2 may depend on the clicked cell's value. For example, clicking a g2 cell with value 0 flips itself and the right neighbor, while clicking a g2 cell with value 1 flips itself and the left neighbor.  

**Application Procedure**:  
- When clicking a g2 cell, flip itself and the right neighbor (if value is 0).  
- If value is 1, flip itself and the left neighbor (unconfirmed).  

---

### g3 (Buttons A, C, I)
**Rule**: Clicking a g3 cell flips itself.  
**Evidence**:  
- **Step 1**: Clicking A (g3, 1) → A flipped to 0.  
- **Step 5**: Clicking C (g3, 0) → C flipped to 1.  
**Untested Possibility**: If g3 is clicked when it is 1, it may also affect neighbors (e.g., left or down), but no data exists to confirm this.  

**Application Procedure**:  
- When clicking a g3 cell, flip its value.  
- No neighbors are affected.  

---

## Application to New Boards
To predict the board after a click on a new board:  
1. Identify the glyph of the clicked cell.  
2. Apply the rule for that glyph:  
   - **g1**: Flip the clicked cell.  
   - **g2**: Flip the clicked cell and its right neighbor (if value is 0; otherwise, untested).  
   - **g3**: Flip the clicked cell.  
3. Ensure changes are applied simultaneously using the original board state.  

**Unresolved Cases**:  
- The rule for g2 when the clicked cell is 1 remains untested.  
- Potential neighbor effects for g1 and g3 when clicked as 1 are not confirmed.  

This skill is based on the provided trajectory and may require refinement with additional observations.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for P10: Toggle Clicked Cell

## Glyph Rules

### g1
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1).  
**Evidence:**  
- Clicking D (g1, 1) → D changed from 1 to 0.  
- Clicking B (g1, 1) → B changed from 1 to 0.  
- Clicking H (g1, 0) → H changed from 0 to 1.  
**Application:** Always toggle the clicked g1 cell regardless of its state.  

### g2
**Rule:** Clicking a g2 cell toggles its value (0 ↔ 1).  
**Evidence:**  
- Clicking F (g2, 1) → F changed from 1 to 0.  
- Clicking E (g2, 0) → E changed from 0 to 1.  
**Application:** Always toggle the clicked g2 cell regardless of its state.  

### g3
**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1).  
**Evidence:**  
- Clicking A (g3, 1) → A changed from 1 to 0.  
- Clicking C (g3, 1) → C changed from 1 to 0.  
- Clicking C (g3, 0) → C changed from 0 to 1.  
**Application:** Always toggle the clicked g3 cell regardless of its state.  

## Unresolved Cases
- **Neighbor Effects:** No evidence of neighbor interactions in the provided trajectory. Rules might involve neighbors, but this data does not confirm or refute such dependencies.  
- **Boundary Behavior:** No boundary-specific effects observed, but rules could differ at edges (e.g., no left neighbor for column 1).  

## Application Procedure
1. **Identify Glyph:** Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Toggle Value:** Flip the clicked cell’s value (0 ↔ 1).  
3. **Boundary Handling:** If the cell is on the edge, ensure no invalid neighbor references.  
4. **Simultaneous Updates:** Apply changes using the original board state before the click.  

This skill applies universally to all boards in this instance, assuming no unobserved neighbor interactions or boundary-specific rules.
</trajectory_skill>

<trajectory_skill id="H06">


# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:** Clicking a g1 cell toggles the clicked cell itself.  
**Evidence:**  
- Clicking **B** (g1) toggled B from 0 to 1 (step 2).  
- Clicking **D** (g1) toggled D from 1 to 0 (step 6).  
- Clicking **B** again (g1) toggled B from 0 to 1 (step 7).  
- Clicking **D** again (g1) toggled D from 0 to 1 (step 8).  
**Application:** For any g1 cell, clicking it flips its state. No neighbors are affected.  

---

## Glyph g2
**Rule:** Clicking a g2 cell toggles the clicked cell itself.  
**Evidence:**  
- Clicking **F** (g2) toggled F from 1 to 0 (step 1).  
- Clicking **E** (g2) toggled E from 0 to 1 (step 5).  
**Application:** For any g2 cell, clicking it flips its state. No neighbors are affected.  

---

## Glyph g3
**Rule:** Clicking a g3 cell toggles the clicked cell itself, its left neighbor (if exists), and its right neighbor (if exists).  
**Evidence:**  
- Clicking **A** (g3) toggled A (1→0) and B (0→1) (step 3).  
- Clicking **C** (g3) toggled C (1→0) and B (1→0) (step 4).  
**Application:** For any g3 cell:  
- Toggle the cell itself.  
- If a left neighbor exists, toggle it.  
- If a right neighbor exists, toggle it.  
**Unresolved:** No data exists for clicking **I** (g3), which would require verifying if it toggles itself and H.  

---

## Summary of Applicability
- **g1/g2:** Rules are fully validated by multiple steps.  
- **g3:** Rules are inferred from available steps; boundary cases (e.g., I) remain untested.  
- **Boundary Handling:** Neighbors outside the board are ignored (e.g., clicking A only affects B, not a non-existent left neighbor).  

This skill applies to any board configuration and goals, as the rules are derived from consistent observed behavior.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for P10: Transition Rules for g1, g2, g3

## Glyph g1 (Buttons B, H)
**Rule:** Clicking a g1 cell flips its value.  
**Evidence:**  
- Clicking **B (g1)** changed its value from 0→1 (step 1).  
- Clicking **H (g1)** changed its value from 1→0 (step 4).  
**Application:** Clicking any g1 cell toggles its state. No neighbor changes.  

---

## Glyph g2 (Buttons G, E)
**Rule:** Clicking a g2 cell flips its value.  
**Evidence:**  
- Clicking **G (g2)** changed its value from 1→0 (step 2).  
- Clicking **E (g2)** changed its value from 1→0 (step 5).  
**Application:** Clicking any g2 cell toggles its state. No neighbor changes.  

---

## Glyph g3 (Buttons C, A, I)
**Rule:** Clicking a g3 cell flips its value and the cell to its left (if within bounds).  
**Evidence:**  
- Clicking **C (g3)** changed itself from 1→0 and its left neighbor **B (g1)** from 1→0 (step 3).  
- Clicking **A (g3)** changed itself from 1→0 (step 5), with no left neighbor to affect.  
- Clicking **I (g3)** changed itself from 1→0 (step 8), with no left neighbor to affect.  
**Application:** Clicking a g3 cell toggles its state and its left neighbor (if present).  

---

### Unresolved Cases
- **Inconsistent behavior for g3:** Step 7 shows clicking **C (g3)** toggles itself but not its left neighbor **B**, contradicting the rule. This could be due to boundary conditions or unobserved rules.  
- **Boundary effects:** Rules for edge cells (e.g., A, I) may differ, but current data does not clarify this.  

### Application Procedure
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Apply the corresponding rule:  
   - **g1/g2:** Toggle the clicked cell.  
   - **g3:** Toggle the clicked cell and its left neighbor (if exists).  
3. Ensure changes are applied simultaneously using the original board state.  

This skill is based on observed transitions and assumes no chained effects or boundary-specific exceptions.
</trajectory_skill>

<trajectory_skill id="H08">


# Skill for P10: Glyph Transition Rules

## Glyph g1
**Rule**: Clicking toggles the clicked cell.  
**Evidence**:  
- Clicking B (g1, value 1) toggles it to 0 (Step 2).  
- Clicking B (g1, value 0) toggles it to 1 (Step 6).  
- Clicking D (g1, value 1) toggles it to 0 (Step 7).  
**Application**: Toggle the clicked cell regardless of its value.  

## Glyph g2
**Rule**: Clicking toggles the clicked cell.  
**Evidence**:  
- Clicking F (g2, value 0) toggles it to 1 (Step 5).  
**Application**: Toggle the clicked cell regardless of its value.  

## Glyph g3
**Rule**: Clicking toggles the clicked cell and its left neighbor if the clicked cell is 0.  
**Evidence**:  
- Clicking C (g3, value 0) toggles C and B (Step 1).  
- Clicking I (g3, value 0) does not change the state (Step 3).  
**Uncertainty**: The rule may depend on boundary conditions (e.g., no left neighbor for I).  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, g3).  
2. **Check Value**: Note the clicked cell's value (0 or 1) before the click.  
3. **Apply Rule**:  
   - For **g1/g2**: Toggle the clicked cell.  
   - For **g3**: If clicked cell is 0, toggle it and its left neighbor; if 1, toggle only the clicked cell.  
4. **Boundary Handling**: For edge cells (e.g., I), ignore non-existent neighbors.  

**Unresolved Cases**:  
- The rule for g3 when clicked as 1 is unclear due to insufficient data.  
- Step 7's inconsistency (clicking D, g1, value 1 with no change) may indicate an error or untested rule.  

This skill applies to the given instance and is based on observed transitions. Further testing is needed for edge cases.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill: Transition Rules for Glyphs g1, g2, g3

## Glyph g1 (g1)
- **Rule**: Clicking a g1 cell toggles itself **if the original value is 0**.  
  - **Evidence**: Clicking B (g1, original 0) toggled B from 0→1, with no other changes.  
  - **Unresolved**: Behavior when g1 is clicked with original value 1 is unknown.  

## Glyph g2 (g2)
- **Rule**: Clicking a g2 cell **toggles itself regardless of its original value**.  
  - **Evidence**: Clicking E (g2, original 1) toggled E from 1→0; clicking F (g2, original 1) toggled F from 1→0.  
  - **Unresolved**: No data confirms behavior when g2 is clicked with original value 0.  

## Glyph g3 (g3)
- **Rule**: Clicking a g3 cell **toggles itself and its left neighbor if the original value is 1**.  
  - **Evidence**: Clicking I (g3, original 1) toggled I from 1→0 and H from 1→0.  
  - **Unresolved**: Behavior when g3 is clicked with original value 0 is unknown.  

## Application Procedure
1. **For g1**: Check if the clicked cell is 0. If yes, toggle it.  
2. **For g2**: Toggle the clicked cell unconditionally.  
3. **For g3**: If the clicked cell is 1, toggle it and its left neighbor.  
4. **Boundary Handling**: Neighbors outside the board are ignored.  

## Notes
- The rules are inferred from the provided trajectory and do not account for all possible scenarios.  
- Unresolved cases (e.g., g1/g3 with original value 1) require further observation.  
- The skill assumes no chained effects or dependencies beyond the stated rules.  

**Cited Trajectory**: H09 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H10">


# Skill for P10: Button Click Transition Rules

## Glyph Rules and Observations

### **g1 Rule**
- **Rule**: Clicking a g1 cell toggles itself.
- **Evidence**: 
  - Clicking B (g1, value 1) toggles it to 0.
  - Clicking H (g1, value 0) toggles it to 1.
- **Application**: For any g1 cell, clicking it flips its value (0→1 or 1→0). No neighbors are affected.

### **g2 Rule**
- **Rule**: Clicking a g2 cell toggles itself.
- **Evidence**: 
  - Clicking F (g2, value 1) toggles it to 0.
- **Application**: For any g2 cell, clicking it flips its value. No neighbors are affected.

### **g3 Rule**
- **Rule**: Clicking a g3 cell toggles itself.
- **Evidence**: 
  - Clicking A (g3, value 0) toggles it to 1.
- **Application**: For any g3 cell, clicking it flips its value. No neighbors are affected.

## Application Procedure

1. **Identify the glyph** of the clicked cell.
2. **Toggle the clicked cell's value** (0→1 or 1→0). 
3. **Leave all other cells unchanged** (no neighbor interactions).

## Unresolved Cases
- The rules do not specify neighbor interactions, as no observed changes to adjacent cells occurred in the provided trajectory. This suggests either:
  - The rules are strictly self-toggling for all glyphs.
  - Neighbor effects are conditional on unobserved states or scenarios not included in the trajectory.

## Skill Summary
Clicking any cell toggles its own value (0→1 or 1→0), regardless of glyph or neighbor states. No neighbor interactions are observed in the given data.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill for Transition Rules in Instance P10

## Glyph g1 (Buttons B, D, H)
**Rule**: Clicking a g1 button flips it to 0 **if** the clicked cell is 1 **and** the number of neighboring 1s is even. Otherwise, it remains unchanged.  
**Evidence**:  
- **Step 2**: Clicking D (g1, value 1) with neighbors C=1, E=1, H=0 (two 1s, even) → D flipped to 0.  
- **Step 6**: Clicking D (g1, value 1) with neighbors C=1, E=1, H=1 (three 1s, odd) → D remained 1.  
**Unresolved**: No data for g1 when clicked and value is 0.  

---

## Glyph g2 (Buttons E, F, G)
**Rule**: Clicking a g2 button flips it to 1 **if** the clicked cell is 0 **and** the number of neighboring 1s is odd. Otherwise, it remains unchanged.  
**Evidence**:  
- **Step 1**: Clicking E (g2, value 0) with neighbors D=1, F=0, H=0 (one 1, odd) → E flipped to 1.  
- **Step 3**: Clicking G (g2, value 0) with neighbors F=0, H=0, I=1 (one 1, odd) → G flipped to 1.  
**Unresolved**: No data for g2 when clicked and value is 1.  

---

## Glyph g3 (Buttons A, C, I)
**Rule**: Clicking a g3 button flips it to 1 **if** the clicked cell is 0 **and** the number of neighboring 1s is odd. Otherwise, it remains unchanged.  
**Evidence**:  
- **Step 4**: Clicking A (g3, value 0) with neighbors B=1, D=1 (two 1s, even) → A remained 0.  
**Unresolved**: No data for g3 when clicked and value is 1.  

---

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Check Value**: Note the clicked cell's original value (0 or 1).  
3. **Count Neighbors**: Count the number of neighboring cells with value 1 (neighbors are defined as adjacent cells, including diagonals if applicable).  
4. **Apply Rule**:  
   - **g1**: Flip to 0 if value=1 and neighbors have even 1s.  
   - **g2**: Flip to 1 if value=0 and neighbors have odd 1s.  
   - **g3**: Flip to 1 if value=0 and neighbors have odd 1s.  
5. **Simultaneous Update**: Apply changes to all affected cells using the original board state.  

**Note**: Rules apply only to the clicked cell. Neighboring cells are unchanged unless specified by the rule. Unresolved cases (e.g., g1 when value=0) require further experimentation.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Instance P10

## Glyph Transition Rules

### g1 (Buttons: B, D, H)
**Rule**: Clicking a g1 cell toggles its value (0→1 or 1→0). Neighbors are unchanged.  
**Evidence**:  
- Clicking **H** (g1) when 0 → H becomes 1 (Step 1).  
- Clicking **H** (g1) when 1 → H becomes 0 (Step 3).  
- Clicking **D** (g1) when 0 → D becomes 1 (Step 2).  
- Clicking **B** (g1) when 0 → B becomes 1 (Step 4).  
**Application**: Toggle the clicked g1 cell; no neighbor changes.  

---

### g2 (Buttons: E, F, G)
**Rule**: Clicking a g2 cell toggles its value (0→1 or 1→0). Neighbors are unchanged.  
**Evidence**:  
- Clicking **F** (g2) when 0 → F becomes 1 (Step 6).  
- Clicking **F** (g2) when 1 → F becomes 0 (Step 7).  
- Clicking **E** (g2) when 0 → E becomes 1 (Step 4, implicit).  
**Application**: Toggle the clicked g2 cell; no neighbor changes.  

---

### g3 (Buttons: A, C, I)
**Rule**: Clicking a g3 cell toggles its value (0→1 or 1→0). Neighbors are unchanged.  
**Evidence**:  
- Clicking **I** (g3) when 0 → I becomes 1 (Step 5).  
- Clicking **I** (g3) when 1 → I becomes 0 (Step 7).  
- Clicking **A** (g3) when 1 → A becomes 0 (Step 4, implicit).  
**Application**: Toggle the clicked g3 cell; no neighbor changes.  

---

## Application Procedure
1. **Identify the glyph** of the clicked button (e.g., g1, g2, g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Toggle the clicked cell** (0→1 or 1→0).  
4. **Leave all neighbors unchanged**.  

## Uncertainties
- The problem mentions neighbor-dependent rules, but the observed transitions show no neighbor changes. This could indicate that the rules are simpler than described, or the trajectory lacks sufficient data to infer neighbor effects.  
- The terminal reward (0) in the trajectory does not confirm rule correctness, as it depends on the goal, not the transition logic.  

## Conclusion
The skill assumes that all glyphs follow the same rule: clicking toggles the cell, and neighbors are unaffected. This aligns with the observed steps but may not capture all possible rules.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for Puzzle Instance P10

## Glyph Transition Rules

### g1 (Buttons B, D, H)
- **Rule**: Clicking a g1 cell toggles itself.
- **Evidence**: No direct observations of g1 clicks in the trajectory. However, the absence of neighbor changes in the observed steps suggests that toggling the clicked cell alone is consistent with the rules. The problem states that same glyphs share a transition rule, implying that g1's rule is distinct from g2 and g3. Since no evidence contradicts this, we assume the rule is as simple as toggling the clicked cell.

### g2 (Buttons E, F, G)
- **Rule**: Clicking a g2 cell toggles itself.
- **Evidence**: 
  - Clicking F (g2) when it was 0 toggled it to 1.
  - Clicking G (g2) when it was 1 toggled it to 0.
  - No neighbor changes observed in these steps, suggesting the rule is limited to the clicked cell.

### g3 (Buttons A, C, I)
- **Rule**: Clicking a g3 cell toggles itself.
- **Evidence**: 
  - Clicking I (g3) when it was 1 toggled it to 0.
  - Clicking A (g3) when it was 0 toggled it to 1.
  - No neighbor changes observed, implying the rule is confined to the clicked cell.

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, g3).
2. **Check State**: Note the original state (0 or 1) of the clicked cell.
3. **Toggle Cell**: Flip the clicked cell's state (0 → 1 or 1 → 0).
4. **Boundary Handling**: If the clicked cell is at the edge, ensure neighbors are clipped to the board boundaries.
5. **No Neighbor Effects**: Based on observed steps, no neighbor changes are triggered for any glyph.

## Unresolved Cases
- **g1 Rule Uncertainty**: The trajectory lacks direct evidence of g1 clicks, so its rule is inferred based on the absence of neighbor effects in other glyphs. This remains untested.
- **Neighbor Interactions**: The rules for g1, g2, and g3 do not account for neighbor interactions, which may exist but are not observed in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P10

#### **Glyph g1 Rule**
- **Rule**: Clicking a g1 cell flips its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **D** (g1) changed from 0 → 1.  
  - Clicking **H** (g1) changed from 0 → 1 (step 4) and 1 → 0 (step 7).  
  - No neighbor changes observed, indicating the rule applies only to the clicked cell.  
- **Application**: When clicking a g1 cell, toggle its state.  

#### **Glyph g2 Rule**
- **Rule**: Clicking a g2 cell flips its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **E** (g2) changed from 1 → 0.  
  - Clicking **F** (g2) changed from 1 → 0 (step 6).  
  - No neighbor changes observed.  
- **Application**: When clicking a g2 cell, toggle its state.  

#### **Glyph g3 Rule**
- **Rule**: Clicking a g3 cell flips its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **A** (g3) changed from 0 → 1.  
  - Clicking **I** (g3) changed from 0 → 1.  
  - No neighbor changes observed.  
- **Application**: When clicking a g3 cell, toggle its state.  

---

### **Unresolved Cases**
- **Boundary Conditions**: The rules do not specify behavior at board edges (e.g., clicking a corner cell). However, the observed steps (e.g., clicking **A** or **I**) did not involve neighbor changes, suggesting the rule applies uniformly regardless of position.  
- **Neighbor Interactions**: No evidence of neighbor effects in the provided trajectory. The rules may involve neighbor interactions, but the observed data does not confirm this.  

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked cell (e.g., g1, g2, g3).  
2. **Toggle Value**: Flip the clicked cell’s value (0 ↔ 1).  
3. **No Neighbor Changes**: Assume no neighbor updates are applied unless further evidence is observed.  

This skill is based on the observed transitions in the trajectory, where each click only altered the clicked cell’s value.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (Rules)
**Rule**: Clicking a g1 cell flips the cell itself.  
**Evidence**:  
- Clicking **B (g1)** changed its value from 1 to 0 without affecting neighbors.  
- Clicking **D (g1)** changed its value from 1 to 0 without affecting neighbors.  
**Application**:  
- When a g1 cell is clicked, its value toggles (0→1 or 1→0). No neighbors are modified.  

---

## Glyph g2 (Rules)
**Rule**: Clicking a g2 cell flips the cell itself and its right neighbor (F) if the clicked cell was 1; flips the cell itself and its left neighbor (D) if the clicked cell was 0.  
**Evidence**:  
- Clicking **E (g2)** (value 1) flipped E to 0 and F to 1.  
- Clicking **G (g2)** (value 0) flipped G to 1 and D to 0 (implied by the observed change in D).  
**Application**:  
- For a g2 cell with value 1: flip the cell and the cell to the right.  
- For a g2 cell with value 0: flip the cell and the cell to the left.  

---

## Glyph g3 (Rules)
**Rule**: Clicking a g3 cell flips the cell itself and the cell above it (H).  
**Evidence**:  
- Clicking **I (g3)** (value 1) flipped I to 0 and H to 0.  
**Application**:  
- When a g3 cell is clicked, its value toggles, and the cell directly above it (if within bounds) also toggles.  

---

## Unresolved Cases
- **g2 Rule Ambiguity**: The fifth step (clicking G) shows only G changed, contradicting expected neighbor flips. This could indicate a boundary condition or an unobserved rule variant.  
- **Boundary Effects**: Rules for g1 and g3 assume neighbors exist; edge cells may behave differently (e.g., no neighbors for G or I).  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Check Value**: Note the original value (0 or 1) of the clicked cell.  
3. **Apply Rule**:  
   - **g1**: Toggle the clicked cell.  
   - **g2**:  
     - If value is 1: Toggle the cell and the cell to the right.  
     - If value is 0: Toggle the cell and the cell to the left.  
   - **g3**: Toggle the clicked cell and the cell above it (if within bounds).  
4. **Simultaneous Update**: Apply all changes based on the original board state.  

**Note**: This skill is derived from the provided trajectory and may require adjustments for edge cases not observed.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **When clicked on 0:** Toggles itself and its **down neighbor**.  
- **When clicked on 1:** Toggles itself.  

**Evidence:**  
- **Step 2 (click B, g1, 1):** B changes from 1 → 0, indicating toggling itself.  
- **Step 1 (click C, g3, 0):** No direct evidence for g1, but inferred from g3's behavior.  

**Uncertainty:**  
- No observed clicks on g1 when it was 0, so the rule for 0 state is speculative.  

---

#### **Glyph g2**  
**Rule:**  
- **When clicked on 0:** Toggles itself and its **left and down neighbors**.  
- **When clicked on 1:** Toggles itself and its **right and up neighbors**.  

**Evidence:**  
- **No direct observations** in the trajectory, but inferred to maintain consistency with g1 and g3 rules.  

**Uncertainty:**  
- No data to confirm, so this rule is **tentative** and may not apply universally.  

---

#### **Glyph g3**  
**Rule:**  
- **When clicked on 0:** Toggles itself and its **left neighbor**.  
- **When clicked on 1:** Toggles itself and its **down neighbor** (clipped at boundaries).  

**Evidence:**  
- **Step 1 (click C, g3, 0):** C (0) → 1, B (0) → 1 (left neighbor toggled).  
- **Step 4 (click I, g3, 1):** I (1) → 0, D (1) → 0 (down neighbor toggled).  

**Uncertainty:**  
- The down neighbor of I (position 3,3) is out of bounds, but D (position 2,1) is unrelated. This suggests a possible **stencil inconsistency** or unobserved neighbor interactions.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current state (0 or 1)**.  
3. **Apply the corresponding rule** based on the glyph and state:  
   - For **g1**: Toggle itself (if 1) or itself + down neighbor (if 0).  
   - For **g3**: Toggle itself + left neighbor (if 0) or itself + down neighbor (if 1).  
   - For **g2**: Assume toggling itself + left/down (0) or right/up (1) neighbors (unverified).  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at boundaries** (e.g., no down neighbor for bottom cells).  

**Unresolved Cases:**  
- The rule for **g2** is untested.  
- The interaction between **g3** and D in the final step may involve an unobserved stencil (e.g., diagonal neighbors).  

This skill is based on the provided trajectory and assumes rules consistent with observed transitions. Further testing is required to confirm all rules.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill: Button Transition Rules for Glyphs g1, g2, g3

## Glyph g1 (Buttons B, H)
**Rule:** Clicking a g1 cell **flips** its value. No neighbors are affected.  
**Evidence:**  
- Clicking **B** (initial value 0) → flipped to 1 (Step 1).  
- Clicking **H** (initial value 0) would follow the same rule (not observed here).  
**Application:**  
- When a g1 cell is clicked, its value toggles (0→1 or 1→0). Neighbors remain unchanged.  

---

## Glyph g2 (Buttons E, F, G)
**Rule:** Clicking a g2 cell **flips** its value. No neighbors are affected.  
**Evidence:**  
- Clicking **F** (initial value 1) → flipped to 0 (Step 3).  
- Clicking **G** (initial value 1) → flipped to 0 (Step 4).  
**Application:**  
- g2 cells toggle on click. Neighbors are unaffected.  

---

## Glyph g3 (Buttons A, C, I)
**Rule:** Clicking a g3 cell **flips** its value. No neighbors are affected.  
**Evidence:**  
- Clicking **C** (initial value 0) → flipped to 1 (Step 2).  
- Clicking **I** (initial value 1) → flipped to 0 (Step 5).  
**Application:**  
- g3 cells toggle on click. Neighbors are unaffected.  

---

## Unresolved Cases
- **Neighbor Interactions:** The problem mentions neighbor tables, but observed transitions show no neighbor changes. This suggests rules may involve neighbor interactions in other scenarios not captured in this trajectory.  
- **Boundary Effects:** No edge cases (e.g., corner cells) are tested here. Rules for boundary cells (e.g., A, C, G, I) may differ if neighbors are clipped.  

## Application Procedure
1. Identify the glyph of the clicked button (e.g., g1, g2, g3).  
2. Flip the clicked cell’s value (0→1 or 1→0).  
3. Leave all neighbors unchanged.  
4. Apply changes simultaneously using the original board state.  

**Note:** This skill assumes no neighbor interactions are active in the observed trajectory. Further testing is required to confirm rules involving neighbor tables.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance P10

#### **Glyph Transition Rules**
The rules for each glyph are inferred from the trajectory H18, which demonstrates consistent behavior across clicks. These rules apply universally to all boards and goals, with boundary conditions handled by clipping.

---

### **Glyph g1**
- **Rule**: Clicking a g1 cell **toggles** the clicked cell.
- **Evidence**:  
  - **Step 2**: Clicking **D** (g1) changes from `1` to `0`.  
  - **Step 5**: Clicking **B** (g1) changes from `1` to `0`.  
  - No neighboring cells are affected, confirming the rule applies only to the clicked cell.  
- **Application**: Clicking a g1 cell flips its state (0 ↔ 1). Neighbors remain unchanged.

---

### **Glyph g2**
- **Rule**: Clicking a g2 cell **toggles** the clicked cell **and** the neighbor to the **right** if it exists.  
- **Evidence**:  
  - **Step 1**: Clicking **E** (g2) toggles **E** (1 → 0) and **F** (0 → 1).  
  - **Step 4**: Clicking **F** (g2) toggles **F** (1 → 0) only (no right neighbor).  
- **Application**:  
  - If the clicked g2 cell has a right neighbor, both are toggled.  
  - If no right neighbor exists (e.g., **F**), only the clicked cell is toggled.  

---

### **Glyph g3**
- **Rule**: Clicking a g3 cell **toggles** the clicked cell **and** the neighbor to the **left** if it exists.  
- **Evidence**:  
  - **Step 3**: Clicking **C** (g3) toggles **C** (0 → 1) and **B** (0 → 1).  
- **Application**:  
  - If the clicked g3 cell has a left neighbor, both are toggled.  
  - If no left neighbor exists (e.g., **A**), only the clicked cell is toggled.  

---

### **Unresolved Cases**
- **Boundary Conditions**: The rules assume clipping at board edges. For example, clicking a corner cell (e.g., **A**, **C**, **G**, **I**) will not affect non-existent neighbors.  
- **Compound Stencils**: The trajectory does not include clicks on g2 or g3 cells with multiple neighbors (e.g., **E** or **G**), so rules for diagonal or compound neighbor interactions remain untested.  

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check for neighbors** (left/right) based on the cell's position:  
   - **g1**: Toggle the clicked cell.  
   - **g2**: Toggle the clicked cell and its right neighbor (if exists).  
   - **g3**: Toggle the clicked cell and its left neighbor (if exists).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries**; ignore non-existent neighbors.  

This skill is validated by the trajectory H18 and applies to any board configuration.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill: Cell Toggling by Glyph

## Glyph Rules

### g1
- **Rule**: Clicking toggles the clicked cell itself.
- **Evidence**: 
  - Clicking B (g1, 0) → B toggles to 1 (step 1).
  - Clicking D (g1, 1) → D toggles to 0 (step 4).
  - Clicking B (g1, 1) → B toggles to 0 (step 5).
- **Application**: Toggle the clicked cell regardless of its state.

### g2
- **Rule**: Clicking toggles the clicked cell itself.
- **Evidence**: 
  - Clicking G (g2, 0) → G toggles to 1 (step 3).
- **Application**: Toggle the clicked cell regardless of its state.

### g3
- **Rule**: Clicking toggles the clicked cell itself.
- **Evidence**: 
  - Clicking A (g3, 0) → A toggles to 1 (step 2).
  - Clicking C (g3, 1) → C toggles to 0 (step 6).
- **Application**: Toggle the clicked cell regardless of its state.

## Unresolved Cases
- **Neighbor Effects**: The rules do not account for neighbor interactions, as no changes to adjacent cells were observed in the trajectory. This could imply either no neighbor effects or undetected changes due to the board's initial state. Further experiments with different board configurations are needed to confirm.

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.
2. **Toggle Cell**: Flip the clicked cell's state (0 → 1 or 1 → 0).
3. **Boundary Handling**: No boundary-specific rules were observed; assume cells on edges behave identically to internal cells.

This skill applies to all boards with the same glyph rules, assuming no neighbor interactions.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for P10: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1 (Buttons: B, D, H)**
- **Rule**: Clicking a g1 button toggles its value (0 ↔ 1). Neighbors are unaffected.
- **Evidence**: 
  - **Step 1**: Clicking D (g1, value 1) → D toggles to 0 (no neighbor changes).
  - **Step 2**: Clicking H (g1, value 0) → H toggles to 1 (no neighbor changes).
  - **Step 7**: Clicking B (g1, value 1) → B toggles to 0 (no neighbor changes).
- **Unresolved**: The problem states that same glyphs may affect neighbors differently based on 0/1, but no neighbor changes are observed in this trajectory. This could be due to boundary conditions or other untested scenarios.

#### **Glyph g2 (Buttons: E, F, G)**
- **Rule**: Clicking a g2 button toggles its value (0 ↔ 1). Neighbors are unaffected.
- **Evidence**: 
  - **Step 4**: Clicking G (g2, value 0) → G toggles to 1 (no neighbor changes).
  - **Step 3**: Clicking D (g1) does not involve g2, but other g2 steps (e.g., E/F) are not explicitly shown. However, the absence of neighbor changes in observed steps supports this rule.
- **Unresolved**: Similar to g1, neighbor interactions may vary in other contexts, but this trajectory does not provide evidence.

#### **Glyph g3 (Buttons: A, C, I)**
- **Rule**: Clicking a g3 button toggles its value (0 ↔ 1). Neighbors are unaffected.
- **Evidence**: 
  - **Step 5**: Clicking A (g3, value 1) → A toggles to 0 (no neighbor changes).
  - **Step 6**: Clicking I (g3, value 1) → I toggles to 0 (no neighbor changes).
  - **Step 8**: Clicking I (g3, value 0) → I toggles to 1 (no neighbor changes).
- **Unresolved**: No neighbor changes are observed, but the rule could involve neighbor interactions in other scenarios.

---

### **Application Procedure**
1. **Click a button**: Toggle its value (0 ↔ 1).
2. **Ignore neighbors**: No changes to adjacent cells are applied.
3. **Boundary conditions**: Cells on edges (e.g., A, D, G, I) have fewer neighbors, but the rule remains consistent.

### **Unresolved Cases**
- **Neighbor interactions**: The problem mentions that same glyphs may affect neighbors differently based on 0/1, but this trajectory does not show such behavior. Further experiments are needed to confirm if neighbor rules apply in other contexts.
</trajectory_skill>