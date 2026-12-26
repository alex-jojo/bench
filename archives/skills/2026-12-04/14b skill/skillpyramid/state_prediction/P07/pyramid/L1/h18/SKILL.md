---
name: state-prediction-p07-h18
description: |
  Provisional Skill for Instance P07 with Reuse
---

### Provisional Skill for Instance P07

#### Glyph g1
**Rule:** Clicking a cell with glyph `g1` toggles its value (0 → 1 or 1 → 0).  
**Evidence:**  
- **Trajectory H18, Steps 1, 2, 3, 4, 5, 7:**  
  - Clicking `C` (g1) when it was 0 (Step 1) changed it to 1.  
  - Clicking `C` (g1) when it was 1 (Step 3) changed it to 0.  
  - Clicking `G` (g1) when it was 0 (Step 4) changed it to 1.  
  - Clicking `I` (g1) when it was 1 (Step 2) changed it to 0, and when it was 0 (Step 7) changed it to 1.  
- **Observation:** All changes involved only the clicked cell, with no evidence of neighboring cells being affected.  

**Application:** [reuse skill: cell-self-toggle | when: clicking a g1 cell | provides: toggle self]

---

#### Glyph g2
**Rule:** Clicking a cell with glyph `g2` toggles its value (0 → 1 or 1 → 0).  
**Evidence:**  
- **Trajectory H18, Step 6:**  
  - Clicking `F` (g2) when it was 0 changed it to 1.  
- **Observation:** Only the clicked cell changed. No neighboring cells were affected.  

**Application:** [reuse skill: cell-self-toggle | when: clicking a g2 cell | provides: toggle self]

---

#### Glyph g3
**Rule:** No evidence from the trajectory to determine the behavior of glyph `g3`.  
**Observation:**  
- **Trajectory H18:** None of the steps involved clicking a button with glyph `g3` (buttons B, D, E).  
- **Unresolved Cases:** The transition rules for `g3` remain untested. Alternative explanations (e.g., toggling, flipping neighbors, or no change) cannot be ruled out.  

**Application:** Insufficient data to define a rule. Further observations are required.  

---

### Summary
- **g1 and g2:** Clicking toggles the clicked cell’s value via delegated [reuse skill: cell-self-toggle].  
- **g3:** No observed behavior; rules are unknown.  
- **Note:** The observed behavior for g1 and g2 aligns with toggling the cell itself. The possibility of neighbor effects is untested in this trajectory.

## Inputs / Expected Context
- The current value of the clicked cell (0 or 1)
- Confirmation that neighbor cells should remain unchanged

## Workflow
1. Check the value of the clicked cell before the click.
2. [reuse skill: cell-self-toggle | when: clicking a g1 or g2 cell | provides: toggle self]
3. Use the original board state for simultaneous updates.

## Verification
Confirm that only the clicked cell's value has changed, and all other cells remain in their pre-click state.

## Constraints / Guardrails
- Does not affect neighboring cells
- Relies on [reuse skill: cell-self-toggle] for core toggling logic
- Assumes glyph-specific rules are handled by higher-level skills
- Requires explicit delegation from skills that handle glyph-specific rules

## Output
The clicked cell's value is flipped (0↔1), with all other cells unchanged.
