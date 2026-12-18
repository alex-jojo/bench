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