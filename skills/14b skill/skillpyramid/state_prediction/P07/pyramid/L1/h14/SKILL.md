---
name: state-prediction-p07-h14
description: |
  Provisional Skill for Instance P07
---

# Provisional Skill for Instance P07

## Purpose
Apply glyph-specific toggle rules for Instance P07, reusing a shared self-toggle operation for g1 and g2.

## When to Use
When executing a click on a cell in Instance P07's 3x3 grid, following glyph-specific rules for g1, g2, and g3.

## Inputs / Expected Context
- Current board state (cells A-I with values 0/1)
- Clicked cell's glyph (g1, g2, or g3)
- Clicked cell's value (0 or 1)

## Workflow
### Glyph g1
**Observations:**  
- Clicking **I** (g1) when it was **0** toggled it to **1** (Trajectory H14, step 2). No other cells changed.

**Rule:**  
- Clicking a **g1** cell toggles **only itself** when it is **0**. This behavior is delegated to [reuse skill: cell-self-toggle | when: cell is 0 | provides: self-toggle]. No evidence of neighbor changes. This is the only observed interaction for g1.

**Uncertainty:**  
- No data on clicking g1 when the cell is **1**. Cannot confirm if the rule applies to 1s or if it has a different effect.

---

### Glyph g2
**Observations:**  
- Clicking **F** (g2) when it was **0** toggled it to **1** (Trajectory H14, step 1). No other cells changed.

**Rule:**  
- Clicking a **g2** cell toggles **only itself** when it is **0**. This behavior is delegated to [reuse skill: cell-self-toggle | when: cell is 0 | provides: self-toggle]. No evidence of neighbor changes. This is the only observed interaction for g2.

**Uncertainty:**  
- No data on clicking g2 when the cell is **1**. Cannot confirm if the rule applies to 1s or if it has a different effect.

---

### Glyph g3
**Observations:**  
1. Clicking **E** (g3) when it was **0** toggled **E**, **D** (left), and **H** (down) (Trajectory H14, step 3).  
2. Clicking **E** (g3) again when it was **1** toggled only **E** (Trajectory H14, step 4).  
3. Clicking **B** (g3) when it was **1** toggled **B**, **A** (left), and **D** (down-left) (Trajectory H14, step 5).

**Rule:**  
- Clicking a **g3** cell toggles **itself** and its **left and down neighbors** if the cell is **0**.  
- Clicking a **g3** cell toggles **itself** and its **left and down-left neighbors** if the cell is **1**. This pattern is inferred from the observed transitions but not confirmed due to limited data.

**Uncertainty:**  
- The rule for **g3** depends on the cell's state (0 or 1) and the direction of neighbor toggles. The exact boundary behavior (e.g., for edge cells) is untested. Only two distinct interactions are observed, and further data would be needed to confirm consistency.

---

### Application Procedure
- **For g1**: Click a **g1** cell when it is **0** to toggle it to **1** using [reuse skill: cell-self-toggle | when: cell is 0 | provides: self-toggle].  
- **For g2**: Click a **g2** cell when it is **0** to toggle it to **1** using [reuse skill: cell-self-toggle | when: cell is 0 | provides: self-toggle].  
- **For g3**:  
  - If the cell is **0**, toggle it and its **left** and **down** neighbors.  
  - If the cell is **1**, toggle it and its **left** and **down-left** neighbors.  
  - Apply changes **simultaneously** using the original board state before the click. Clip at board boundaries (e.g., do not toggle non-existent cells).

**Note:** These rules are based on observed transitions and may not account for all edge cases or interactions. Further testing is required to confirm the full behavior of g3.

## Verification
Confirm that:  
- For g1 and g2, only the clicked cell's value has changed, and all other cells remain in their pre-click state.  
- For g3, the correct set of cells (including neighbors) are toggled based on the cell's state, using the original board state for simultaneous updates.

## Constraints / Guardrails
- g1 and g2 rules only apply when the cell is **0** (delegated to cell-self-toggle).  
- g3 rules depend on the cell's state and involve neighbor toggles, which are not handled by the reused skill.  
- Requires explicit delegation from higher-level skills that handle glyph-specific rules.
