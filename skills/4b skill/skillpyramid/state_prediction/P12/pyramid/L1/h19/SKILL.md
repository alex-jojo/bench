---
name: state-prediction-p12-h19
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1 (glyph "g1")**  
- **When clicked is 1**:  
  - Flips the **clicked cell** and the **down neighbor**.  
  - Example: Clicking F (1) flips F and I (down neighbor).  
- **When clicked is 0**:  
  - Flips the **clicked cell** and the **right neighbor**.  
  - Example: Clicking F (0) flips F and G (right neighbor).  

**g2 (glyph "g2")**  
- **When clicked is 1**:  
  - Flips the **clicked cell** and the **left neighbor**.  
  - Example: Clicking E (1) flips E and D (left neighbor).  
- **When clicked is 0**:  
  - Flips the **clicked cell** and the **up neighbor**.  
  - Example: Clicking D (0) flips D and A (up neighbor).  

**g3 (glyph "g3")**  
- **When clicked is 1**:  
  - Flips the **clicked cell** and the **down neighbor**.  
  - Example: Clicking G (1) flips G and I (down neighbor).  
- **When clicked is 0**:  
  - Flips the **clicked cell** and the **right neighbor**.  
  - Example: Clicking H (0) flips H and I (right neighbor).  

---

#### **Application Procedure**

1. **Identify the clicked cell's glyph** (g1, g2, or g3) and its current state (0 or 1).  
2. [reuse skill: cell-flip-base | when: clicked cell's glyph and state | provides: flipped clicked cell]  
3. **Determine the affected neighbors** based on the cell's position:  
   - **Up**: Row above.  
   - **Down**: Row below.  
   - **Left**: Column to the left.  
   - **Right**: Column to the right.  
4. **Apply the rule** based on the glyph and the clicked cell's state:  
   - **g1**:  
     - If clicked is 1 → flip clicked and down neighbor.  
     - If clicked is 0 → flip clicked and right neighbor.  
   - **g2**:  
     - If clicked is 1 → flip clicked and left neighbor.  
     - If clicked is 0 → flip clicked and up neighbor.  
   - **g3**:  
     - If clicked is 1 → flip clicked and down neighbor.  
     - If clicked is 0 → flip clicked and right neighbor.  
5. **Update the board** simultaneously using the original state of all cells.  
6. **Clip at boundaries**: If a neighbor is out of bounds, it remains unchanged.  

---

#### **Supported Rules and Uncertainties**  
- **g1**: Confirmed by step 3 (clicking F, 1 → flips F and I).  
- **g2**: Confirmed by steps 1, 2, and 4 (clicking E, D, and D again).  
- **g3**: Confirmed by step 5 (clicking G, 1 → flips G and I).  

**Unresolved Cases**:  
- The rule for g3 when clicked is 0 (e.g., clicking H, 0) is not fully tested in the provided trajectory.  
- The exact behavior of g2 when clicked is 1 and the left neighbor is out of bounds (e.g., clicking A, 1) is not observed.  

This skill applies to the given instance and is derived from the observed trajectory.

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
2. [reuse skill: cell-flip-base | when: clicked cell is g1 or g2 | provides: flipped clicked cell]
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
