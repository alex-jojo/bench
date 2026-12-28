---
name: state-prediction-p10-h06
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1 (Rule: Flip the clicked cell, no neighbors affected)**
- **Applies to**: Clicking a cell with glyph `g1`.
- **Effect**: The clicked cell flips (0→1 or 1→0). No neighbors are changed.
- **Supporting Evidence**:
  - **Step 2**: Clicking `B` (g1) changes from 0→1, neighbors remain unchanged.
  - **Step 5**: Clicking `E` (g2) changes from 0→1, neighbors remain unchanged.
  - **Final Step**: Clicking `D` (g1) changes from 0→1, neighbors remain unchanged.
- **Uncertainty**: No evidence of neighbor interactions for g1.

#### **Glyph g2 (Rule: Flip the clicked cell, no neighbors affected)**
- **Applies to**: Clicking a cell with glyph `g2`.
- **Effect**: The clicked cell flips (0→1 or 1→0). No neighbors are changed.
- **Supporting Evidence**:
  - **Step 1**: Clicking `F` (g2) changes from 1→0, neighbors remain unchanged.
  - **Step 5**: Clicking `E` (g2) changes from 0→1, neighbors remain unchanged.
- **Uncertainty**: No evidence of neighbor interactions for g2.

#### **Glyph g3 (Rule: Flip the clicked cell, neighbors flip if they are 1)**
- **Applies to**: Clicking a cell with glyph `g3`.
- **Effect**: The clicked cell flips (0→1 or 1→0). Neighbors are flipped if they are 1.
- **Supporting Evidence**:
  - **Step 4**: Clicking `C` (g3) changes from 1→0, neighbors `B` (1→0) and `D` (0→0) are flipped.
  - **Step 3**: Clicking `A` (g3) changes from 1→0, but neighbors `B` and `D` remain unchanged (contradiction).
- **Uncertainty**: Inconsistent behavior in step 3. The rule may vary based on context or neighbor values.

### **Application Procedure**
1. **For g1/g2**:
   - Click the cell. Flip its value (0↔1). No neighbors are modified.
2. **For g3**:
   - Click the cell. Flip its value (0↔1). If any neighbor is 1, it becomes 0. If a neighbor is 0, it remains 0.

### **Unresolved Cases**
- **g3**: The rule for g3 is inconsistent in step 3, where neighbors remain unchanged despite the cell being flipped. This may indicate a boundary condition or an untested scenario. Further evidence is needed to confirm the rule.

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
[reuse skill: cell-flip-operation | when: glyph is g1, g2, or g3 | provides: cell flip operation with neighbor effects based on glyph]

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
