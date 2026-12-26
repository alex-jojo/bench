---
name: state-prediction-p10-h02
description: |
  Skill for Instance P10
---

# Skill for Instance P10

## Glyph g1 Transition Rule
**Observation**: Clicking g1 toggles its cell state (0→1 or 1→0) regardless of its value.  
**Evidence**:  
- Trajectory H02:  
  - Clicking H (g1, value 1) → changed to 0.  
  - Clicking B (g1, value 0) → changed to 1.  
**Application**:  
[reuse skill: toggle-cell-value | when: clicking any g1 cell | provides: toggle self value]  
No neighbor changes.  

---

## Glyph g2 Transition Rule  
**Observation**:  
- If the clicked g2 cell is **1**, toggle itself and its **right neighbor** (if in bounds).  
- If the clicked g2 cell is **0**, toggle only itself.  
**Evidence**:  
- Trajectory H02:  
  - Clicking E (g2, value 1) → toggled E (1→0) and F (0→1).  
  - Clicking G (g2, value 0) → toggled G (0→1), no neighbor changes.  
**Application**:  
- Check the clicked g2 cell's value:  
  - If 1:  
    [reuse skill: toggle-cell-value | when: g2 cell value=1 | provides: toggle self value]  
    Then toggle right neighbor (if exists).  
  - If 0:  
    [reuse skill: toggle-cell-value | when: g2 cell value=0 | provides: toggle self value]  

---

## Glyph g3 Transition Rule  
**Observation**:  
- If the clicked g3 cell is **1**, toggle itself and its **left neighbor** (if in bounds).  
- If the clicked g3 cell is **0**, toggle only itself.  
**Evidence**:  
- Trajectory H02:  
  - Clicking C (g3, value 1) → toggled C (1→0) and B (1→0).  
  - Clicking A (g3, value 1) → toggled A (1→0), no left neighbor (edge case).  
**Application**:  
- Check the clicked g3 cell's value:  
  - If 1:  
    [reuse skill: toggle-cell-value | when: g3 cell value=1 | provides: toggle self value]  
    Then toggle left neighbor (if exists).  
  - If 0:  
    [reuse skill: toggle-cell-value | when: g3 cell value=0 | provides: toggle self value]  

---

## Unresolved Cases  
- **g2 on right edge**: No evidence for toggling right neighbor (e.g., clicking I).  
- **g3 on left edge**: No evidence for toggling left neighbor (e.g., clicking A).  
- **g1 with chained effects**: No evidence of neighbor changes, but rules are consistent with observed toggles.  

**Note**: Rules are inferred from trajectory H02. Further testing is required to confirm edge cases and ensure no chained interactions.
