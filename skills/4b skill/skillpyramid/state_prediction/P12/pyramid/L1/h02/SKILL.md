---
name: state-prediction-p12-h02
description: |
  Skill Output
---

### Skill Output  

#### **Glyph g1**  
**Rule:**  
When a cell with glyph `g1` is clicked:  
- [reuse skill: cell-flip-base | when: clicked cell is g1 | provides: flipped clicked cell]  
- The **right neighbor** flips if its original value was `0` **and** the clicked cell's original value was `1`.  

**Evidence:**  
- **Step 3:** Clicking `B` (g1, original 1) caused `B` to flip to 0 and `C` (right neighbor, original 0) to flip to 1.  
- **Step 4:** Clicking `F` (g1, original 0) caused `F` to flip to 1, with no changes to neighbors (E, G, I).  

**Applicability:**  
- Applies to cells with glyph `g1`.  
- Neighbors are determined by the stencil (e.g., right neighbor for `B`, right neighbor for `F`).  

---

#### **Glyph g2**  
**Rule:**  
When a cell with glyph `g2` is clicked:  
- [reuse skill: cell-flip-base | when: clicked cell is g2 | provides: flipped clicked cell]  
- The **up neighbor** flips if its original value was `1` **and** the clicked cell's original value was `1`.  

**Evidence:**  
- **Step 1:** Clicking `D` (g2, original 1) caused `D` to flip to 0 and `A` (up neighbor, original 1) to flip to 0.  
- **Step 2:** Clicking `A` (g2, original 0) caused `A` to flip to 1, with no changes to neighbors (`B` and `D`).  

**Applicability:**  
- Applies to cells with glyph `g2`.  
- Neighbors are determined by the stencil (e.g., up neighbor for `D`, up neighbor for `A`).  

---

#### **Glyph g3**  
**Rule:**  
**Not determined from the given trajectory.**  
- No clicks on cells with glyph `g3` occurred in the observed steps.  
- Initial state of `C`, `G`, and `H` (g3) is `0`, `1`, and `0`, respectively, but no changes were recorded during the trajectory.  

**Applicability:**  
- Requires further observations to infer rules.  

---

### **Summary**  
- **g1** and **g2** have inferred rules based on observed transitions.  
- **g3** remains unresolved due to lack of data in the provided trajectory.  
- Rules apply independently of the goal, and changes are applied simultaneously using the original board state.  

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
