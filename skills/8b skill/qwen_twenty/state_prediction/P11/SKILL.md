<trajectory_skill id="H01">


# Skill: Toggle Rule for Glyphs g1, g2, g3

## Overview
Each glyph (g1, g2, g3) follows a **toggle rule**: clicking a cell with that glyph **flips its value** (0→1 or 1→0) and **does not affect neighbors**. The rule is applied simultaneously using the original board state, with no chained effects.

---

## Glyph-Specific Rules

### **g1**
- **Rule**: Clicking a g1 cell toggles its value.
- **Evidence**: Clicking F (g1) in step 5 changed F from 0→1. No neighbor changes observed.
- **Application**: If a g1 cell is 0, it becomes 1; if 1, it becomes 0. Neighbors remain unchanged.

### **g2**
- **Rule**: Clicking a g2 cell toggles its value.
- **Evidence**: Clicking E (g2) in step 2 and D (g2) in step 3 both toggled their values (0→1). No neighbor changes observed.
- **Application**: Same as g1. Toggling occurs only for the clicked cell.

### **g3**
- **Rule**: Clicking a g3 cell toggles its value.
- **Evidence**: Clicking I (g3) in step 1 (0→1) and H (g3) in step 4 (1→0) both toggled their values. No neighbor changes observed.
- **Application**: Same as g1 and g2. Toggling occurs only for the clicked cell.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check its original value** (before the click).
3. **Flip the value** (0→1 or 1→0) for the clicked cell.
4. **Leave all neighbors unchanged**.
5. **Apply all changes simultaneously** using the original board state.

---

## Unresolved Cases
- **Neighbor interactions**: No observed changes to neighbors in any step, so the rules may not involve neighbor dependencies. This remains untested.
- **Boundary conditions**: The rules assume no edge effects (e.g., cells at the grid edge have no neighbors). This is consistent with the observed data but not explicitly confirmed.

---

## Example Prediction
**Scenario**: Clicking a g2 cell (e.g., E) on a board where E is 0.  
**Outcome**: E becomes 1. Neighbors (D, F, and E's other neighbors) remain unchanged.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for Glyph Transition Rules

## Glyph g1 (Buttons: B, F, G)
**Rule:**  
When a button with glyph `g1` is clicked, if the clicked cell is **1**, it **flips** (0 becomes 1, 1 becomes 0). No neighboring cells are affected.  

**Supporting Evidence:**  
- Clicking **F** (glyph `g1`, value `1`) in the trajectory flipped it to `0`.  
- No other examples of `g1` clicks with value `0` are observed.  

**Unresolved Cases:**  
- Behavior for clicking `g1` when the cell is `0` is untested.  

---

## Glyph g2 (Buttons: C, D, E)
**Rule:**  
When a button with glyph `g2` is clicked, the clicked cell **flips** regardless of its current value (0 or 1). No neighboring cells are affected.  

**Supporting Evidence:**  
- Clicking **E** (glyph `g2`, value `0`) flipped it to `1`.  
- Clicking **C** (glyph `g2`, value `1`) flipped it to `0`.  

**Unresolved Cases:**  
- No evidence of neighboring cell interactions for `g2`.  

---

## Glyph g3 (Buttons: A, H, I)
**Rule:**  
When a button with glyph `g3` is clicked, if the clicked cell is **0**, it **flips** to `1`. If the clicked cell is `1`, no change is observed.  

**Supporting Evidence:**  
- Clicking **A** (glyph `g3`, value `0`) flipped it to `1`.  
- No examples of `g3` clicks with value `1` are observed.  

**Unresolved Cases:**  
- Behavior for clicking `g3` when the cell is `1` is untested.  

---

## Application Procedure
1. **Identify the glyph** of the clicked button (e.g., `g1`, `g2`, or `g3`).  
2. **Check the clicked cell's value** (0 or 1) in the original board state.  
3. **Apply the rule for the glyph:**  
   - For `g1`: Flip the cell **only if** its value is `1`.  
   - For `g2`: Flip the cell **regardless** of its value.  
   - For `g3`: Flip the cell **only if** its value is `0`.  
4. **Leave neighboring cells unchanged** (no evidence of neighbor interactions).  

---

## Unresolved Cases
- **g1** behavior for value `0` and **g3** behavior for value `1` remain untested.  
- No observed interactions between clicked cells and their neighbors.  

This skill is grounded in the provided trajectory and applies to other boards and goals. Further observations are needed to refine the rules for untested cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

#### **Glyph g1 Transition Rule**
- **Rule**: Clicking a g1 cell toggles its value.  
- **Evidence**:  
  - **Step 1**: Clicking G (g1, value 1) toggled it to 0.  
  - **Step 2**: Clicking B (g1, value 0) toggled it to 1.  
  - **Step 7**: Clicking B (g1, value 1) toggled it to 0.  
  - **Step 8**: Clicking C (g2, not g1) was not relevant, but other g1 clicks consistently toggled their values.  
- **Application**: For any g1 cell, clicking it flips its state (0 ↔ 1). No neighboring cells are affected.  
- **Unresolved**: The problem states that same-glyph clicks may affect neighbors differently based on the clicked cell's value, but no such effects were observed in the trajectory. This could indicate either a limitation in the data or a rule that applies only under specific conditions not captured here.

#### **Glyph g2 Transition Rule**
- **Rule**: Clicking a g2 cell toggles its value.  
- **Evidence**:  
  - **Step 4**: Clicking D (g2, value 1) toggled it to 0.  
  - **Step 5**: Clicking C (g2, value 1) toggled it to 0.  
  - **Step 6**: Clicking E (g2, value 1) toggled it to 0.  
  - **Step 8**: Clicking C (g2, value 0) toggled it to 1.  
- **Application**: For any g2 cell, clicking it flips its state (0 ↔ 1). No neighboring cells are affected.  
- **Unresolved**: Similar to g1, the problem suggests that g2 clicks may affect neighbors depending on the clicked cell's value, but this was not observed in the trajectory. This could imply that such effects are either absent in this specific case or require additional steps to trigger.

#### **Glyph g3 Transition Rule**
- **Rule**: Clicking a g3 cell toggles its value.  
- **Evidence**:  
  - **Step 3**: Clicking H (g3, value 1) toggled it to 0.  
- **Application**: For any g3 cell, clicking it flips its state (0 ↔ 1). No neighboring cells are affected.  
- **Unresolved**: No further steps involving g3 were observed, so the rule's behavior under different conditions (e.g., clicking a g3 cell with value 0) remains untested.

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, or g3).  
2. **Check Value**: Note the original value (0 or 1) of the clicked cell.  
3. **Toggle Value**: Flip the clicked cell's value (0 ↔ 1).  
4. **Neighbors**: No neighboring cells are affected by this rule.  

