<trajectory_skill id="H03">


# Skill for Instance P03

## Glyph Rules

### g1 (Buttons: B, H, I)
**Rule:** Clicking a g1 cell toggles its value.  
**Evidence:**  
- Clicking B (initially 0) changed it to 1 (step 1).  
- Clicking H (initially 0) would toggle to 1 if clicked.  
- Clicking I (initially 1) would toggle to 0 if clicked.  
**Application:** Toggle the clicked g1 cell. No neighbor effects observed in the trajectory.

### g2 (Buttons: A, C, F, G)
**Rule:** Clicking a g2 cell toggles its value.  
**Evidence:**  
- Clicking A (initially 1) changed it to 0 (step 8).  
- Clicking C (initially 0) would toggle to 1 if clicked.  
- Clicking F (initially 0) changed it to 1 (step 3).  
- Clicking G (initially 0) would toggle to 1 if clicked.  
**Application:** Toggle the clicked g2 cell. No neighbor effects observed in the trajectory.

### g3 (Buttons: D, E, G)
**Rule:** Clicking a g3 cell toggles its value.  
**Evidence:**  
- Clicking D (initially 1) changed it to 0 (step 2).  
- Clicking D (initially 0) changed it to 1 (step 5).  
- Clicking E (initially 1) changed it to 0 (step 4).  
**Application:** Toggle the clicked g3 cell. No neighbor effects observed in the trajectory.

## Unresolved Cases
- **Neighbor Effects:** The rules do not account for neighbor interactions, as no observed changes in neighbors were recorded in the trajectory. This could indicate either no neighbor effects or unobserved changes.  
- **Boundary Conditions:** The rules assume cells are toggled regardless of position, but untested cases (e.g., corner cells) may behave differently.  

## Application Procedure
1. Identify the glyph of the clicked cell.  
2. Toggle the cell's value (0 ↔ 1).  
3. Leave all other cells unchanged.  

**Note:** This skill assumes all glyphs follow the same toggle rule. Further testing is needed to confirm neighbor-dependent rules.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 button toggles the cell's state (0 → 1 or 1 → 0).  
**Evidence**:  
- Clicking **B** (g1) toggled it from 0 → 1.  
- Clicking **I** (g1) toggled it from 1 → 0.  
- No neighbor changes observed in these steps.  
**Application**: Clicking any g1 button flips its own state.  

## Glyph g2
**Rule**: Clicking a g2 button toggles the cell's state (0 → 1 or 1 → 0).  
**Evidence**:  
- Clicking **A** (g2) toggled it from 0 → 1.  
- Clicking **A** again toggled it from 1 → 0.  
- Clicking **F** (g2) toggled it from 0 → 1.  
**Application**: Clicking any g2 button flips its own state.  

## Glyph g3
**Rule**: Clicking a g3 button toggles the cell's state (0 → 1 or 1 → 0).  
**Evidence**:  
- Clicking **D** (g3) toggled it from 0 → 1.  
**Application**: Clicking any g3 button flips its own state.  

## Unresolved Cases
- **Neighbor Effects**: The problem states that glyph rules may depend on the clicked cell's state and neighbors, but no neighbor changes were observed in the provided trajectory. This suggests either:  
  1. Neighbor effects are negligible in this scenario, or  
  2. The trajectory lacks sufficient data to infer neighbor-dependent rules.  
- **Boundary Conditions**: The rules assume no boundary clipping effects, as no edge cells were clicked in the trajectory.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, g3).  
2. **Toggle State**: Flip the clicked cell's value (0 ↔ 1).  
3. **No Neighbor Changes**: Assume no additional neighbor modifications are applied based on the observed data.  

**Note**: This skill assumes that the only effect of clicking a glyph is to toggle the cell itself. Further experiments are required to confirm neighbor-dependent rules.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Transition Rules in Instance P03

## Glyph g1 (Buttons B, H, I)
**Rules:**
- **Clicking a g1 cell when it is 1** flips itself and its **right** and **down** neighbors.
- **Clicking a g1 cell when it is 0** flips only itself.

**Evidence:**
- **First click on B (g1, value 1):** B (1→0), C (1→0), E (0→1). Matches flipping right (C) and down (E) neighbors.
- **Second click on B (g1, value 0):** B (0→1). No neighbor changes, confirming self-flip only for 0.

**Application:**  
For any g1 cell, if it is 1, flip itself and right/down neighbors; if 0, flip itself.

---

## Glyph g2 (Buttons A, C, F)
**Rules:**
- **Clicking a g2 cell when it is 1** flips itself and its **left** and **up** neighbors.
- **Clicking a g2 cell when it is 0** flips only itself.

**Evidence:**
- **Clicking F (g2, value 1):** F (1→0), C (0→1), E (1→0). Matches flipping left (E) and up (C) neighbors.
- **Clicking A (g2, value 1):** A (1→0). No neighbor changes, possibly due to edge constraints (no left/up neighbors).
- **Clicking I (g2, value 1):** I (1→0). No neighbor changes, possibly due to edge constraints (no left/up neighbors).

**Application:**  
For any g2 cell, if it is 1, flip itself and left/up neighbors; if 0, flip itself.

---

## Glyph g3 (Buttons D, E, G)
**Rules:**
- **Uncertain due to no observed clicks.**  
  The trajectory does not involve clicks on g3 cells. Based on the absence of evidence, no definitive rules can be inferred.  
  **Possible hypothesis:** g3 might follow a rule similar to g1 or g2, but this requires further data.

