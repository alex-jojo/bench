<trajectory_skill id="H03">


# Skill for Instance P06

## Glyph Transition Rules

### g1 (Buttons: E, G, I)
- **When clicked is 1**:
  - **Flips** the clicked cell to 0.
  - **Affects** down and right neighbors.
  - **Neighbor Table**:
    - (1, 0) → 1 (down neighbor)
    - (1, 1) → 0 (right neighbor)
- **When clicked is 0**:
  - **Flips** the clicked cell to 1.
  - **Affects** up and right neighbors.
  - **Neighbor Table**:
    - (0, 0) → 0 (up neighbor)
    - (0, 1) → 0 (right neighbor)

### g2 (Buttons: A, C, H)
- **When clicked is 1**:
  - **Flips** the clicked cell to 0.
  - **Affects** up, left, and right neighbors.
  - **Neighbor Table**:
    - (1, 0) → 1 (up neighbor)
    - (1, 1) → 0 (left neighbor)
    - (1, 1) → 1 (right neighbor)
- **When clicked is 0**:
  - **Flips** the clicked cell to 1.
  - **No neighbors affected** (untested; inferred from g3's rule).

### g3 (Buttons: B, D, F)
- **When clicked is 1**:
  - **Flips** the clicked cell to 0.
  - **No neighbors affected**.
- **When clicked is 0**:
  - **Flips** the clicked cell to 1.
  - **No neighbors affected**.

---

## Application Procedure

1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).
2. **Check Original Value**: Note the original state (0 or 1) of the clicked cell.
3. **Apply Rule**:
   - For **g1**:
     - If clicked is 1: Flip cell, update down and right neighbors using neighbor tables.
     - If clicked is 0: Flip cell, update up and right neighbors using neighbor tables.
   - For **g2**:
     - If clicked is 1: Flip cell, update up, left, and right neighbors using neighbor tables.
     - If clicked is 0: Flip cell (no neighbors affected).
   - For **g3**:
     - Flip cell regardless of its original value (no neighbors affected).

---

## Supporting Evidence

- **g1 Rule for 1**: Confirmed by clicking E (step 2) and G (step 3).
- **g1 Rule for 0**: Confirmed by clicking G (step 3).
- **g2 Rule for 1**: Confirmed by clicking H (step 4).
- **g3 Rules**: Confirmed by clicking B (step 1) and F (step 5).

**Unresolved Case**: The rule for g2 when clicked is 0 has not been tested. It is inferred to match g3's behavior (no neighbor effects) but requires further validation.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance P06

#### **Glyph g1**  
**Rule**: Not fully determined from the given trajectory.  
**Evidence**: No direct clicks on g1 cells were observed. However, when a g2 cell (H) was clicked (value 0), the adjacent g1 cell (E) was flipped. This suggests that g2's rule affects g1 cells, but no rule for g1 itself is inferred.  
**Application**: Unresolved. Requires further observation of g1 clicks or interactions.  

---

#### **Glyph g2**  
**Rule**:  
- **When clicked as 0**:  
  - Flips **itself**, its **left neighbor**, and **below neighbor**.  
  - Neighbors are flipped regardless of their original value.  
- **When clicked as 1**:  
  - **Unresolved** (no observed data).  
**Evidence**:  
1. Clicking H (g2, value 0) caused H (self), E (left), and G (below) to flip.  
2. E (g1, original 1) flipped to 0; G (g1, original 0) flipped to 1.  
3. The rule applies to all neighbors (left and below) for clicked value 0.  
**Application**:  
- Clicking a g2 cell (value 0) flips itself and its left and below neighbors.  
- For value 1, the rule is unknown.  

---

#### **Glyph g3**  
**Rule**:  
- **When clicked (regardless of value)**:  
  - Flips **itself**.  
  - **No effect on neighbors**.  
**Evidence**:  
1. Clicking F (g3, value 0) flipped F to 1.  
2. Clicking D (g3, value 1) flipped D to 0.  
3. No neighbor changes observed during g3 clicks.  
**Application**:  
- Clicking a g3 cell toggles its value (0 ↔ 1).  

---

### **Application Procedure**  
1. **For g3**:  
   - Clicking any g3 cell flips its value.  
   - Example: Clicking F (g3, value 0) → F becomes 1.  
