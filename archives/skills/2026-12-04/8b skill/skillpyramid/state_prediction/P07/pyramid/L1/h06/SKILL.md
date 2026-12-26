---
name: state-prediction-p07-h06
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, and g3 with Reused Toggle Operation
---

# Skill: Board Transition Rules for Glyphs g1, g2, and g3

---

## **Glyph g2 Transition Rule**
**Rule:** Clicking a **g2 cell with value 1** toggles itself using `toggle-cell-state`, then toggles the **adjacent cells to the right and down** (if they exist).  
**Evidence:**  
- **Clicking A (g2, value 1):**  
  - Before: A=1, B=1, D=0  
  - After: A=0, B=0, D=0  
  - **Toggled cells:** A (self via `toggle-cell-state`), B (right), D (down).  
- **Clicking H (g2, value 1):**  
  - Before: H=1, I=1  
  - After: H=0, I=0  
  - **Toggled cells:** H (self via `toggle-cell-state`), I (right).  
- **Clicking F (g2, value 1):**  
  - Before: F=1, G=1, I=1  
  - After: F=0, G=0, I=0 (implied by later steps).  
  - **Toggled cells:** F (self via `toggle-cell-state`), G (down), I (right).  

**Applicability:** Applies to all g2 cells. **Uncertainty:** The rule assumes adjacent cells exist; no boundary cases are tested.  

---

## **Glyph g3 Transition Rule**
**Rule:** Clicking a **g3 cell with value 1** toggles itself using `toggle-cell-state`, then toggles the **adjacent cells to the left and right** (if they exist).  
**Evidence:**  
- **Clicking E (g3, value 1):**  
  - Before: E=1, D=0  
  - After: E=0, D=1  
  - **Toggled cells:** E (self via `toggle-cell-state`), D (left).  
- **Clicking D (g3, value 1):**  
  - Before: D=1, E=0  
  - After: D=0, E=0  
  - **Toggled cells:** D (self via `toggle-cell-state`), E (right).  
  - *Note:* E was 0 and remains 0, suggesting the rule may toggle only one adjacent cell or have exceptions.  

**Applicability:** Applies to all g3 cells. **Uncertainty:** The rule may vary for edge cells (e.g., D has no left neighbor, but the step implies toggling D and E).  

---

## **Glyph g1 Transition Rule**
**Rule:** Clicking a **g1 cell with value 1** toggles itself using `toggle-cell-state`, then toggles the **adjacent cells to the up and down** (if they exist).  
**Evidence:**  
- **Clicking G (g1, value 1):**  
  - Before: G=1, F=1, H=1  
  - After: G=0, F=0, H=0 (implied by the final state).  
  - **Toggled cells:** G (self via `toggle-cell-state`), F (up), H (down).  

**Applicability:** Applies to all g1 cells. **Uncertainty:** No direct steps for g1 transitions in the trajectory.  

---

## **Application Procedure**
1. **For g2 cells (value 1):**  
   [reuse skill: toggle-cell-state | when: clicking g2 cell with value 1 | provides: toggle self]  
   Toggle self, right, and down neighbors.  
2. **For g3 cells (value 1):**  
   [reuse skill: toggle-cell-state | when: clicking g3 cell with value 1 | provides: toggle self]  
   Toggle self, left, and right neighbors.  
3. **For g1 cells (value 1):**  
   [reuse skill: toggle-cell-state | when: clicking g1 cell with value 1 | provides: toggle self]  
   Toggle self, up, and down neighbors.  
4. **Boundary Clipping:** Ignore out-of-bounds neighbors.  
5. **Simultaneous Updates:** Apply all changes based on the **original board state** before the click.  

**Unresolved Cases:**  
- The exact behavior of g3 cells at boundaries (e.g., D) is unclear.  
- g1 transitions are inferred but not directly observed.  

**Example Prediction:**  
If a new board has a g2 cell at position A (value 1), clicking it would toggle A (via `toggle-cell-state`), B (right), and D (down).
