---
name: state-prediction-p01-h13
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Evidence**:  
- Clicking A (g1, 0 → 1) flipped only A.  
- Clicking I (g1, 1 → 0) flipped only I.  
- Clicking H (g1, 0 → 1) flipped only H.  

**Rule**:  
When a g1 button is clicked, **flip the clicked cell** (0 ↔ 1). **No neighbors are affected**.  

**Application**:  
- For any g1 cell, clicking it toggles its value.  
- Example: If a g1 cell is 0, it becomes 1. If it is 1, it becomes 0.  

#### Glyph g2
**Evidence**:  
- Clicking E (g2, 0 → 1) flipped only E.  

**Rule**:  
When a g2 button is clicked, **flip the clicked cell** (0 ↔ 1). **No neighbors are affected**.  

**Application**:  
- For any g2 cell, clicking it toggles its value.  
- Example: If a g2 cell is 0, it becomes 1. If it is 1, it becomes 0.  

**Note**: Only one observed click for g2 (when it was 0). No evidence for behavior when g2 is 1.  

#### Glyph g3
**Evidence**:  
- Clicking B (g3, 0 → 1) flipped only B.  
- Clicking D (g3, 1 → 0) flipped only D.  

**Rule**:  
When a g3 button is clicked, **flip the clicked cell** (0 ↔ 1). **No neighbors are affected**.  

**Application**:  
- For any g3 cell, clicking it toggles its value.  
- Example: If a g3 cell is 0, it becomes 1. If it is 1, it becomes 0.  

#### Summary  
All three glyphs (g1, g2, g3) follow the same **self-only** transition rule: clicking a cell toggles its value. No neighbor changes are observed in the trajectory.  

**Uncertainty**:  
- For g2, only one click (when the cell was 0) was observed. The behavior when a g2 cell is 1 is untested.  
- The rules are inferred solely from the provided trajectory. No evidence of neighbor effects exists for any glyph.  

**Predictive Use**:  
To simulate a click on a new board, toggle the clicked cell's value. Apply all changes simultaneously using the original board state. Do not propagate changes to neighbors.
