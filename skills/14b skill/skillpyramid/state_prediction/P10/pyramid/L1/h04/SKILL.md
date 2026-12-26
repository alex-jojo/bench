---
name: state-prediction-p10-h04
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Glyph g1
**Evidence**:  
- Clicking **B** (g1, value 0) flipped **B** to 1 (Trajectory H04, step 4).  
- Clicking **D** (g1, value 0) flipped **D** to 1 (Trajectory H04, step 3).  

**Rule**:  
When a **g1** cell is clicked, [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle self value].  
**Uncertainty**: No observations exist for g1 cells clicked when their original value is **1**.

**Application**:  
If a g1 cell is clicked, toggle its value using the shared operation. If its value is 1, the effect is unknown.

---

## Glyph g2
**Evidence**:  
- Clicking **G** (g2, value 0) flipped **G** to 1 and its right neighbor **H** to 0 (Trajectory H04, step 2).  

**Rule**:  
When a **g2** cell is clicked and its original value is **0**, [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle self value] and flip its right neighbor (if in bounds).  
**Uncertainty**: No observations exist for g2 cells clicked when their original value is **1**.

**Application**:  
If a g2 cell is clicked and its value is 0, toggle it using the shared operation and flip its right neighbor. If its value is 1, the effect is unknown.

---

## Glyph g3
**Evidence**:  
- Clicking **A** (g3, value 1) flipped **A** to 0 (Trajectory H04, step 1).  
- Clicking **C** (g3, value 0) flipped **C** to 1 (Trajectory H04, step 5).  

**Rule**:  
When a **g3** cell is clicked, [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle self value].  

**Application**:  
If a g3 cell is clicked, toggle its value using the shared operation. No neighbors are affected.

---

## Summary
- **g1**: Flips self using shared toggle operation (uncertainty remains for value 1).  
- **g2**: Flips self using shared toggle operation and right neighbor if original value is 0.  
- **g3**: Flips self using shared toggle operation unconditionally.  
- **Unresolved Cases**: g1 and g2 rules when clicked as 1 are not determined by the given data.
