---
name: state-prediction-p10-h02
description: |
  Skill for Instance P10 with reused toggle operation
---

# Skill for Instance P10

## Purpose
Applies glyph-specific transition rules using a reusable toggle operation for clicked cells. Handles g1, g2, and g3 glyphs with distinct interaction patterns.

## When to Use
- When predicting state transitions for Instance P10
- When applying glyph-specific rules with a shared toggle operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's value (0 or 1) before the click
- The board state for simultaneous updates
- Neighbor positions for boundary-checked interactions

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (e.g., g1, g2, g3).  
2. **Check Value**: Note the clicked cell’s value before the click.  
3. **Apply Rule**:  
   - **g1/g3**: [reuse skill: toggle-clicked-cell | when: glyph is g1/g3 | provides: toggle]  
   - **g2**:  
     - If value is **1**:  
       - [reuse skill: toggle-clicked-cell | when: g2 value 1 | provides: toggle]  
       - Flip right neighbor using neighbor_table_00_01_10_11  
     - If value is **0**:  
       - [reuse skill: toggle-clicked-cell | when: g2 value 0 | provides: toggle]  
4. **Simultaneous Updates**: Compute all changes based on the original board state (no chaining).  

## Verification
- Confirm the clicked cell's value has been toggled as expected  
- Verify neighbor modifications align with neighbor_table_00_01_10_11 for g2  
- Ensure no unintended changes to non-target cells  

## Constraints / Guardrails
- Only affects the clicked cell and explicitly defined neighbors  
- Clips at board boundaries for out-of-range neighbors  
- Does not trigger chained updates or neighbor-dependent rules  
- Preserves original board state for simultaneous updates  

## Output
The updated board state after applying glyph-specific transition rules with the shared toggle operation
