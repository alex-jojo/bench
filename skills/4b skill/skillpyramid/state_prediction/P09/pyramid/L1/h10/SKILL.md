---
name: state-prediction-p09-h10
description: |
  Skill Output with reuse of base cell flip operation
---

# State Prediction for P09 H10  

## Purpose  
Applies glyph-specific neighbor rules by reusing the foundational cell-flip operation for state transitions.  

## When to Use  
- When resolving state transitions for glyph g1, g2, or g3 based on clicked cell value.  
- As a specialized skill leveraging the base cell-flip capability for neighbor updates.  

## Inputs / Expected Context  
- A clicked cell with glyph g1, g2, or g3.  
- The cell's original value (0 or 1) before the click.  
- Neighbor states from the original board configuration.  

## Workflow  
1. **Identify glyph** of the clicked cell (g1, g2, or g3).  
2. **Check clicked cell's original state** (0 or 1).  
3. **Apply glyph-specific rule**:  
   - **For g1**:  
     - If clicked cell is 1: [reuse skill: cell-flip-base | when: clicked cell is 1 | provides: flip cell value]. Neighbors updated as per their original state (1→0, 0→0).  
     - If clicked cell is 0: [reuse skill: cell-flip-base | when: clicked cell is 0 | provides: flip cell value]. Neighbors updated as per their original state (0→1, 1→0).  
   - **For g2**:  
     - If clicked cell is 0: [reuse skill: cell-flip-base | when: clicked cell is 0 | provides: flip cell value]. Neighbors updated as per their original state (0→1, 1→0).  
     - If clicked cell is 1: [reuse skill: cell-flip-base | when: clicked cell is 1 | provides: flip cell value]. Neighbors updated as per their original state (0→0, 1→0).  
   - **For g3**:  
     - If clicked cell is 0: [reuse skill: cell-flip-base | when: clicked cell is 0 | provides: flip cell value]. Neighbors updated as per their original state (0→1, 1→0).  
     - If clicked cell is 1: [reuse skill: cell-flip-base | when: clicked cell is 1 | provides: flip cell value]. Neighbors updated as per their original state (0→0, 1→0).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and **ignore non-adjacent cells**.  

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0).  
- Verify neighbors update according to their original state and the clicked cell's value.  
- Ensure no chained clicks or unintended modifications occur.  

## Constraints / Guardrails  
- Reuse of cell-flip-base assumes no neighbor modifications beyond its defined behavior.  
- Applies only to glyphs g1, g2, and g3 as specified.  
- Assumes valid board boundaries and non-out-of-range neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with neighbors updated based on their original state and the clicked cell's value.
