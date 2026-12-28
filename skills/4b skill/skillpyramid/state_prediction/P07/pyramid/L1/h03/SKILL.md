---
name: state-prediction-p07-h03
description: |
  State-transition rules for glyphs g1, g2, and g3 with shared base-cell-flip reuse.
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define consistent toggling behavior for glyphs g1, g2, and g3, leveraging a shared base operation for core cell flipping.

## When to Use  
When applying state transitions for glyphs g1, g2, or g3, and the core flipping behavior is required.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph.  
2. [reuse skill: base-cell-flip | when: glyph is clicked | provides: cell flip with no neighbor effects]  
3. For g1 and g2: Neighbors remain unchanged.  
4. For g3: No applicable rules determined; further observations required.  

## Verification  
- Confirm the clicked cell's state flips (0 ↔ 1) for g1 and g2.  
- Ensure no neighbor modifications for g1 and g2.  
- Note unresolved cases for g3.  

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- Neighbors are unaffected for g1 and g2.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1) for g1 and g2, with no neighbor changes.  
No rules determined for g3; further data required.

### **g1**
- **Rule**: Clicking a `g1` cell **flips its state** (0 → 1 or 1 → 0). **Neighbors are unchanged**.
- [reuse skill: base-cell-flip | when: g1 is clicked | provides: cell flip with no neighbor effects]

### **g2**
- **Rule**: Clicking a `g2` cell **flips its state** (0 → 1 or 1 → 0). **Neighbors are unchanged**.
- [reuse skill: base-cell-flip | when: g2 is clicked | provides: cell flip with no neighbor effects]

### **g3**
- **Rule**: **No applicable rules** can be inferred from the given data.  
- [reuse skill: base-cell-flip | when: g3 is clicked | provides: cell flip with no neighbor effects]  
- **Note**: Further observations or steps involving `g3` are required to determine its behavior.