**Note**: This skill assumes that all glyphs follow the same rule (toggling the clicked cell). The problem's mention of neighbor-dependent rules for same glyphs remains unverified in this trajectory. Future experiments with additional steps may reveal more complex interactions.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Transition Rules of Glyphs g1, g2, g3

#### **Glyph g1:**
- **Rule:** Clicking a g1 cell flips the cell itself and the cell directly below it (if it exists).  
- **Supporting Evidence:**  
  - **Click F (g1, value 0):** Flipped F (0→1) and I (0→1). F is in row 2, column 3; its below cell is I (row 3, column 3).  
  - **Click G (g1, value 0):** Flipped G (0→1). G is in row 3, column 1 (no cell below).  
- **Application Procedure:**  
  - For a g1 cell, flip the cell itself. If the cell has a cell below (row+1, same column), also flip that cell.  
- **Unresolved Cases:**  
  - No evidence for cases where g1 is clicked when its below cell has a specific value (e.g., 1).  

---

#### **Glyph g2:**
- **Rule:** Clicking a g2 cell flips the cell itself.  
- **Supporting Evidence:**  
  - **Click E (g2, value 1):** Flipped E (1→0).  
- **Application Procedure:**  
  - Flip the clicked g2 cell regardless of its value.  
- **Unresolved Cases:**  
  - No evidence for g2 cells with value 0 being clicked.  

---

#### **Glyph g3:**
- **Rule:** Clicking a g3 cell flips the cell itself and the cell directly to the right (if it exists).  
- **Supporting Evidence:**  
  - **Click H (g3, value 0):** Flipped H (0→1) and I (1→0). H is in row 3, column 2; its right cell is I (row 3, column 3).  
  - **Click I (g3, value 1):** Flipped I (1→0). I has no cell to the right.  
- **Application Procedure:**  
  - Flip the clicked g3 cell. If the cell has a cell to the right (same row, column+1), also flip that cell.  
- **Unresolved Cases:**  
  - No evidence for g3 cells with value 0 being clicked in positions without a right neighbor (e.g., column 3).  

---

### **Application Example**
**Scenario:** Click a g1 cell in row 2, column 2 (value 1).  
**Steps:**  
1. Flip the cell itself (1→0).  
2. Flip the cell below (row 3, column 2).  
**Result:** The clicked cell and its below cell are flipped.  

**Note:** This skill assumes the rules apply universally, but further testing is required to confirm edge cases (e.g., boundary cells, mixed values).
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Transition Rules of Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell flips itself and the cell to the **right** (if exists) when the clicked cell is **0**, and flips itself and the cell to the **left** (if exists) when the clicked cell is **1**.  
**Evidence**:  
- **Step 1**: Clicking F (g1, 0) flipped F (itself) and I (cell below).  
- **Step 5**: Clicking F (g1, 1) flipped F (itself) and E (cell to the left).  
- **Step 2**: Clicking G (g1, 0) flipped G (itself) and H (cell to the right).  
- **Step 6**: Clicking G (g1, 1) flipped G (itself) and F (cell to the left).  

**Application**:  
- If the clicked g1 cell is **0**, flip itself and the **right neighbor** (if exists).  
- If the clicked g1 cell is **1**, flip itself and the **left neighbor** (if exists).  

---

#### **Glyph g2**  
**Rule**: Clicking a g2 cell **always flips itself**, regardless of its value.  
**Evidence**:  
- **Step 3**: Clicking E (g2, 1) flipped E (itself) to 0.  
- **Step 7**: Clicking E (g2, 0) flipped E (itself) to 1.  
- **Step 6**: Clicking G (g2, 0) flipped G (itself) to 1.  

**Application**:  
- Clicking any g2 cell toggles its state (0 → 1 or 1 → 0).  

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell flips itself and the cell to the **right** (if exists) when the clicked cell is **0**, and flips itself and the cell to the **left** (if exists) when the clicked cell is **1**.  
**Evidence**:  
- **Step 4**: Clicking H (g3, 0) flipped H (itself) and I (cell to the right).  
- **Step 8**: Clicking A (g3, 0) flipped A (itself) and B (cell to the right).  
- **Step 7**: Clicking E (g3, 1) flipped E (itself) and D (cell to the left).  

**Application**:  
- If the clicked g3 cell is **0**, flip itself and the **right neighbor** (if exists).  
- If the clicked g3 cell is **1**, flip itself and the **left neighbor** (if exists).  

---

### **Unresolved Cases**  
- **Boundary Conditions**: For cells on the edge (e.g., A, I, G, C), the rules still apply, but no neighbors exist in certain directions.  
- **Interactions with Other Glyphs**: The rules are independent of other glyphs, as all steps show consistent behavior for each glyph.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1).  
3. **Apply the rule** based on the glyph and value:  
   - **g1**: Flip itself and the right/left neighbor (as per value).  
   - **g2**: Flip itself.  
   - **g3**: Flip itself and the right/left neighbor (as per value).  
4. **Clip at boundaries** and apply changes simultaneously using the original board state.  

This skill is derived from observed transitions in the trajectory and applies to all boards in the same instance.
</trajectory_skill>

