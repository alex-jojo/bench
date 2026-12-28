---
name: state-prediction-p10-h04
description: |
  Skill Output
---

### Skill Output

**Transition Rules for Glyphs g1, g2, and g3**  
Each glyph (g1, g2, g3) follows the same rule: **clicking a cell flips its value (0→1, 1→0), and no neighbors are changed**. This rule applies regardless of the glyph type or the cell's original value.  

---

**Supporting Evidence**  
1. **Clicking A (g3):**  
   - Initial value: 1 → Flips to 0. Neighbors (B, D) remain 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

2. **Clicking G (g2):**  
   - Initial value: 0 → Flips to 1. Neighbors (F, H) remain 0 and 1.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

3. **Clicking D (g1):**  
   - Initial value: 0 → Flips to 1. Neighbors (C, E) remain 0 and 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

4. **Clicking B (g1):**  
   - Initial value: 0 → Flips to 1. Neighbors (A, C) remain 0 and 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

5. **Clicking C (g3):**  
   - Initial value: 0 → Flips to 1. Neighbors (B, D) remain 1 and 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

**Unresolved Cases**  
- The rule assumes no neighbor changes, but the problem states that "even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1." However, in the observed trajectory, this does not occur.  
- The rule is derived from the provided trajectory, but no other trajectories are available to confirm its universality.  

**Application Procedure**  
1. **Click a cell:**  
   - Flip its value (0→1, 1→0).  
   - Leave all neighbors unchanged.  
2. **Repeat for other cells:**  
   - Apply the same rule independently of glyph type or board state.  

**Terminal Reward**  
- A recorded attempt earns **1** if the final board matches the goal, **0** otherwise. The trajectory’s final state ("011100101") does not match the goal ("010101101"), resulting in a reward of 0.  

**Uncertainty**  
- The rule is based on a single trajectory. Other scenarios (e.g., edge cases or different board configurations) may require further testing.

# Cell Flip Operation  

## Purpose  
Flips the value of a clicked cell (0↔1) and applies neighbor effects according to the glyph's rules.  

## When to Use  
- When a cell is clicked and its glyph determines the flip behavior.  
- When neighbor effects are defined by the glyph's specific rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Flip the cell's value** (0→1 or 1→0).  
4. **Apply neighbor effects** based on the glyph's rules:  
   - For **g1**: No neighbors are affected.  
   - For **g2**: No neighbors are affected.  
   - For **g3**: Flip left and down neighbors if their original value is 0.  
5. **Update the board** using the original state before the click.  

## Verification  
- Confirm the cell's value has flipped (0↔1).  
- Verify neighbor changes match the glyph's defined rules.  

## Constraints / Guardrails  
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).  
- Clip at board boundaries; ignore out-of-bounds neighbors.  
- Use the original board state for all calculations.  

## Output  
- The clicked cell's value flipped (0↔1).  
- Neighbor values updated according to the glyph's rules.

[reuse skill: cell-flip-operation | when: clicking a cell | provides: flipping and neighbor effects]
