---
name: state-prediction-p10-h19
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Glyph g1 (observed in buttons B, D, H)
**Evidence**:  
- Clicking **g1 on 0** toggles itself (e.g., step 1: B=0 → 1).  
- Clicking **g1 on 1** toggles itself and the cell to the right (e.g., step 4: D=1 → 0 and E=1 → 0).  

**Application**:  
When a g1 cell is clicked:  
- If the cell is **0**, [reuse skill: toggle-cell-value | when: g1 clicked on 0 | provides: toggle self].  
- If the cell is **1**, [reuse skill: toggle-cell-value | when: g1 clicked on 1 | provides: toggle self] and the cell to the right (if within bounds) is toggled to **0**.  

**Unresolved**:  
Step 5 (clicking B=0) shows no change, conflicting with the rule. This may indicate an edge case or data inconsistency.

---

## Glyph g3 (observed in buttons A, C, I)
**Evidence**:  
- Clicking **g3** toggles itself regardless of its value (e.g., step 2: A=0 → 1; step 6: C=1 → 0).  

**Application**:  
When a g3 cell is clicked, [reuse skill: toggle-cell-value | when: g3 clicked | provides: toggle self].  

**Unresolved**:  
No evidence of g3 affecting neighboring cells.

---

## Glyph g2 (observed in buttons E, F, G, H)
**Evidence**:  
- Clicking **g2 on 0** toggles itself (e.g., step 3: G=0 → 1).  

**Application**:  
When a g2 cell is clicked and is **0**, [reuse skill: toggle-cell-value | when: g2 clicked on 0 | provides: toggle self].  

**Unresolved**:  
No observations of g2 cells with value **1**. The rule for g2 when clicked on **1** remains unknown.  

---

## Summary of Rules
- **g1**: [reuse skill: toggle-cell-value | when: g1 clicked | provides: toggle self] on 0; same toggle + right neighbor on 1.  
- **g3**: [reuse skill: toggle-cell-value | when: g3 clicked | provides: toggle self] always.  
- **g2**: [reuse skill: toggle-cell-value | when: g2 clicked on 0 | provides: toggle self] only (no evidence for 1).  

**Note**: Rules apply to all boards, but unobserved cases (e.g., g2 on 1) require further testing.
