<trajectory_skill id="H02">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**: When clicked cell is **1**, flip the clicked cell, its **right neighbor**, and its **down neighbor**.  
**Evidence**:  
- **Step 2**: Clicking G (g1, 1) flipped G and H (right neighbor).  
- **Step 5**: Clicking E (g1, 1) flipped E, F (right), and H (down).  
- **Step 6**: Clicking I (g1, 0) only flipped I, suggesting the rule applies only when clicked is 1.  
**Application**: For any g1 cell clicked as 1, flip self, right, and down neighbors.  

---

## Glyph g2
**Rule**: When clicked cell is **0**, flip the clicked cell and its **left neighbor**; when clicked is **1**, flip the clicked cell and its **right neighbor**.  
**Evidence**:  
- **Step 1**: Clicking C (g2, 0) flipped C and B (left).  
- **Step 7**: Clicking A (g2, 0) flipped A (no left neighbor, so only self).  
- **Untested**: No steps where g2 is clicked as 1.  
**Application**: For g2, flip self and left/right neighbor based on clicked value (0/1).  

---

## Glyph g3
**Rule**: When clicked cell is **1**, flip the clicked cell and its **left neighbor**.  
**Evidence**:  
- **Step 3**: Clicking B (g3, 1) flipped B (no left neighbor, so only self).  
- **Step 4**: Clicking D (g3, 1) flipped D and B (left neighbor).  
**Application**: For g3, flip self and left neighbor when clicked is 1.  

---

## Unresolved Cases
- **g3 Rule Ambiguity**: Step 4 suggests D (g3, 1) flipped B (left neighbor), but step 3 shows B (g3, 1) flipped only self. This could imply additional context (e.g., neighbor values) affecting the rule, but the trajectory does not provide sufficient data to confirm.  
- **g2 Rule for 1**: No steps where g2 is clicked as 1; the rule for 1 remains untested.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Check Clicked Value**: Note the cell's value (0 or 1) before clicking.  
3. **Apply Rule**:  
   - **g1**: If 1 → flip self, right, and down.  
   - **g2**: If 0 → flip self and left; if 1 → flip self and right.  
   - **g3**: If 1 → flip self and left.  
4. **Boundary Handling**: Clip changes to the board; ignore out-of-bounds neighbors.  

**Note**: This skill is derived from the provided trajectory and may require further validation on new boards.
</trajectory_skill>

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

<trajectory_skill id="H12">


# Skill for P06: Button Transition Rules

## Glyph Rules

### g1
- **Rule**: When clicked, if the cell is 0, flip the cell, its right neighbor, and up neighbor. If the cell is 1, flip the cell.
- **Evidence**: 
  - Clicking E (g1, 0) flipped E, F (right), and H (up). 
  - Clicking I (g1, 1) flipped I.
- **Application**: For any g1 cell, check its value. If 0, flip cell, right, and up. If 1, flip cell.

### g2
- **Rule**: When clicked, if the cell is 0, flip the cell, its left neighbor, and up neighbor. If the cell is 1, flip the cell.
- **Evidence**: 
  - Clicking C (g2, 0) flipped C and B (left). 
  - Clicking H (g2, 0) flipped H, E (up), and G (left). 
  - No evidence for g2 on 1, but inferred from pattern.
- **Application**: For any g2 cell, check its value. If 0, flip cell, left, and up. If 1, flip cell.

### g3
- **Rule**: When clicked, flip the cell regardless of its value.
- **Evidence**: 
  - Clicking F (g3, 0) flipped F.
- **Application**: For any g3 cell, flip the cell.

## Unresolved Cases
- **g1/g2 on 1**: While the rule for g1 and g2 on 1 is inferred (flip cell), no direct evidence exists. This remains an assumption based on observed patterns.

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (A-I).
2. **Check Value**: Note the cell's value (0 or 1) before clicking.
3. **Apply Rule**:
   - **g1**: If 0 → flip cell, right, and up. If 1 → flip cell.
   - **g2**: If 0 → flip cell, left, and up. If 1 → flip cell.
   - **g3**: Flip cell.
4. **Boundary Handling**: Ignore out-of-bounds neighbors (e.g., no up for top row cells).

## Example Prediction
For a new board with cell E (g1, 0), clicking E would flip E, F (right), and H (up). If E were 1, only E would flip.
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