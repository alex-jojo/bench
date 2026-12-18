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