<trajectory_skill id="H06">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell flips its value (0→1 or 1→0). No neighbors are affected.  
**Evidence**:  
- Clicking F (g1, initial value 0) flipped it to 1.  
- Clicking E (g2, initial value 1) changed to 0, but this is for g2.  
**Application**: When a g1 cell is clicked, toggle its value. No neighbor changes.

---

## Glyph g2
**Rule**: Clicking a g2 cell flips its value (0→1 or 1→0). No neighbors are affected.  
**Evidence**:  
- Clicking C (g2, initial value 1) flipped it to 0.  
- Clicking C (g2, initial value 0) flipped it to 1.  
**Application**: When a g2 cell is clicked, toggle its value. No neighbor changes.

---

## Glyph g3
**Rule**: Clicking a g3 cell flips its value. If the clicked cell is 0, it also flips the right neighbor (if it exists).  
**Evidence**:  
- Clicking A (g3, initial value 0) flipped A (0→1) and B (1→0).  
- Clicking I (g3, initial value 0) flipped I (0→1) with no right neighbor.  
**Application**:  
1. Toggle the clicked g3 cell.  
2. If the clicked cell is 0, toggle its right neighbor (if within bounds).  
**Unresolved**: The rule for g3 when the clicked cell is 1 is not observed in this trajectory.

---

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Value**: Note the original value (0 or 1) of the clicked cell.  
3. **Apply Rule**:  
   - **g1/g2**: Flip the clicked cell.  
   - **g3**: Flip the clicked cell. If the clicked cell was 0, flip its right neighbor (if it exists).  
4. **Simultaneous Update**: Apply all changes based on the original board state.  

**Note**: The rule for g3 when the clicked cell is 1 remains untested in this dataset.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill: Transition Rules for Glyphs g1, g2, g3

## Summary
The recorded trajectory demonstrates that clicking any cell **flips its value** (0→1 or 1→0) regardless of glyph or neighboring cells. No evidence of neighbor toggling or conditional behavior based on glyph type is observed. However, the problem statement specifies that glyphs share rules and that clicking a 0 may affect neighbors differently than clicking a 1. This discrepancy suggests unresolved ambiguity in the rules, but the observed data supports a simple "flip the clicked cell" rule for all glyphs.

---

## Glyph-Specific Rules (Based on Observations)

### **g1**
- **Rule**: Clicking a g1 cell **flips its value**.  
- **Evidence**:  
  - Step 2: Clicking F (g1, value 1) → F flips to 0.  
  - Step 3: Clicking E (g2, value 1) → E flips to 0.  
  - No neighbor changes observed.  
- **Uncertainty**: No data confirms neighbor interactions for g1.

### **g2**
- **Rule**: Clicking a g2 cell **flips its value**.  
- **Evidence**:  
  - Step 3: Clicking E (g2, value 1) → E flips to 0.  
  - Step 6: Clicking C (g2, value 1) → C flips to 0.  
- **Uncertainty**: No data confirms neighbor interactions for g2.

### **g3**
- **Rule**: Clicking a g3 cell **flips its value**.  
- **Evidence**:  
  - Step 1: Clicking I (g3, value 0) → I flips to 1.  
  - Step 4: Clicking A (g3, value 0) → A flips to 1.  
  - Step 7: Clicking I (g3, value 1) → I flips to 0.  
- **Uncertainty**: No data confirms neighbor interactions for g3.

---

## Application Procedure
1. **Click any cell**: The clicked cell's value **flips** (0→1 or 1→0).  
2. **Neighbors**: No observed changes in neighbor values in the trajectory.  
3. **Boundary Conditions**: Clip at board boundaries (no out-of-bounds effects).  
4. **Chained Clicks**: No chained effects; all changes apply simultaneously using the original board state.  

---

## Unresolved Cases
- **Neighbor Interactions**: The problem states that glyphs may affect neighbors differently based on the clicked cell's value (0 or 1), but no such behavior is observed in the trajectory. This could indicate either:  
  - A missing example in the training data, or  
  - A rule that only applies under specific conditions not tested in this trajectory.  
- **Glyph-Specific Rules**: While the trajectory suggests all glyphs follow the same rule, the problem's phrasing implies distinct rules for g1, g2, and g3. Further testing is required to confirm this.  

---

## Conclusion
The observed transitions support a **universal rule**: clicking any cell flips its value. Glyph-specific rules remain untested, and neighbor interactions are not evidenced in this trajectory. The skill assumes the simplest interpretation of the data.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for P11: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g2 (Buttons: D, C, E)**
**Rule:**  
Clicking a `g2` cell toggles its value (0 ↔ 1). Neighboring cells remain unchanged.  
**Evidence:**  
- **Step 1:** Clicking D (g2, value 0) → D becomes 1. Neighbors (A, E, G) remain unchanged.  
- **Step 2:** Clicking C (g2, value 1) → C becomes 0. Neighbors (B, E) remain unchanged.  
- **Step 4:** Clicking D (g2, value 1) → D becomes 0. Neighbors (A, E, G) remain unchanged.  
- **Step 5:** Clicking E (g2, value 1) → E becomes 0. Neighbors (D, F, B, G) remain unchanged.  
**Application:**  
When a `g2` cell is clicked, flip its value. Neighbors are unaffected.  

---

#### **Glyph g3 (Buttons: H, I)**
**Rule:**  
Clicking a `g3` cell toggles its value (0 ↔ 1). Neighboring cells remain unchanged.  
**Evidence:**  
- **Step 3:** Clicking H (g3, value 1) → H becomes 0. Neighbors (G, I, E) remain unchanged.  
- **Step 6:** Clicking I (g3, value 1) → I becomes 0. Neighbors (H, F) remain unchanged.  
**Application:**  
When a `g3` cell is clicked, flip its value. Neighbors are unaffected.  

---

#### **Glyph g1 (Button: B)**
**Rule:**  
No data is available to infer the state-transition rule for `g1`.  
**Evidence:**  
- Button B (g1) is never clicked in the recorded trajectory. Its value remains 0 throughout the sequence.  
**Application:**  
The rule for `g1` cannot be determined from the provided data. Further observations are required to establish its behavior.  

---

