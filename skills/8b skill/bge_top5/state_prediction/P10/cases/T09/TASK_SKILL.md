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