---
name: state-prediction-p10-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Delegates state transitions for glyph-clicked cells to a lower-level atomic operation, ensuring consistency across all glyph types.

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
3. **Delegate to the cell-flip-operation skill** for flipping and neighbor effects.  
4. **Apply neighbor effects** based on the glyph's rules via the delegated operation.  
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

# Glyph-Specific Rules (Delegated)

## Glyph g1  
[reuse skill: cell-flip-operation | when: glyph is g1 | provides: flip operation]  

## Glyph g2  
[reuse skill: cell-flip-operation | when: glyph is g2 | provides: flip operation]  

## Glyph g3  
[reuse skill: cell-flip-operation | when: glyph is g3 | provides: flip operation]  

## Unresolved Cases  
- **Neighbor Effects:** The trajectory does not show any changes to neighboring cells when a glyph is clicked. This suggests that the rule for all glyphs may only affect the clicked cell itself. However, the problem states that rules may involve neighbors, and this remains untested.  
- **Glyph-Specific Behavior:** While the observed data suggests all glyphs behave identically (flipping the cell), the problem implies distinct rules for each glyph. Further observations would be needed to confirm or refute this.  

## Application Procedure  
1. **Identify the clicked cell's glyph (g1, g2, or g3).**  
2. **Check the cell's original value (0 or 1).**  
3. **Flip the cell's value (0→1 or 1→0).**  
4. **Apply neighbor effects** based on the glyph's rules.  
5. **Update the board** using the original state before the click.