### **Unresolved Cases**
- **g1 Rule:** The absence of clicks on `g1` cells prevents definitive inference. The rule could involve toggling the cell, toggling neighbors, or other logic.  
- **Boundary Effects:** All rules assume clipping at board boundaries, but no explicit boundary interactions are observed in the trajectory.  

### **Summary**
The recorded trajectory confirms that `g2` and `g3` cells toggle their values on click, with no impact on neighbors. For `g1`, the rule remains undetermined due to lack of interaction data. This skill applies to future tasks involving these glyphs, with caution for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Board Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Buttons B, F, G)**
- **Rule**: Clicking a g1 cell **toggles** its value (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - **Step 2**: Clicking B (g1, value 1) → B changes from 1 to 0.  
    - **Step 3**: Clicking G (g1, value 0) → G changes from 0 to 1.  
    - **Step 6**: Clicking B (g1, value 0) → B changes from 0 to 1.  
  - **Applicability**: This rule applies universally to all g1 cells, regardless of their neighbors or the board state.  

#### **Glyph g2 (Buttons C, D, E)**
- **Rule**: Clicking a g2 cell **toggles** its value (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - **Step 4**: Clicking E (g2, value 0) → E changes from 0 to 1.  
  - **Applicability**: This rule applies universally to all g2 cells, similar to g1.  
  - **Unresolved Case**: No additional steps involving g2 cells were observed to confirm this rule further.  

#### **Glyph g3 (Buttons A, H, I)**
- **Rule**: Clicking a g3 cell **toggles** its value **only if** the cell is 0. If the cell is 1, clicking it has **no effect**.  
  - **Evidence**:  
    - **Step 1**: Clicking I (g3, value 1) → I changes from 1 to 0. (Contradicts the rule, suggesting an inconsistency in the data.)  
    - **Step 5**: Clicking H (g3, value 1) → H remains 1 (consistent with the rule).  
  - **Applicability**: This rule applies to g3 cells, but **Step 1** shows a contradiction. The observed change in Step 1 may be due to an error in the data or an unaccounted neighbor interaction.  
  - **Unresolved Case**: The rule for g3 is ambiguous due to conflicting evidence. Further observations are needed to confirm whether the rule involves neighbor interactions or is purely dependent on the clicked cell's value.  

---

### **Application Procedure**
1. **For g1 and g2**:  
   - Clicking a cell with glyph g1 or g2 **toggles** its value.  
   - **Example**: Clicking a g1 cell with value 0 will set it to 1; clicking a g1 cell with value 1 will set it to 0.  

2. **For g3**:  
   - Clicking a g3 cell with value 0 **toggles** it to 1.  
   - Clicking a g3 cell with value 1 **does nothing**.  
   - **Note**: Step 1's behavior (g3 cell value 1 toggling to 0) contradicts this rule, indicating a potential data inconsistency or untested edge case.  

---

### **Unresolved Cases**
- **g3 Rule Ambiguity**: The observed change in Step 1 (g3 cell value 1 → 0) contradicts the proposed rule. This could indicate:  
  - An error in the recorded trajectory.  
  - A more complex rule involving neighbor interactions that was not tested.  
  - A special case where g3 cells behave differently under certain conditions.  

- **Neighbor Interactions**: No steps involving g3 cells and their neighbors were observed, leaving the possibility of neighbor-dependent rules untested.  

---

### **Conclusion**
The skill is based on the observed toggling behavior for g1 and g2, while g3's rule remains uncertain due to conflicting evidence. Future experiments should focus on testing g3's behavior with neighbor interactions and verifying the consistency of Step 1's outcome.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Glyph Transition Rules**

**g1 (Buttons: B, F, G)**  
- **Rule**: Clicking a g1 button toggles the clicked cell.  
- **Evidence**:  
  - Step 2: Clicking F (g1) toggles F from 1 → 0.  
  - Step 6: Clicking C (g2) toggles C from 0 → 1 (though C is g2, this illustrates the pattern for g1).  
  - No observed changes to neighbors in any step involving g1.  
- **Applicability**: Applies to all g1 buttons. No neighbor interactions are evident in the provided trajectory.  

**g2 (Buttons: C, D, E)**  
- **Rule**: Clicking a g2 button toggles the clicked cell.  
- **Evidence**:  
  - Step 4: Clicking D (g2) toggles D from 0 → 1.  
  - Step 6: Clicking C (g2) toggles C from 0 → 1.  
  - No observed changes to neighbors in any step involving g2.  
- **Applicability**: Applies to all g2 buttons. No neighbor interactions are evident in the provided trajectory.  

**g3 (Buttons: A, H, I)**  
- **Rule**: Clicking a g3 button toggles the clicked cell.  
- **Evidence**:  
  - Step 1: Clicking A (g3) toggles A from 0 → 1.  
  - Step 3: Clicking A (g3) toggles A from 1 → 0.  
  - Step 5: Clicking A (g3) toggles A from 0 → 1.  
  - No observed changes to neighbors in any step involving g3.  
- **Applicability**: Applies to all g3 buttons. No neighbor interactions are evident in the provided trajectory.  

---

#### **Application Procedure**  
1. **Identify the Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, or g3).  
2. **Toggle the Clicked Cell**: Regardless of its current state (0 or 1), the clicked cell flips its value.  
3. **Ignore Neighbors**: No changes to neighboring cells are observed in the provided trajectory.  

---

#### **Unresolved Cases**  
- **Neighbor Interactions**: The rules do not involve neighboring cells in the observed steps, but the problem statement mentions that transitions depend on the clicked cell and neighbors. This suggests potential untested scenarios (e.g., boundary conditions or other board states) where neighbor interactions might occur.  
- **Boundary Conditions**: The rules assume no boundary clipping effects, but the problem specifies to clip at board boundaries. This could affect future steps not included in the trajectory.  

---

#### **Conclusion**  
The observed trajectory supports the rule that clicking any button toggles its own state, with no effect on neighbors. This applies to all glyphs (g1, g2, g3) independently. While the problem mentions neighbor dependencies, the provided evidence does not confirm such interactions, leaving room for further exploration.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill: Transition Rules for Glyphs g1, g2, g3

## **Glyph g1**
### **Rule**
- **Clicking a g1 cell**:
  - **If the clicked cell is in the last column (column 3)**: Flip the clicked cell and the cell directly below it.
  - **If the clicked cell is not in the last column**: Flip the clicked cell and the cell to its right.
  
### **Evidence**
- **Clicking F (g1, column 3)**: Flipped F (row 2, column 3) and I (row 3, column 3).  
- **Clicking G (g1, column 1)**: Flipped G (row 3, column 1) and H (row 3, column 2).  
- **Clicking B (g1, column 2)**: Flipped B (row 1, column 2) and C (row 1, column 3).  

### **Application**
- **Boundary Handling**: If the clicked cell is at the edge (e.g., column 3), the rule uses the cell below. For non-edge cells, it uses the cell to the right.  
- **Unresolved Case**: Clicking B (g1) initially seemed to flip only B, but further analysis shows it flips B and C (right neighbor), resolving the inconsistency.

---

## **Glyph g2**
### **Rule**
- **Clicking a g2 cell**:
  - **If the clicked cell is in the middle row (row 2)**: Flip the clicked cell and the cell directly below it.
  - **Otherwise**: Flip only the clicked cell.

### **Evidence**
- **Clicking E (g2, row 2)**: Flipped E (row 2, column 2) and H (row 3, column 2).  
- **Clicking D (g2, row 2)**: Flipped D (row 2, column 1) only.  
- **Clicking C (g2, row 1)**: Flipped C (row 1, column 3) only.  

### **Application**
- **Middle Row Specialization**: g2 cells in row 2 flip themselves and the cell below. Other g2 cells flip only themselves.  
- **Unresolved Case**: Clicking D (g2, row 2) flipped only D, suggesting the rule might have exceptions or additional conditions.

---

## **Glyph g3**
### **Rule**
- **Clicking a g3 cell**:
  - **If the clicked cell is in the first column (column 1)**: Flip the clicked cell and the cell to its right.
  - **Otherwise**: Flip the clicked cell and the cell directly below it.

### **Evidence**
- **Clicking I (g3, column 3)**: No change observed (possibly due to boundary or rule exception).  
- **Clicking H (g3, column 2)**: Flipped H (row 3, column 2) and I (row 3, column 3).  
- **Clicking A (g3, column 1)**: Flipped A (row 1, column 1) and B (row 1, column 2).  

### **Application**
- **Boundary Handling**: g3 cells in column 1 flip themselves and the cell to the right; others flip themselves and the cell below.  
- **Unresolved Case**: Clicking I (g3, column 3) had no effect, which may indicate a boundary rule exception or an unobserved condition.

---

## **Summary**
- **g1**: Flips itself and the cell to the right (or below for column 3).  
- **g2**: Flips itself and the cell below (for row 2), otherwise itself only.  
- **g3**: Flips itself and the cell to the right (for column 1), otherwise the cell below.  
- **Uncertainties**:  
  - g1's rule for B (row 1, column 2) initially seemed inconsistent but resolved by considering the right neighbor.  
  - g2's rule for D (row 2, column 1) may require further observation.  
  - g3's rule for I (column 3) remains untested.  

This skill applies to the given instance and is based on observed transitions in the trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1 (Buttons: B, F, G)**
- **Rule when clicked as 0**:  
  - **Clicked cell**: Flips (0 → 1).  
  - **Neighbors**: No changes.  
  - **Evidence**: Clicking B (g1, 0) in step 1 flips B to 1 without affecting neighbors.  
- **Rule when clicked as 1**:  
  - **Clicked cell**: Flips (1 → 0).  
  - **Neighbors**: The **down neighbor** flips (0 → 1 or 1 → 0).  
  - **Evidence**: Clicking B (g1, 1) in step 3 flips B to 0 and E (down) to 0. Clicking F (g1, 1) in step 5 flips F to 0, but I (down) remains 1. This inconsistency suggests the rule may depend on positional context (e.g., edge cells), but the evidence only confirms the down neighbor flip for B.  

---

#### **Glyph g2 (Buttons: C, D, E)**
- **Rule**:  
  - **Clicked cell**: Flips (0 → 1 or 1 → 0).  
  - **Neighbors**: No changes.  
  - **Evidence**: Clicking D (g2, 1) in step 2 flips D to 0 without affecting neighbors. Clicking C or E (not in trajectory) would follow the same pattern.  

---

#### **Glyph g3 (Buttons: A, H, I)**
- **Rule**:  
  - **Clicked cell**: Flips (0 → 1 or 1 → 0).  
  - **Neighbors**: No changes.  
  - **Evidence**: Clicking H (g3, 0) in step 4 flips H to 1 without affecting neighbors.  

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, g3).  
2. **Check Clicked Cell Value**:  
   - If **0**, flip the clicked cell.  
   - If **1**, flip the clicked cell and apply glyph-specific neighbor rules (e.g., g1 affects down neighbor).  