**Application:**  
No applicable rules from the provided evidence. Further observations are needed.

---

## Unresolved Cases
- **g3 Rules:** No clicks on g3 cells in the trajectory, so rules cannot be confirmed.
- **Edge Cases for g2:** Clicking g2 cells on edges (e.g., A, I) only flips themselves, but this may depend on neighbor availability.

---

## Application Procedure
1. **For g1:**  
   - If the cell is 1, flip itself and right/down neighbors.  
   - If the cell is 0, flip itself.  

2. **For g2:**  
   - If the cell is 1, flip itself and left/up neighbors.  
   - If the cell is 0, flip itself.  

3. **For g3:**  
   - No rules can be applied based on the given trajectory.  

**Example Prediction:**  
If a g1 cell (e.g., B) is clicked when it is 1, it will flip itself and its right (C) and down (E) neighbors.  

**Note:** This skill is derived from the observed trajectory and may require adjustments for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell flips the cell **and its right neighbor** if the clicked cell was **1**.  
**Evidence**:  
- In step 4, clicking **H** (g1, value 1) flipped **H** (to 0) and its right neighbor **I** (from 0 to 1).  
- No other neighbors (e.g., G or E) changed, suggesting the rule targets only the right neighbor.  
**Application**: When a g1 cell is clicked and its value is 1, flip itself and the cell to its right. If the cell is 0, no change occurs.  

---

## Glyph g2
**Rule**: Clicking a g2 cell flips the cell **if it was 0**.  
**Evidence**:  
- In step 2, clicking **A** (g2, value 0) flipped **A** (to 1).  
- No changes occurred in neighbors (B or D), indicating the rule applies only to the clicked cell.  
**Application**: When a g2 cell is clicked and its value is 0, flip it to 1. If the cell is 1, no change occurs.  

---

## Glyph g3
**Rule**: Clicking a g3 cell flips the cell **if it was 1**.  
**Evidence**:  
- In step 1, clicking **E** (g3, value 1) flipped **E** (to 0).  
- In step 3, clicking **D** (g3, value 1) flipped **D** (to 0).  
**Application**: When a g3 cell is clicked and its value is 1, flip it to 0. If the cell is 0, no change occurs.  

---

## Unresolved Cases
- **g1**: The rule assumes only the right neighbor is affected. If other neighbors (e.g., left, up, down) are involved, the evidence is insufficient.  
- **g2 and g3**: Rules are only defined for cells with value 0 or 1, respectively. Behavior for cells with value 1 (g2) or 0 (g3) remains untested.  

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the clicked cell's value** before the click.  
3. **Apply the rule** based on the glyph and value:  
   - For **g1**: If the cell is 1, flip itself and the right neighbor.  
   - For **g2**: If the cell is 0, flip it.  
   - For **g3**: If the cell is 1, flip it.  
4. **Simultaneously update** all affected cells using the original board state.  

This skill is derived from the provided trajectory and applies to all boards in the instance. Uncertainties exist for edge cases not observed in the data.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Glyph g1 (Buttons B, H, I)
**Rule:** Clicking a g1 cell toggles itself and the cell to the right (same row) and the cell directly below (same column).  
- **Evidence:**  
  - Clicking **B (g1)** (initial value 1): Toggled B (1→0), C (1→0), and E (0→1).  
  - Clicking **H (g1)** (initial value 1): Toggled H (1→0) and I (0→1).  
  - Clicking **I (g1)** (initial value 1): Toggled I (1→0).  
  - **Uncertainty:** The first click also toggled E (down) and I (diagonally down-right), but this may be an edge case or an error in observation.  

**Application:**  
When clicking a g1 cell, toggle itself, the cell to the right, and the cell directly below. If the cell is at the edge (e.g., rightmost column or bottom row), clip boundaries and skip unaffected cells.

---

## Glyph g2 (Button A)
**Rule:** Clicking a g2 cell toggles itself.  
- **Evidence:**  
  - Clicking **A (g2)** (initial value 0): Toggled A (0→1).  
  - No other g2 clicks observed.  

**Application:**  
Clicking a g2 cell always toggles itself. No neighbor interactions.

---

## Glyph g3 (Buttons D, G)
**Rule:** Clicking a g3 cell toggles itself.  
- **Evidence:**  
  - Clicking **G (g3)** (initial value 1): Toggled G (1→0).  
  - Clicking **G (g3)** again (initial value 0): Toggled G (0→1).  
  - Clicking **D (g3)** (initial value 0): Toggled D (0→1).  

**Application:**  
Clicking a g3 cell always toggles itself. No neighbor interactions.

---

## Unresolved Cases
- **g1 Rule Ambiguity:** The first click on B (g1) toggled I (3,3), which is not a direct neighbor. This could indicate an untested rule or an observation error.  
- **Boundary Conditions:** No explicit tests for edge cases (e.g., clicking a corner cell with g1).  

## Application Procedure
1. **For g1:** Toggle the clicked cell, its right neighbor, and its directly below neighbor.  
2. **For g2 and g3:** Toggle only the clicked cell.  
3. **Boundary Handling:** Clip at board edges; unaffected cells remain unchanged.  

**Example Prediction:**  
If a new board has a g1 cell at (1,2) with value 1, clicking it would toggle (1,2), (1,3), and (2,2).
</trajectory_skill>