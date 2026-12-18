---
name: state-prediction-p08-h19
description: |
  Skill for P08: Transition Rules for Glyphs g1, g2, and g3 with reused toggle operation
---

# Skill for P08: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules for g1, g2, and g3, using a shared toggle operation for cell value flipping.

## When to Use
- When resolving transitions for P08 grid with glyphs g1, g2, or g3
- After verifying the board state and clicked cell's glyph

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- The original value of the clicked cell (for conditional rules)

## Workflow
1. **Identify the clicked cell's glyph and value**  
   - [reuse skill: toggle-cell-value | when: cell value toggle | provides: 0↔1 flip]  
   - For **g3**: Check if the clicked cell was **0** (original value) to determine neighbor effects  
   - For **g2**: Directly apply the toggle with no neighbor changes  
   - For **g1**: Apply the toggle operation (unresolved rule requires additional observations)  

2. **Apply glyph-specific rules**  
   - **g3**: If original value was **0**, toggle the **right neighbor** (e.g., A→B, F→G, H→I)  
   - **g2**: No neighbor changes  
   - **g1**: Unresolved; may involve additional neighbor interactions  

3. **Simultaneously update the board**  
   - Apply all changes using the original board state  
   - Clip at boundaries and preserve unchanged cells  

## Verification
- Confirm the clicked cell's value has changed via the toggle operation  
- Validate neighbor changes for g3 when original value was 0  
- Ensure no unintended modifications for g2 or unresolved g1 rules  

## Constraints / Guardrails
- Only affects the clicked cell and specified neighbors  
- Respects board boundaries (no changes for out-of-bounds neighbors)  
- Requires explicit handling for g1's unresolved rule  
- Maintains atomicity by applying changes simultaneously  

## Output
- The updated board state with:  
  - Clicked cell value flipped (0↔1) via [reuse skill: toggle-cell-value]  
  - Conditional neighbor toggles for g3 (if original value was 0)  
  - No neighbor changes for g2  
  - Unresolved g1 behavior requiring further observations