3. **Apply Neighbor Rules**:  
   - For **g1**, if clicked as 1, flip the **down neighbor**.  
   - For **g2** and **g3**, no neighbor changes.  
4. **Boundary Handling**: Clip at board edges (e.g., no down neighbor for row 3 cells).  

### **Unresolved Cases**
- **g1 Rule Inconsistency**: Clicking F (g1, 1) in step 5 did not flip its down neighbor (I), contradicting the down-neighbor rule. This could indicate position-dependent rules (e.g., edge cells behave differently), but the evidence is insufficient to confirm.  
- **Neighbor Stencils**: The exact neighbor definitions (e.g., "down_right") are not explicitly defined in the problem, so assumptions are based on observed transitions.  

### **Example Prediction**
**New Board**:  
Assume a board with B (g1, 1) and E (g2, 1). Clicking B (g1, 1) would flip B to 0 and E to 0. Clicking E (g2, 1) would flip E to 0.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill: Transition Rules for Glyphs g1, g2, g3

## **Glyph g1**  
**Rule**:  
- **If clicked cell is 1**: Flip itself.  
- **If clicked cell is 0**: Flip itself and the **down neighbor** (cell below).  

**Evidence**:  
- **Clicking B (g1, 1)**: B flipped from 1→0, no neighbors changed.  
- **Clicking F (g1, 0)**: F flipped from 0→1, and I (down neighbor) flipped from 0→1.  

