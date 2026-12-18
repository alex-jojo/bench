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

<trajectory_skill id="H04">


### Skill for P03 Instance

#### **Glyph g1 Rule**  
- **Action**: Clicking a `g1` cell toggles itself.  
- **Neighbor Effect**: If the clicked `g1` cell is **1**, it also toggles the **cell directly below** (if within bounds). If the cell is at the **bottom row**, it toggles the **cell to the right** (if within bounds).  
- **Evidence**:  
  - Clicking **B (g1)** when it was **0** (step 2): Only B toggled.  
  - Clicking **B (g1)** when it was **1** (step 3): B toggled, and **E (below)** toggled.  
  - Clicking **H (g1)** when it was **1** (step 6): H toggled, and **I (right)** toggled.  
- **Unresolved**: The rule depends on position (bottom row vs. others), but the problem states rules are per glyph, not position. This suggests a potential ambiguity in the rule's generalization.

#### **Glyph g2 Rule**  
- **Action**: Clicking a `g2` cell toggles itself **regardless of its original value** (0 or 1).  
- **Evidence**:  
  - Clicking **A (g2)** when it was **0** (step 1): A toggled to 1.  
  - Clicking **A (g2)** when it was **1** (step 4): A toggled to 0.  
- **Unresolved**: No evidence of neighbor effects for `g2`, so the rule is strictly self-toggling.

#### **Glyph g3 Rule**  
- **Action**: Clicking a `g3` cell toggles itself **regardless of its original value** (0 or 1).  
- **Evidence**:  
  - Clicking **E (g3)** when it was **0** (step 5): E toggled to 1.  
- **Unresolved**: No data on `g3` being clicked when it was **1**, so neighbor effects (if any) remain unverified.

---

### **Application Procedure**  
1. **For `g1`**:  
   - Clicking a `g1` cell toggles itself.  
   - If the cell is **1**, toggle the **cell below** (or **right** if at bottom).  
   - Example: Clicking **B (g1)** when it is **1** toggles **B** and **E**.  

2. **For `g2`**:  
   - Clicking a `g2` cell toggles itself.  
   - Example: Clicking **A (g2)** toggles **A** regardless of its state.  

3. **For `g3`**:  
   - Clicking a `g3` cell toggles itself.  
   - Example: Clicking **E (g3)** toggles **E**.  

**Note**: Rules are applied simultaneously using the original board state. Neighbors are only affected for `g1` when the clicked cell is **1**, and the effect depends on position (bottom row vs. others). Unverified cases (e.g., `g3` when **1**) may have additional effects not observed in the trajectory.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Transition Rules in Instance P03

#### **Glyph g1**  
**Rule**: Clicking a `g1` cell **flips** its value (0 → 1, 1 → 0).  
**Evidence**:  
- **Step 2**: Clicking `B` (g1, value 0) → changed to 1.  
- **Step 3**: Clicking `B` (g1, value 1) → changed to 0.  
**Applicability**: Applies universally to all `g1` cells.  
**Unresolved**: No evidence for interactions with neighbors.  

---

#### **Glyph g2**  
**Rule**: Clicking a `g2` cell **flips** its value and **toggles the left neighbor** (if it exists).  
**Evidence**:  
- **Step 4**: Clicking `C` (g2, value 1) → flipped to 0, and toggled left neighbor `B` (0 → 1).  
**Applicability**: Applies to all `g2` cells, with left neighbor toggling.  
**Unresolved**: No evidence for other neighbor interactions (e.g., down, right).  

---

#### **Glyph g3**  
**Rule**: Clicking a `g3` cell **flips** its value.  
**Evidence**:  
- **Step 1**: Clicking `E` (g3, value 0) → flipped to 1.  
**Applicability**: Applies universally to all `g3` cells.  
**Unresolved**: No evidence for neighbor interactions.  

---

### Application Procedure  
1. **For any click**:  
   - **Check the glyph** of the clicked cell.  
   - **Flip the clicked cell** (0 ↔ 1).  
   - **For g2**: Toggle the **left neighbor** (if it exists).  
2. **Boundary Handling**:  
   - Neighbors outside the grid are ignored (clipped).  
   - No chained updates; all changes are applied simultaneously using the original board state.  

### Unresolved Cases  
- **g2 neighbor interactions**: The rule for `g2` only accounts for the left neighbor. Other neighbors (e.g., down, right) are untested.  
- **g1/g3 neighbor effects**: No evidence exists to confirm if these glyphs influence neighbors.  

### Example Prediction  
**Scenario**: Click `C` (g2, value 1) on a board where `B` is 0.  
**Result**:  
- `C` → 0 (flip).  
- `B` → 1 (toggled).  
- Other cells remain unchanged.  

This skill is derived from the given trajectory and applies to the instance's rules. Uncertainties remain for edge cases not observed in the data.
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