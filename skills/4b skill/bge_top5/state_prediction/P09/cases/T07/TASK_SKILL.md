<trajectory_skill id="H03">


### Skill Output

#### **g1 Transition Rules**
- **When clicked on 1 (original value 1):**
  - Flip the clicked cell (1 → 0).
  - Flip the **right** and **down** neighbors.
- **When clicked on 0 (original value 0):**
  - Flip the clicked cell (0 → 1).
  - **No neighbors are affected**.

**Supporting Evidence:**
- **Step 2 (click D, g1, original 1):** D (1) → 0; E (1) → 0; G (1) → 0. This matches flipping the cell and right/down neighbors.
- **Step 3 (click I, g1, original 0):** I (0) → 1; no neighbors changed. This matches flipping the cell with no neighbors affected.

#### **g2 Transition Rules**
- **When clicked on 1 (original value 1):**
  - Flip the clicked cell (1 → 0).
  - Flip the **up** and **left** neighbors.
- **When clicked on 0 (original value 0):**
  - Flip the clicked cell (0 → 1).
  - **No neighbors are affected**.

**Supporting Evidence:**
- **Step 1 (click F, g2, original 1):** F (1) → 0; C (0) → 1; E (0) → 1. This matches flipping the cell and up/left neighbors.
- **Step 4 (click A, g2, original 0):** A (0) → 1; no neighbors changed. This matches flipping the cell with no neighbors affected.

#### **g3 Transition Rules**
- **When clicked on 0 (original value 0):**
  - Flip the clicked cell (0 → 1).
  - **No neighbors are affected**.

**Supporting Evidence:**
- **Step 5 (click B, g3, original 0):** B (0) → 1; no neighbors changed. This matches flipping the cell with no neighbors affected.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the corresponding rule** based on the glyph and original value:
   - **g1**: 
     - If 1 → flip cell and flip right/down neighbors.
     - If 0 → flip cell only.
   - **g2**: 
     - If 1 → flip cell and flip up/left neighbors.
     - If 0 → flip cell only.
   - **g3**: 
     - If 0 → flip cell only.
4. **Update neighbors** using the neighbor_table based on (clicked, neighbor) pairs, but **only for g1 and g2**. For g3, no neighbors are affected.
5. **Clip at boundaries** and apply changes **simultaneously** using the original board state.

---

### **Unresolved Cases**
- **g3**: No data exists for clicks on g3 when the cell is 1. The rule for g3 when clicked on 1 is **untested** and cannot be inferred from the provided trajectory.  
- **g1 and g2**: The neighbor_table entries for (0,1) and (1,0) are **uncertain** due to insufficient data in the trajectory. These entries may vary based on additional unobserved cases.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (clicked value 1):**
- **Rule:** When a cell with glyph **g1** is clicked and its value is **1**, it **flips to 0**.  
  - **Neighbors (original value 1):** All neighbors are **flipped to 0**.  
  - **Neighbors (original value 0):** Not specified in observed transitions.  
  - **Example:** Clicking D (g1, original 1) in the trajectory flips D to 0 and neighbors C, E, A, G to 0.

#### **Glyph g1 (clicked value 0):**
- **Rule:** When a cell with glyph **g1** is clicked and its value is **0**, it **flips to 1**.  
  - **Neighbors (original value 0):** Flipped to **1** (based on observed step 4).  
  - **Neighbors (original value 1):** Flipped to **1** (unconfirmed, but inferred from step 4).  
  - **Example:** Clicking D (g1, original 0) in step 4 flips D to 1 and neighbors C and E to 1, while A and G remain 1 (uncertain).

#### **Glyph g2 (clicked value 0):**
- **Rule:** When a cell with glyph **g2** is clicked and its value is **0**, it **flips to 1**.  
  - **Neighbors (original value 0):** Flipped to **1** (e.g., B in step 1).  
  - **Neighbors (original value 1):** Flipped to **1** (e.g., D in step 1).  
  - **Example:** Clicking C (g2, original 0) in step 1 flips C to 1 and neighbors B and D to 1.