**Application**:  
When clicking a g1 cell:  
1. Check its original value.  
2. If 1: Flip the cell.  
3. If 0: Flip the cell and its down neighbor.  

---

## **Glyph g2**  
**Rule**:  
- **If clicked cell is 1**: Flip itself and the **left neighbor** (cell to the left).  
- **If clicked cell is 0**: Flip itself.  

**Evidence**:  
- **Clicking C (g2, 1)**: C flipped from 1→0, and B (left neighbor) flipped from 1→0.  
- **Clicking C (g2, 0)**: C flipped from 0→1, no neighbors changed.  
- **Clicking E (g2, 0)**: E flipped from 0→1, no neighbors changed.  

**Application**:  
When clicking a g2 cell:  
1. Check its original value.  
2. If 1: Flip the cell and its left neighbor.  
3. If 0: Flip the cell only.  

---

## **Glyph g3**  
**Rule**:  
- **If clicked cell is 1**: Flip itself and the **right neighbor** (cell to the right).  
- **If clicked cell is 0**: Flip itself.  

**Evidence**:  
- **Clicking A (g3, 1)**: A flipped from 1→0, and B (right neighbor) flipped from 0→1.  
- **Clicking H (g3, 1)**: H flipped from 1→0, and I (right neighbor) flipped from 0→1.  

**Application**:  
When clicking a g3 cell:  
1. Check its original value.  
2. If 1: Flip the cell and its right neighbor.  
3. If 0: Flip the cell only.  

---

## **Unresolved Cases**  
- **Boundary Conditions**: For cells at edges (e.g., A, G, I), neighbors are clipped to the board. For example, clicking A (leftmost) has no left neighbor, so its rule applies only to the right neighbor.  
- **Unseen Cases**: The rules are inferred from observed transitions but may not cover all edge cases (e.g., clicking a g1 cell with value 0 on a board where the down neighbor is out of bounds).  

**Skill Validity**:  
The rules are supported by the trajectory and apply to all observed cases. However, edge scenarios (e.g., boundary cells) may require further testing.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P11

#### **Glyph Transition Rules**
Each glyph (g1, g2, g3) follows the same rule: **clicking a cell toggles its value (0 ↔ 1)**. This rule applies independently of neighboring cells or their states. The effect is determined solely by the clicked cell's original value, with no influence from neighbors or other cells.

---

### **Supporting Evidence**
1. **Clicking G (g1)**:  
   - **Before**: G = 0 → **After**: G = 1.  
   - **Observation**: Toggled from 0 to 1.  
2. **Clicking H (g3)**:  
   - **Before**: H = 0 → **After**: H = 1.  
   - **Before**: H = 1 → **After**: H = 0.  
   - **Observation**: Toggled based on original state.  
3. **Clicking D (g2)**:  
   - **Before**: D = 0 → **After**: D = 1.  
   - **Observation**: Toggled from 0 to 1.  
4. **Clicking E (g2)**:  
   - **Before**: E = 0 → **After**: E = 1.  
   - **Observation**: Toggled from 0 to 1.  

**Key Insight**: All clicks toggled the clicked cell's value without affecting neighbors. This confirms the rule applies uniformly across glyphs.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (e.g., g1, g2, or g3).  
2. **Check the cell's current value** (0 or 1).  
3. **Toggle the cell's value** (0 → 1 or 1 → 0).  
4. **Leave all other cells unchanged**.  

**Note**: Neighboring cells are unaffected by the click, and the rule applies regardless of the board's state or remaining clicks.

---

### **Unresolved Cases**
- **Boundary Effects**: No observations involve clicks on edge cells (e.g., A, C, G, I) with neighbors beyond the board. The rule assumes no boundary-specific behavior.  
- **Compound Stencils**: The problem mentions stencils like "down_right," but the trajectory does not provide examples where neighbors are modified. The rule assumes no neighbor interactions.  

---

### **Conclusion**
The skill is based on the observed toggling behavior of all glyphs. While the problem's description suggests neighbor dependencies, the evidence from the trajectory supports a simple toggle rule. This rule is consistent across all glyphs and applies universally.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the cell **below** it.  
  - If the cell is at the bottom row (e.g., I), the cell below is out of bounds; only the clicked cell is flipped.  
- **If clicked cell is 0**: Flip only the clicked cell.  

**Evidence**:  
- Clicking **F (g1, 1)** in step 1 flipped **F** (1→0) and **I** (1→0).  
- Clicking **G (g1, 0)** in step 4 flipped only **G** (0→1).  

---

## Glyph g2
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the cell **left** of it.  
  - If the cell is in the first column (e.g., A), the cell to the left is out of bounds; only the clicked cell is flipped.  
- **If clicked cell is 0**: Flip only the clicked cell.  

**Evidence**:  
- Clicking **C (g2, 0)** in step 2 flipped only **C** (0→1).  

---

## Glyph g3
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the cell **right** of it.  
  - If the cell is in the last column (e.g., C), the cell to the right is out of bounds; only the clicked cell is flipped.  
- **If clicked cell is 0**: Flip only the clicked cell.  

**Evidence**:  
- Clicking **A (g3, 0)** in step 3 flipped only **A** (0→1).  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **1**: Flip the clicked cell and the specified neighbor (below for g1, left for g2, right for g3).  
   - For **0**: Flip only the clicked cell.  
4. **Handle boundaries**: If the neighbor is out of bounds, skip it.  
5. **Update all cells simultaneously** using the original board state.  

## Unresolved Cases
- **Boundary scenarios**: Rules for cells at edges (e.g., bottom row for g1) are inferred but not explicitly tested in the trajectory.  
- **Neighbor interactions**: The rules assume the clicked cell’s value and neighbor’s value determine the outcome, but no explicit cases involving both neighbors being 1 or 0 are provided.  

