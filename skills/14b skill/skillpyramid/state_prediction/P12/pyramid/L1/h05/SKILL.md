---
name: state-prediction-p12-h05
description: |
  Skill for Instance P12
---

# Skill for Instance P12

## Glyph g1 Rules
**Evidence**:  
- Clicking **B** (g1) when it was `0` flipped it to `1` (Trajectory H05, Step 1).  
- Clicking **I** (g1) when it was `0` flipped it to `1` (Trajectory H05, Step 3).  
- Clicking **F** (g1) would follow the same pattern if observed (not tested here).  

**Inference**:  
For **g1**, clicking a cell triggers the universal [reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell's value] operation. No neighbors are affected. The rule applies regardless of the original value (0 or 1).  

**Application**:  
[reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell's value]

---

## Glyph g2 Rules  
**Evidence**:  
- Clicking **A** (g2) when it was `0` flipped it to `1` (Trajectory H05, Step 8).  
- Other **g2** cells (D, E) were not clicked in the trajectory, so no further evidence.  

**Inference**:  
For **g2**, clicking a cell triggers the universal [reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell's value] operation. No neighbors are affected. The rule applies regardless of the original value (0 or 1).  

**Application**:  
[reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell's value]

---

## Glyph g3 Rules  
**Evidence**:  
- Clicking **C** (g3) when it was `0` flipped it to `1` (Trajectory H05, Step 4).  
- Clicking **G** (g3) when it was `0` flipped it to `1` (Trajectory H05, Step 5).  
- Clicking **H** (g3) when it was `1` flipped it to `0` (Trajectory H05, Step 2).  
- Clicking **H** (g3) when it was `0` flipped it to `1` (Trajectory H05, Step 6).  

**Inference**:  
For **g3**, clicking a cell triggers the universal [reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell's value] operation. No neighbors are affected. The rule applies regardless of the original value (0 or 1).  

**Application**:  
[reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell's value]

---

## Summary  
All three glyphs (**g1**, **g2**, **g3**) share the same foundational operation: **clicking a cell triggers the universal [reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell's value] operation**. This operation is explicitly reused in all glyph-specific rules. No neighboring cells are affected.  

**Unresolved Cases**:  
- No evidence of neighbor interactions for any glyph.  
- No examples of clicking a cell with the same glyph but different original values (e.g., clicking a `1` for **g1**).  

**Limitations**:  
- The observed trajectory only tests toggling of individual cells; neighbor effects (if any) are not confirmed.  
- The rule is inferred from a single trajectory, so further testing may refine the understanding.
