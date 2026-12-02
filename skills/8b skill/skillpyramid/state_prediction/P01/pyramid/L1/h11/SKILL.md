---
name: state-prediction-p01-h11
description: |
  Skill Output with reused cell-toggle-rule
---

### Skill Output

#### Glyph g1: Transition Rule  
**Rule:** Clicking a g1 cell toggles its value.  
**Evidence:**  
- In the initial state, H (g1) is 0. Clicking H in the final step (terminal state) changes it to 1.  
- A (g1) is 0 in the initial state and remains 0 in the terminal state, but no clicks on A are recorded.  
**Applicability:** Applies to all g1 cells regardless of their value before the click.  
**Unresolved:** No evidence of neighbor effects for g1.  

#### Glyph g2: Transition Rule  
**Rule:** Clicking a g2 cell toggles its value.  
**Evidence:**  
- E (g2) is 1 in the initial state and becomes 0 after being clicked.  
- F (g2) is 1 in the initial state and becomes 0 after being clicked.  
- G (g2) is 1 in the initial state and becomes 0 after being clicked.  
**Applicability:** Applies to all g2 cells regardless of their value before the click.  
**Unresolved:** No evidence of neighbor effects for g2.  

#### Glyph g3: Transition Rule  
**Rule:** Clicking a g3 cell toggles its value.  
**Evidence:**  
- D (g3) is 0 in the initial state and becomes 1 after being clicked.  
- C (g3) is 1 in the initial state and becomes 0 after being clicked.  
- C (g3) is 0 in the second step and becomes 1 after being clicked.  
**Applicability:** Applies to all g3 cells regardless of their value before the click.  
**Unresolved:** No evidence of neighbor effects for g3.  

#### Application Procedure  
1. For any board in the same instance:  
   - Clicking a cell with glyph g1 toggles its value.  
   - Clicking a cell with glyph g2 toggles its value.  
   - Clicking a cell with glyph g3 toggles its value.  
2. Changes are applied simultaneously using the original board state.  
3. Neighboring cells are unaffected in the observed trajectory, but this may vary in other boards.  

#### Unresolved Cases  
- **Neighbor Effects:** The rules described focus only on self-toggling. The problem statement implies neighboring cells may be affected, but no such changes are observed in the provided trajectory.  
- **Boundary Conditions:** The rules do not account for edge cases (e.g., corner cells), though the problem specifies clipping at board boundaries.  

[reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggle value without neighbor effects]

## Purpose
Toggle the clicked cell's state (0 ↔ 1) based on its glyph type, delegating value inversion to a shared atomic operation with no neighbor effects.

## When to Use
When a cell is clicked and its value needs to be inverted (0 → 1 or 1 → 0) based on its glyph type, with no neighbor adjustments.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current state (0 or 1)

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **[reuse skill: cell-toggle-rule | when: glyph is identified | provides: toggle cell value]**  
3. **Apply the toggle** as defined by the shared rule, which handles value inversion without neighbor adjustments.  

## Verification
Confirm the clicked cell's value has flipped (0 → 1 or 1 → 0) while all other cells remain the same.

## Constraints / Guardrails
- **No neighbor effects**: This rule assumes no interactions with adjacent cells based on the provided evidence.  
- **State independence**: The toggle applies regardless of the cell's initial value (0 or 1).  
- **Boundary behavior**: No edge case handling is included, as the trajectory does not cover boundary interactions.  

## Output
The clicked cell's value is inverted (0 ↔ 1), and all other cells remain unchanged.
