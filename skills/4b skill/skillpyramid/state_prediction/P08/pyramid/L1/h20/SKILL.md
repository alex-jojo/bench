---
name: state-prediction-p08-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with Reuse of Cell Flip Atomic Operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Defines state transition rules for glyphs g1, g2, and g3, leveraging a reusable atomic operation for cell flips.

## When to Use  
- When applying state transitions for cells with glyphs g1, g2, or g3.  
- When the goal requires toggling a single cell's state independently.  

## Inputs / Expected Context  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  

## Workflow  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **[reuse skill: cell-flip-atomic | when: clicked cell is g1/g2/g3 | provides: flip operation]**
4. **Apply neighbor rules based on (clicked, neighbor) pairs** (clipped at boundaries, no chained clicks).  

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0) via the atomic operation.  
- Ensure neighbor rules are applied correctly based on original states.  

## Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- Neighbor rules are applied using original states, not modified ones.  

## Output  
- The clicked cell's value is flipped (0↔1) via the atomic operation.  
- Neighbor rules are applied based on original states, with no chained clicks.  

### **Supported Evidence and Unresolved Cases**  
- **Confirmed Rules**:  
  - **g1 and g2** have consistent flip behavior and neighbor rules based on observed transitions.  
  - **g3** has partial evidence for neighbor rules, as no cases with (clicked=1) or (neighbor=1) were observed.  

- **Unresolved Cases**:  
  - For **g3**, the behavior when the clicked cell is 1 or when neighbors are 1 remains uncertain.  
  - For **g1 and g2**, the (1,1) neighbor rule is inferred but not directly observed.  

- **Terminal Reward**:  
  - The terminal reward of **1** is achieved by matching the goal state **100101111**, aligning with inferred rules for g1 and g2.