#### **Glyph g3 (clicked value 0):**
- **Rule:** When a cell with glyph **g3** is clicked and its value is **0**, it **flips to 1**.  
  - **Neighbors (original value 1):** Flipped to **1** (e.g., F in step 2).  
  - **Neighbors (original value 0):** Flipped to **0** (e.g., H in step 2).  
  - **Example:** Clicking G (g3, original 0) in step 2 flips G to 1 and neighbors F (1 → 1) and H (0 → 0).

---

### **Supporting Evidence:**
- **g1 (1):** Step 3 (click D, original 1) flips D to 0 and neighbors C, E, A, G to 0.  
- **g1 (0):** Step 4 (click D, original 0) flips D to 1 and neighbors C, E to 1 (A and G remain 1, unconfirmed).  
- **g2 (0):** Step 1 (click C, original 0) flips C to 1 and neighbors B, D to 1.  
- **g3 (0):** Step 2 (click G, original 0) flips G to 1 and neighbors F (1 → 1), H (0 → 0).

---

### **Application Procedure:**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the corresponding rule** for the glyph and value:  
   - **g1 (0):** Flip the cell and neighbors based on the neighbor_table (00 → 1, 01 → 1, 10 → 1, 11 → 0).  
   - **g1 (1):** Flip the cell and neighbors (11 → 0).  
   - **g2 (0):** Flip the cell and neighbors (00 → 1, 01 → 1).  
   - **g3 (0):** Flip the cell and neighbors (01 → 1, 00 → 0).  
4. **Update all cells simultaneously** using the original board state.  
5. **Clip at boundaries** and **ignore cells not in the stencil**.  

---

### **Unresolved Cases:**
- **g1 (0):** The behavior for neighbors with original value 1 is unclear (step 4).  
- **g1 (0):** The effect on cells not directly adjacent (e.g., A in step 4) requires further observation.  

This skill is derived from the observed transitions in the trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Transition Rules for Glyphs g1, g2, and g3

**Supported Rules:**

- **Glyph g1**:  
  - **Cell Behavior**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - **Neighbor Behavior**: Neighbors are **not affected**. Their values remain unchanged.  
  - **Neighbor Table**: For any (clicked, neighbor) pair, the neighbor retains its original value.  
    - Example: If the clicked cell is 0 and the neighbor is 0, the neighbor remains 0.  

- **Glyph g2**:  
  - **Cell Behavior**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - **Neighbor Behavior**: Neighbors are **not affected**. Their values remain unchanged.  
  - **Neighbor Table**: For any (clicked, neighbor) pair, the neighbor retains its original value.  

- **Glyph g3**:  
  - **Cell Behavior**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
  - **Neighbor Behavior**: Neighbors are **not affected**. Their values remain unchanged.  
  - **Neighbor Table**: For any (clicked, neighbor) pair, the neighbor retains its original value.  

**Application Procedure:**  
1. **Click a cell**: Determine its glyph (g1, g2, or g3).  
2. **Flip the cell**: Change its value from 0 to 1 or 1 to 0.  
3. **Check neighbors**: If the cell is at a boundary (e.g., corner or edge), it has fewer neighbors. For each neighbor, retain its original value (no change).  
4. **Apply changes simultaneously**: All updates (cell and neighbors) are based on the original board state before the click.  

**Unresolved Cases:**  
- The neighbor_table entries for glyphs are inferred based on observed steps, but no explicit rules are provided for all possible (clicked, neighbor) combinations.  
- The rules assume that neighbors are unaffected regardless of their original state, which is consistent with the given trajectory but may not cover all edge cases.  

**Evidence from Trajectory H06:**  
- **Step 1 (A, g2)**: Flipped from 1 → 0; neighbors (B, D) remained 0.  
- **Step 2 (D, g1)**: Flipped from 0 → 1; neighbors (E, G) remained 0 and 1.  
- **Step 3 (H, g3)**: Flipped from 1 → 0; neighbor (G, I) remained 1 and 1.  
- **Step 4 (G, g3)**: Flipped from 1 → 0; neighbor (H) remained 0.  

