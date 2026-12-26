---
name: state-prediction-p11-h16
description: |
  Skill for Instance P11 with atomic toggle reuse
---

# Skill for Instance P11

## Glyph g1 Rules
- **When clicked on 0**: [reuse skill: cell-toggle-self | when: g1 clicked on 0 | provides: self-toggle]  
  *Evidence*: Trajectory H16 Step 1 (click G, g1: 0 → 1) and Step 4 (click F, g1: 0 → 1).  
- **When clicked on 1**: No data in this trajectory.  
  *Unresolved*: No observed clicks on g1 when it is 1.

## Glyph g3 Rules
- **When clicked on 0**: [reuse skill: cell-toggle-self | when: g3 clicked on 0 | provides: self-toggle], then flip the right neighbor to 0 (if it was 1).  
  *Evidence*: Trajectory H16 Step 3 (click A, g3: 0 → 1; neighbor B: 1 → 0).  
- **When clicked on 1**: [reuse skill: cell-toggle-self | when: g3 clicked on 1 | provides: self-toggle]  
  *Evidence*: Trajectory H16 Step 2 (click H, g3: 1 → 0).

## Glyph g2 Rules
- **No observed clicks** in this trajectory.  
  *Unresolved*: No evidence to determine rules for g2. Cannot infer behavior for this glyph.

## Application Procedure
1. **For g1**: If the clicked cell is 0, [reuse skill: cell-toggle-self | when: g1 clicked on 0 | provides: self-toggle]. If it is 1, no action (rule unknown).  
2. **For g3**:  
   - If the clicked cell is 0: [reuse skill: cell-toggle-self | when: g3 clicked on 0 | provides: self-toggle], then flip the right neighbor (if it exists) to 0.  
   - If the clicked cell is 1: [reuse skill: cell-toggle-self | when: g3 clicked on 1 | provides: self-toggle].  
3. **For g2**: No rule defined in this context. Avoid using g2 unless additional data is available.  

*Note: Rules are based on observed transitions in trajectory H16. g2 remains untested and unresolved in this instance.*