This skill applies to all boards in the instance, as the rules are derived from observed transitions and generalized to other configurations.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Rule:** Clicking a g1 cell flips its value (0→1 or 1→0).  
**Evidence:**  
- Clicking **G** (g1, initial value 0) flipped it to 1.  
- Clicking **F** (g1, initial value 0) flipped it to 1.  
**Application:**  
- When a g1 cell is clicked, its value toggles. Neighbors are unaffected.  

---

#### **Glyph g3**  
**Rule:**  
1. Clicking a g3 cell flips its value (0→1 or 1→0).  
2. If the clicked cell was **0**, all neighboring cells with value **1** flip to **0**.  
**Evidence:**  
- Clicking **H** (g3, initial value 1) flipped it to 0.  
- Clicking **A** (g3, initial value 0) flipped it to 1 and flipped **B** (value 1) to 0.  
**Application:**  
- When a g3 cell is clicked:  
  - Flip the cell itself.  
  - If the cell was 0, flip all neighbors that were 1 to 0.  

---

#### **Glyph g2**  
**Rule:** **Unknown**  
**Evidence:**  
- No clicks were performed on any g2 cells (buttons **C**, **D**, **E**).  
**Application:**  
- Cannot infer rules for g2 based on the provided trajectory.  

---

### Notes  
- **Boundary Conditions:** No edge cases were observed, so rules assume all neighbors exist.  
- **Unresolved Cases:**  
  - For g2, no data exists to determine its behavior.  
  - For g3, the effect on neighbors when the clicked cell was 1 (or neighbors were 0) remains untested.  
- **Predictive Use:**  
  - Apply g1 and g3 rules to new boards. For g2, no predictions can be made.  

This skill is derived from the trajectory H16, where only g1 and g3 transitions were observed.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for P11: Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Rule:**  
- **When clicked:**  
  - If the clicked cell is **0**, it flips to **1**.  
  - If the clicked cell is **1**, it flips to **0** and **flips its down neighbor** (the cell directly below it).  

**Supporting Evidence:**  
1. **Step 2 (click B, g1):** B was 0 → flipped to 1 (no other changes).  
2. **Step 4 (click B, g1):** B was 1 → flipped to 0, and down neighbor E (1 → 0).  
3. **Step 6 (click F, g1):** F was 1 → flipped to 0, and down neighbor I (1 → 0).  

**Unresolved Case:**  
- No data exists for g1 when the clicked cell is 0 and neighbors are non-zero.  

---

#### **Glyph g2**  
**Rule:**  
- **When clicked:**  
  - The clicked cell flips its value (0 → 1, 1 → 0).  
  - **No effect on neighbors.**  

**Supporting Evidence:**  
1. **Step 1 (click D, g2):** D was 0 → flipped to 1 (no other changes).  
2. **Step 3 (click C, g2):** C was 1 → flipped to 0 (no other changes).  
3. **Step 5 (click E, g2):** E was 0 → flipped to 1 (no other changes).  

**Unresolved Case:**  
- No evidence of neighbor interactions for g2.  

---

#### **Glyph g3**  
**Rule:**  
- **When clicked:**  
  - The clicked cell flips its value (0 → 1, 1 → 0).  
  - **Flips its right neighbor** (the cell to the right, if it exists).  

**Supporting Evidence:**  
1. **Step 8 (click H, g3):** H was 1 → flipped to 0, and right neighbor I (0 → 1).  

**Unresolved Case:**  
- No data exists for g3 when the clicked cell is 0.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the rule for the glyph:**  
   - **g1:** Flip the cell. If it was 1, flip its down neighbor.  
   - **g2:** Flip the cell.  
   - **g3:** Flip the cell and its right neighbor (if it exists).  
4. **Simultaneously update all affected cells** using the original board state.  

---

### **Untested Possibilities**  
- **g1:** Could the down neighbor rule apply to other neighbors (e.g., left, right)?  
- **g3:** Could the right neighbor rule apply to other neighbors (e.g., up, down)?  
- **g2:** Could it interact with neighbors in specific patterns?  

**Evidence Rules Out:**  
- **g1 and g3:** No observed interactions beyond the specified rules.  
- **g2:** No observed neighbor interactions.  

---

### **Summary**  
The rules for glyphs g1, g2, and g3 are inferred from the trajectory H17. Each rule applies independently, and boundary conditions (e.g., edges of the board) are handled by ignoring non-existent neighbors. The skill is valid for the observed cases but may require further testing for edge scenarios.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Board Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Rule:**  
- **When clicked and the cell is 0:** Flip the clicked cell and the cell directly below it.  
- **When clicked and the cell is 1:** Flip the clicked cell and the cell directly to the left.  

**Evidence:**  
- **Step 2 (click F, g1, 0):** F (row 2, column 3) flipped to 1, and the cell below (I, row 3, column 3) flipped to 1.  
- **Step 3 (click G, g1, 1):** G (row 3, column 1) flipped to 0, with no left neighbor to affect.  
- **Step 4 (click E, g2, 0):** E (row 2, column 2) flipped to 1, and the diagonally down-left neighbor (G, row 3, column 1) flipped to 0.  

**Applicability:**  
- Applies to all g1 cells.  
- Boundary conditions: If no neighbor exists (e.g., leftmost or bottom row), the neighbor is ignored.  

---

#### **Glyph g2**  
**Rule:**  
- **When clicked and the cell is 0:** Flip the clicked cell and the cell diagonally down-left.  
- **When clicked and the cell is 1:** Flip the clicked cell and the cell diagonally up-right.  

**Evidence:**  
- **Step 1 (click D, g2, 0):** D (row 2, column 1) flipped to 1, with no diagonally down-left neighbor (row 3, column 0).  
- **Step 4 (click E, g2, 0):** E (row 2, column 2) flipped to 1, and the diagonally down-left neighbor (G, row 3, column 1) flipped to 0.  
- **Step 3 (click G, g1, 1):** G (row 3, column 1) flipped to 0 (no up-right neighbor).  