These steps confirm that flipping the cell and leaving neighbors unchanged aligns with the observed outcomes. No conflicting evidence is present in the trajectory.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
# Skill: Button Click Transition Rules for g1, g2, g3

## Supported Rules
Each glyph (g1, g2, g3) has a rule that when clicked, the cell's value flips (0 becomes 1, 1 becomes 0). No neighbors are affected by the click. This rule applies regardless of the cell's original value (0 or 1) or the glyph type.

## Supporting Evidence
1. **g1**:  
   - Clicking E (g1) when it was 0 flipped it to 1 (step 2).  
   - Clicking E again (g1) when it was 1 flipped it back to 0 (step 3).  
   - No neighbors changed in either case.  

2. **g2**:  
   - Clicking F (g2) when it was 0 flipped it to 1 (step 6).  
   - No neighbors changed.  

3. **g3**:  
   - Clicking B (g3) when it was 0 flipped it to 1 (step 1).  
   - Clicking G (g3) when it was 0 flipped it to 1 (step 4).  
   - No neighbors changed in either case.  

## Application Procedure
To apply the rule for any glyph:  
1. Click the button.  
2. The cell's value flips (0 → 1 or 1 → 0).  
3. No neighboring cells are modified.  

## Unresolved Cases
- The rule does not account for potential interactions between glyphs or complex neighbor effects observed in other scenarios.  
- The problem statement suggests glyphs may have different behaviors based on cell value, but the provided trajectory does not show such variations.  

## Cited Trajectory
- **Trajectory H09**: All clicks resulted in cell flips with no neighbor changes, consistent with the inferred rules.  
```
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
- **Rule**: Clicking a `g1` cell **flips** its value (0 ↔ 1).  
- **Neighbors**: No neighbors are affected.  
- **Supporting Evidence**:  
  - **Step 5**: Clicking `A` (g1, original 1) flips to 0. Neighbors `B` (0) and `D` (1) remain unchanged.  
  - **Unresolved**: No data for `g1` when the clicked cell is 0.  

#### **g2**  
- **Rule**: Clicking a `g2` cell **flips** its value (0 ↔ 1).  
- **Neighbors**:  
  - **Left neighbor**: Flipped if its original value is 0.  
  - **Right neighbor**: Not flipped if its original value is 1.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking `C` (g2, original 0) flips to 1. Left neighbor `B` (0) becomes 1; right neighbor `D` (1) remains 1.  
  - **Step 6**: Clicking `C` (g2, original 1) flips to 0. Left neighbor `B` (0) becomes 1; right neighbor `D` (1) remains 1.  
  - **Unresolved**: No data for `g2` when the clicked cell is 0 and the left neighbor is 1, or when the right neighbor is 0.  

#### **g3**  
- **Rule**: Clicking a `g3` cell **flips** its value (0 ↔ 1).  
- **Neighbors**: No neighbors are affected.  
- **Supporting Evidence**:  
  - **Step 1**: Clicking `G` (g3, original 0) flips to 1. Right neighbor `H` (1) remains 1.  
  - **Step 4**: Clicking `H` (g3, original 1) flips to 0. Neighbors `G` (1), `I` (0), and `E` (1) remain unchanged.  
  - **Step 3**: Clicking `B` (g3, original 0) flips to 1. Neighbors `A` (1), `C` (1), and `D` (1) remain unchanged.  
  - **Unresolved**: No data for `g3` when the clicked cell is 0 and the neighbor is 0, or when the clicked cell is 1 and the neighbor is 0.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
   - **g1**: Flip the cell. No neighbors change.  
   - **g2**: Flip the cell. If the left neighbor is 0, flip it; if the right neighbor is 1, leave it unchanged.  
   - **g3**: Flip the cell. No neighbors change.  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

### **Unresolved Cases**  
- **g1**: No data for when the clicked cell is 0.  
- **g2**: No data for cases where the left neighbor is 1 or the right neighbor is 0.  
- **g3**: No data for cases where neighbors are 0 or 1 when the clicked cell is 1.  

This skill is grounded in the observed trajectory but may require further testing for edge cases.
</trajectory_skill>