2. **For g2**:  
   - Clicking a g2 cell with value 0 flips itself, left, and below neighbors.  
   - Example: Clicking H (g2, value 0) → H, E, and G flip.  
3. **For g1**:  
   - No rule inferred. Requires additional data.  

### **Unresolved Cases**  
- **g1 Rule**: No observed clicks on g1 cells.  
- **g2 Rule for Value 1**: No data to determine behavior.  

This skill applies to the observed trajectory (H13) and generalizes to other boards. Unresolved cases require further experimentation.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Transition Rules in Instance P06

## Glyph g1 (g1)
**Rule:** Clicking a g1 toggles itself, the right neighbor, and the down neighbor.  
**Evidence:**  
- **Step 2 (click E):** E (g1) toggled itself (from 1→0), right neighbor F (from 0→1), and down neighbor H (from 0→1).  
- **Step 4 (click G):** G (g1) toggled itself (from 1→0), right neighbor H (from 1→0), and down neighbor (invalid, so no effect).  
- **Step 7 (click G):** G (g1) toggled itself (from 0→1), right neighbor H (from 0→1), and down neighbor (invalid). The change in I (from 0→1) may be due to an untested edge case or a misinterpretation of neighbor definitions.  

**Application:**  
When clicking a g1, toggle itself, the right neighbor, and the down neighbor. For edge cases (e.g., bottom row), ignore invalid neighbors.

---