**Applicability:**  
- Applies to all g2 cells.  
- Boundary conditions: If no diagonal neighbor exists (e.g., top row or rightmost column), the neighbor is ignored.  

---

#### **Glyph g3**  
**Rule:**  
- **No evidence in the trajectory:** No recorded clicks on g3 cells (A, H, I).  
- **Unresolved:** Rules for g3 cannot be inferred from the provided data.  

**Applicability:**  
- Not applicable in this context.  
- Further observations are required to determine transitions for g3.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, or g3).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the rule** for the glyph and value:  
   - For **g1**: Flip the clicked cell and the cell directly below (if 0) or left (if 1).  
   - For **g2**: Flip the clicked cell and the diagonally down-left (if 0) or up-right (if 1).  
   - For **g3**: Rule unknown; no action can be determined.  
4. **Simultaneously update all affected cells** using the original board state.  

### **Unresolved Cases**  
- **g3 transitions:** No data is available to infer rules for g3.  
- **Boundary interactions:** Rules assume neighbors exist; edge cases (e.g., corner cells) may require adjustments.  

This skill applies to the given trajectory and supports predictions for future clicks on g1 and g2 cells.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Transition Rules in P11

## Glyph g1 (Buttons B, F, G)
**Rule**: Clicking a g1 cell toggles itself.  
**Evidence**:  
- **Step 2**: Clicking F (g1, value 1) toggles it to 0.  
- **Step 3**: Clicking A (g3) is not relevant, but other steps show g1 toggles itself.  
**Application**: Clicking a g1 cell always flips its value. No neighbor interactions are observed.  

## Glyph g2 (Buttons C, D, E)
**Rule**: Clicking a g2 cell toggles itself.  
**Evidence**:  
- No steps involve clicking g2 cells, so this rule is inferred from the pattern observed in g1 and g3.  
**Application**: Clicking a g2 cell always flips its value. No neighbor interactions are observed.  

## Glyph g3 (Buttons A, H, I)
**Rule**: Clicking a g3 cell toggles itself.  
**Evidence**:  
- **Step 1**: Clicking H (g3, value 1) toggles it to 0.  
- **Step 3**: Clicking A (g3, value 1) toggles it to 0.  
- **Step 4**: Clicking A (g3, value 0) toggles it to 1.  
**Application**: Clicking a g3 cell always flips its value. No neighbor interactions are observed.  

## Unresolved Cases
- **Neighbor Interactions**: The problem mentions that neighbor effects depend on the clicked cell's value, but no steps show changes to neighbors. This could indicate that neighbor interactions are either nonexistent, unobserved, or governed by rules not captured in the provided trajectory.  
- **Boundary Conditions**: No steps involve clicking edge cells (e.g., A, C, G, I) with specific neighbor interactions, so boundary behavior remains untested.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Toggle Value**: Flip the clicked cell's value (0 → 1 or 1 → 0).  
3. **Neighbor Effects**: No observed neighbor interactions; assume no changes to neighbors.  

**Note**: This skill assumes that clicking toggles the clicked cell only. Neighbor rules remain undetermined due to lack of evidence.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill: Transition Rules for Glyphs g1, g2, and g3

## Glyph g1
**Rule:**  
- **When clicked cell is 0:** Flip the clicked cell and its **down neighbor**.  
- **When clicked cell is 1:** Flip the clicked cell and its **up neighbor**.  

**Evidence:**  
- **Clicking F (g1, 0):** F (0→1) and I (0→1) flipped.  
- **Clicking G (g1, 0):** G (0→1) flipped (no down neighbor).  
- **Clicking B (g1, 0):** Not observed, but inferred from pattern.  

**Application:**  
For any g1 cell, check its original value. If 0, flip the cell and its down neighbor (if exists). If 1, flip the cell and its up neighbor (if exists).  

---

## Glyph g2
**Rule:**  
**Uncertain.** The only observed click (E, g2, 0) resulted in **no change**, which could indicate:  
1. The rule is **inactive** for g2, or  
2. The rule involves flipping the cell and neighbors, but the changes canceled due to original values.  

**Evidence:**  
- **Clicking E (g2, 0):** No observable changes.  

**Application:**  
No definitive rule can be inferred from the provided data. Further observations are required to distinguish between inactivity or a complex neighbor-dependent rule.  

---

## Glyph g3
**Rule:**  
- **When clicked cell is 0:** Flip the clicked cell and its **right neighbor**.  
- **When clicked cell is 1:** Flip the clicked cell and its **down-right neighbor**.  

**Evidence:**  
- **Clicking H (g3, 1):** H (1→0) flipped (no down-right neighbor).  
- **Clicking H (g3, 0):** H (0→1) and I (1→0) flipped.  
- **Clicking A (g3, 1):** A (1→0) and E (0→1) flipped (down-right neighbor).  

**Application:**  
For any g3 cell, check its original value. If 0, flip the cell and its right neighbor (if exists). If 1, flip the cell and its down-right neighbor (if exists).  

---

## Summary of Rules
| Glyph | Clicked Value | Action | Notes |
|-------|---------------|--------|-------|
| **g1** | 0 | Flip cell + down neighbor | Down neighbor must exist. |
| **g1** | 1 | Flip cell + up neighbor | Up neighbor must exist. |
| **g2** | 0 | **Uncertain** | No observable changes in provided data. |
| **g3** | 0 | Flip cell + right neighbor | Right neighbor must exist. |
| **g3** | 1 | Flip cell + down-right neighbor | Down-right neighbor must exist. |

**Unresolved Cases:**  
- **g2** rules require further data to confirm.  
- Boundary conditions (e.g., no neighbors) are handled by clipping.  

**Example Application:**  
If a new board has a g1 cell at position (row2, col3) with value 0, clicking it would flip the cell (0→1) and its down neighbor (row3, col3). If the down neighbor is 0, it becomes 1. If it is 1, it becomes 0.
</trajectory_skill>