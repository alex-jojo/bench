---
name: state-prediction-p12-h14
description: |
  Skill Output
---

### Skill Output

The observed trajectory provides evidence for the transition rules of glyphs **g1** and **g3**, but no clicks on **g2** are recorded, so its rule remains unresolved. Here are the supported rules:

---

#### **Glyph g1**
- **Rule**: Clicking a **g1** cell **toggles its state** (0 becomes 1, 1 becomes 0).  
- **Evidence**:  
  - Step 3: Clicking **F** (g1, value 1) → becomes 0 (toggle).  
  - Step 4: Clicking **I** (g1, value 1) → becomes 0 (toggle).  
  - Step 5: Clicking **C** (g3, not g1) → no evidence for g1 here.  
- **Application**: Clicking a g1 cell always flips its value. No neighbors are affected.  

---

#### **Glyph g3**
- **Rule**: Clicking a **g3** cell **toggles its state** (0 becomes 1, 1 becomes 0).  
- **Evidence**:  
  - Step 1: Clicking **G** (g3, value 1) → becomes 0 (toggle).  
  - Step 2: Clicking **H** (g3, value 1) → becomes 0 (toggle).  
  - Step 5: Clicking **C** (g3, value 1) → becomes 0 (toggle).  
- **Application**: Clicking a g3 cell always flips its value. No neighbors are affected.  

---

#### **Glyph g2**
- **Rule**: **Unresolved**.  
- **Evidence**: No clicks on **g2** cells are recorded in the trajectory.  
- **Application**: No observations to infer the rule. The environment may have a rule for g2, but it is not determined by the given data.  

---

### Unresolved Cases
- The rule for **g2** remains unknown due to lack of observed clicks.  
- The trajectory does not include any clicks on g2 cells, so no conclusions can be drawn about its behavior.  

### Summary
- **g1** and **g3** follow a toggle rule: clicking them flips their state.  
- **g2** has no observed behavior and cannot be inferred from the given data.  
- The rules apply independently of the goal or remaining clicks.

# Cell-Flip Base Operation

## Purpose
Universal capability to flip the clicked cell's state (0 ↔ 1) as a base operation across all glyphs.

## When to Use
- When a cell is clicked and needs its state toggled.
- As a foundational operation for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: cell clicked | provides: flipped clicked cell]
3. Apply glyph-specific neighbor rules independently.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.

## Constraints / Guardrails
- This base operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