## Glyph g2 (g2)
**Rule:** Clicking a g2 toggles itself and the left neighbor (if exists) or the right neighbor (if left doesn't exist).  
**Evidence:**  
- **Step 1 (click C):** C (g2) toggled itself (1→0) and left neighbor B (0→1).  
- **Step 5 (click A):** A (g2) toggled itself (1→0) and right neighbor B (1→0).  
- **Step 6 (click B):** B (g2) toggled itself (1→0) and left neighbor A (0→0).  

**Application:**  
When clicking a g2, toggle itself and the left neighbor (if exists) or the right neighbor (if left doesn't exist).  

---

## Glyph g3 (g3)
**Rule:** Clicking a g3 toggles itself.  
**Evidence:**  
- **Step 3 (click F):** F (g3) toggled itself (1→0).  
- **Step 6 (click B):** B (g3) toggled itself (1→0).  

**Application:**  
When clicking a g3, toggle itself only.  

---

## Unresolved Cases
- **g1's effect on I in Step 7:** The change in I (from 0→1) when clicking G (g1) is unexplained by the current rule. This could indicate an untested edge case or a misinterpretation of neighbor definitions.  
- **Boundary Conditions:** The rules assume standard neighbor definitions, but edge cases (e.g., bottom row for g1) may require further validation.  

**Skill Summary:**  
Use the rules above to predict board transitions. For g1, toggle itself, right, and down neighbors. For g2, toggle itself and adjacent left/right. For g3, toggle itself. Edge cases may require additional analysis.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P06

#### **Glyph g1**  
**Rule:**  
- **When clicked as 0:** Flip the clicked cell, its right neighbor, and its down neighbor.  
- **When clicked as 1:** Flip only the clicked cell.  

**Supporting Evidence:**  
- **Step 1 (E, g1, 0):** Clicking E (0) flipped E, F (right), and H (down).  
- **Step 7 (G, g1, 0):** Clicking G (0) flipped G and H (right).  
- **Step 6 (I, g1, 1):** Clicking I (1) flipped only I.  
- **Step 5 (D, g3, 1):** Clicking D (g3, 1) flipped only D.  

**Application Procedure:**  
For a g1 cell, check its value before clicking. If 0, flip itself, right, and down neighbors. If 1, flip only itself.  

---

#### **Glyph g2**  
**Rule:**  
- **When clicked as 0:** Flip the clicked cell and its left neighbor.  
- **When clicked as 1:** Flip only the clicked cell.  

**Supporting Evidence:**  
- **Step 3 (C, g2, 1):** Clicking C (1) flipped C and B (left).  
- **Step 8 (C, g2, 0):** Clicking C (0) flipped C and B (left).  
- **Step 2 (H, g2, 0):** Clicking H (0) flipped only H.  
- **Step 4 (H, g2, 1):** Clicking H (1) flipped only H.  

**Application Procedure:**  
For a g2 cell, check its value before clicking. If 0, flip itself and left neighbor. If 1, flip only itself.  

---

#### **Glyph g3**  
**Rule:**  
- **When clicked as 1:** Flip only the clicked cell.  
- **When clicked as 0:** **Uncertain** (no observed data).  

**Supporting Evidence:**  
- **Step 5 (D, g3, 1):** Clicking D (1) flipped only D.  

**Application Procedure:**  
For a g3 cell, if clicked as 1, flip only itself. For a g3 cell clicked as 0, the rule is **unconfirmed** and requires further observation.  

---

### Notes  
- **Boundary Handling:** Neighbors outside the board are ignored. For example, clicking a corner cell (e.g., G) affects only valid neighbors (e.g., H for G).  
- **Unresolved Cases:** The rule for g3 when clicked as 0 is not determined by the provided trajectory.  
- **Consistency:** Rules for g1 and g2 are fully validated by the trajectory, while g3’s rule is inferred from a single example.  

This skill applies to all boards in the instance, assuming the same transition rules for each glyph.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for P06: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:**  
- **When clicked cell is 1:** Flip the clicked cell itself, its **right** neighbor, and its **down** neighbor.  
- **When clicked cell is 0:** Flip the clicked cell itself and its **right** neighbor.  

**Supporting Evidence:**  
1. **Clicking E (g1, 1):**  
   - Original state: E=1, F=1, H=0.  
   - After click: E=0 (flip), F=0 (flip), H=1 (flip).  
   - Matches rule: flips itself, right (F), and down (H).  

2. **Clicking G (g1, 0):**  
   - Original state: G=0, H=0.  
   - After click: G=1 (flip), H=1 (flip).  
   - Matches rule: flips itself and right (H).  

**Application Procedure:**  
- For a g1 cell, check its original value.  
- If **1**, flip itself, right, and down neighbors.  
- If **0**, flip itself and right neighbor.  

---

## Glyph g2
**Rule:**  
- **When clicked cell is 1:** Flip the clicked cell itself, its **up** neighbor, and its **left** neighbor.  
- **When clicked cell is 0:** Flip the clicked cell itself.  

**Supporting Evidence:**  
1. **Clicking H (g2, 1):**  
   - Original state: H=1, E=0, G=1.  
   - After click: H=0 (flip), E=1 (flip), G=0 (flip).  
   - Matches rule: flips itself, up (E), and left (G).  

2. **Clicking A (g2, 1):**  
   - Original state: A=1.  
   - After click: A=0 (flip).  
   - Matches rule: flips itself (no up/left neighbors).  

3. **Clicking A (g2, 0):**  
   - Original state: A=0.  
   - After click: A=1 (flip).  
   - Matches rule: flips itself.  

**Application Procedure:**  
- For a g2 cell, check its original value.  
- If **1**, flip itself, up, and left neighbors.  
- If **0**, flip itself.  

---

## Glyph g3
**Rule:**  
- **When clicked cell is 1:** Flip the clicked cell itself.  
- **When clicked cell is 0:** Flip the clicked cell itself.  

**Supporting Evidence:**  
1. **Clicking D (g3, 1):**  
   - Original state: D=1.  
   - After click: D=0 (flip).  
   - Matches rule: flips itself.  

**Unresolved Case:**  
- No evidence for g3 when clicked as 0. The rule assumes flipping itself regardless of value, but this is inferred from the single observed case.  

**Application Procedure:**  
- For a g3 cell, flip the clicked cell itself regardless of its original value.  

---

## Notes on Applicability and Uncertainty  
- **Boundary Conditions:**  
  - For edge cells (e.g., A, G, I), neighbors are clipped (e.g., A has no left/up neighbors). Rules still apply as per their definitions.  
  - For example, clicking A (g2, 1) flips itself only (no up/left neighbors).  

- **Unresolved Cases:**  
  - **g3 when clicked as 0:** No data exists in the trajectory. The rule assumes flipping itself, but this may not hold for other boards.  
  - **g1/g2 edge cases:** Rules are consistent with observed behavior, but further testing is needed for other configurations.  

This skill applies to the recorded trajectory and adheres to the environment's behavior as observed.
</trajectory_skill>